# 307 — Déplacer le KV cache : Dynamo, caches et stockage

Plus de capacité mémoire ne signifie pas automatiquement une réponse plus rapide. Calculons quand déplacer et retrouver un état aide réellement le service.

## Objectif

Comparer recalcul et restauration, identifier les bons composants et préparer un essai mesurable de cache hiérarchisé.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Libérer de la mémoire sans promettre une accélération automatique

Le problème : un état utile occupe une mémoire GPU limitée. Le déplacer peut libérer de la capacité ; le restaurer coûte du temps et du trafic. Nous comparons les deux chemins sur un exemple calculé, sans benchmark de produit.

### Narration

Le contexte tient en mémoire, mais le conserver coûte cher. Faut-il le recalculer, le déplacer ou le restaurer plus tard ? Nous allons suivre le KV cache, mesurer le volume à transporter et comparer ce temps avec le calcul que l’on espère éviter.

Notre service d’inférence peut fonctionner tout en manquant de place pour les contextes qu’il voudrait servir. Le cours deux cent deux a expliqué ce que conserve le KV cache. Nous allons maintenant décider où garder cet état et quand le retrouver. La question est de savoir si la mémoire libérée et le calcul évité compensent les transferts et la gestion supplémentaires.

Prenons un contexte qui a déjà été traité et qui pourrait être réutilisé. Garder son état dans la mémoire GPU rend l’accès proche du calcul, mais occupe une ressource limitée. Le déplacer vers la mémoire hôte ou un stockage peut laisser la place à d’autres demandes. Lorsqu’il revient, le service doit retrouver les bons blocs et les rendre utilisables par le moteur.

Deux bénéfices doivent être séparés. Le premier est la capacité : accepter davantage d’états ou éviter certaines évictions. Le second est le délai : réutiliser un état plus vite que le recalculer. Une solution peut améliorer le premier tout en dégradant le second pour une requête donnée. Nous devons regarder le service rendu, avec ses délais et son trafic, plutôt que compter uniquement les gigaoctets disponibles.

Notre exemple utilisera un état de deux gibioctets. Ce volume est inventé pour le calcul ; il ne décrit pas un modèle particulier. Le recalcul correspondant prendra, par hypothèse, une seconde deux dixièmes. Nous allons ajouter des hypothèses de débit, de latence et de réutilisation, puis voir dans quelles conditions la restauration devient intéressante.

Nous ne mélangeons pas cet état avec tous les autres fichiers d’un service IA. Les poids du modèle, les documents de référence, les journaux et les checkpoints ont des rôles et des durées différents. Un cache de calcul peut être régénérable alors qu’un document de travail doit être conservé durablement. Utiliser le même mot stockage pour tous ces contenus cache des exigences qui peuvent être opposées.

Le laboratoire exécute les équations et quelques recherches de clés exactes. Il ne lance pas de moteur d’inférence et ne mesure aucun GPU ni système Scality. Nous pourrons ainsi changer une hypothèse et voir immédiatement quel résultat en découle. Le pilote réel devra remplacer ces hypothèses par des observations du chemin retenu, sans changer les unités au milieu du raisonnement.

Nous allons suivre trois décisions : choisir ce qui peut être réutilisé, choisir comment le déplacer et mesurer si cela sert l’usage. Les outils actuels aident à mettre en œuvre ces décisions. Ils ne retirent pas le besoin de comprendre le temps passé à chercher, lire, transférer et remettre l’état à disposition du calcul.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.
- [NVIDIA Dynamo v1.6.2 — Offload KV Cache Locally](https://docs.nvidia.com/dynamo/v1.6.2/cli/kv-cache-offloading/overview) — Documentation consultée le 3 décembre 2026. LMCache, HiCache et FlexKV sont des alternatives de backend ; routage conscient du cache et transfert prefill/decode sont des fonctions distinctes.

## 02 — Un état réutilisable doit correspondre exactement au calcul

La simulation utilise une clé composée : révision du modèle, tokenizer, adaptateur, tenant et tokens du préfixe. Changer un de ces éléments produit un miss. Une ressemblance de texte ne suffit pas à autoriser la réutilisation.

### Narration

Avant de déplacer un état, assurons-nous de pouvoir le reconnaître. Deux questions peuvent paraître proches à un lecteur et ne pas donner les mêmes tokens. Deux moteurs peuvent aussi servir des révisions différentes du même nom de modèle. Réutiliser un état calculé dans une autre configuration peut produire une erreur beaucoup plus difficile à voir qu’un simple cache vide.

Dans notre simulation, la clé contient la révision du modèle, celle du tokenizer, l’adaptateur éventuel, le tenant et les tokens du préfixe. Le tenant représente ici un périmètre d’isolation de données. Nous utilisons cette clé simplifiée pour rendre la décision explicite. Une intégration réelle devra suivre exactement le format et les règles de compatibilité de son moteur et de son connecteur.

Le premier cas retrouve tous les éléments identiques et obtient un hit, c’est-à-dire un état disponible pour cette clé. Le deuxième change seulement la révision du modèle et obtient un miss. Le troisième garde le même préfixe mais change le tenant : il obtient aussi un miss. Le quatrième change un token. Ces refus sont des résultats attendus, pas des échecs du laboratoire.

L’isolation fait partie de la validité de la réutilisation. Même si deux calculs semblent identiques, le service doit respecter la politique de partage des états. Il faut donc examiner qui peut annoncer, lire ou retrouver un cache et quels indices son comportement pourrait révéler. Une optimisation de routage ne doit pas devenir une permission implicite de consulter les données d’un autre usage.

Le préfixe réutilisable n’est pas nécessairement toute la conversation. Des blocs peuvent être partagés et une suite différente doit encore être calculée. Le moteur gère cette granularité selon ses mécanismes. Nous évitons de compter une requête comme entièrement économisée simplement parce que son début a trouvé quelques blocs réutilisables. Les octets et le calcul réellement évités doivent être identifiés.

Le format de l’état compte également : organisation des tenseurs, précision, modèle parallèle et dispositifs de cache influencent sa compatibilité. Les modèles hybrides peuvent conserver d’autres états que les seules keys et values d’une attention classique. La formule de volume déjà étudiée ne doit pas être copiée sans examen sur tous les modèles qui portent le mot Transformer dans une présentation.

Notre première preuve est donc une table de clés et de décisions attendues. Elle ne contient pas de génération de texte ; elle vérifie le contrat qui permettrait de retrouver le bon état. Cette étape précède le choix du stockage. Un transfert très rapide du mauvais état ne rendrait pas le service plus efficace, il le rendrait incorrect plus vite.

### Sources

- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [SGLang — RadixAttention](https://docs.sglang.ai/advanced_features/hicache_design.html) — Documentation consultée le 3 décembre 2026. Hiérarchie de cache et réutilisation de préfixes ; distinction cache, stockage et calcul.

## 03 — Distinguer routage, transfert et offload dans Dynamo

Trois choix différents : router vers un worker qui possède déjà un état ; transférer l’état entre prefill et decode ; déplacer des blocs vers un étage mémoire ou stockage. Dynamo peut orchestrer ces fonctions autour des moteurs compatibles.

### Narration

Nous pouvons maintenant placer les composants. Un premier levier consiste à envoyer la demande vers un worker qui possède déjà le préfixe utile. C’est du routage conscient du cache. Il peut éviter une partie du recalcul ou des déplacements, mais doit aussi tenir compte de la charge. Le worker qui possède les données peut être occupé alors qu’un autre est disponible.

Un deuxième levier sépare les ressources de prefill et de decode. Le premier groupe traite l’entrée et produit l’état initial ; le second génère la suite. Cette organisation demande de transférer l’état entre les groupes. Nous retrouvons ici les arbitrages du niveau deux cents : la séparation peut aider le service, mais le réseau et la coordination font désormais partie du chemin de chaque demande concernée.

Le troisième levier est l’offload. Le mot désigne ici le déplacement de blocs hors de la mémoire GPU, vers un autre étage où ils pourront être retrouvés. Cela ne signifie ni qu’un autre worker les a déjà en mémoire GPU, ni que le service a forcément séparé prefill et decode. Les trois leviers peuvent se combiner, mais ils répondent à trois décisions différentes.

La documentation Dynamo un point six point deux distingue précisément ces fonctions. Pour l’offload local, elle présente LMCache, HiCache et FlexKV comme des alternatives de backend à choisir selon le moteur et la configuration. Ce ne sont pas trois étages que l’on doit empiler les uns sur les autres. Le support doit être vérifié avec l’image et les versions utilisées.

Nous gardons donc une fiche de combinaison : moteur, version, backend de cache, format, mémoire hôte, stockage éventuel et chemin réseau. Les noms de produits ne suffisent pas à démontrer leur compatibilité. Un connecteur présent dans un dépôt peut encore demander une construction particulière ou un paquet absent de l’image que nous comptions lancer.

La référence KVBM décrit par ailleurs une gestion de blocs sur plusieurs étages, avec des paramètres de mémoire et de stockage. Nous la citons pour comprendre cette famille de configuration, sans copier ses paramètres dans notre exercice de calcul. Le guide de pilote demande de choisir un chemin documenté cohérent, plutôt que mélanger des exemples pris dans plusieurs intégrations et plusieurs versions.

Nous dessinons finalement trois flèches différentes : vers le bon worker, entre les phases de calcul et entre les étages de cache. Ce dessin rend les observations plus lisibles. Un bon taux de hit ne prouve pas un transfert rapide, et une restauration rapide ne prouve pas que le routeur choisit une destination peu chargée. Chaque mécanisme doit être mesuré dans le service complet.

### Sources

- [NVIDIA Dynamo v1.6.2 — Offload KV Cache Locally](https://docs.nvidia.com/dynamo/v1.6.2/cli/kv-cache-offloading/overview) — Documentation consultée le 3 décembre 2026. LMCache, HiCache et FlexKV sont des alternatives de backend ; routage conscient du cache et transfert prefill/decode sont des fonctions distinctes.
- [NVIDIA Dynamo v1.6.2 — Disaggregated serving](https://docs.nvidia.com/dynamo/v1.6.2/kubernetes/disaggregated-serving/overview) — Documentation consultée le 3 décembre 2026. Pools prefill/decode, transfert d’état et prérequis ; distinct du routage et de l’offload de cache.
- [NVIDIA Dynamo v1.6.2 — KVBM configuration](https://docs.nvidia.com/dynamo/v1.6.2/reference/components/kvbm-configuration) — Documentation consultée le 3 décembre 2026. Niveaux mémoire/stockage et politiques de cache ; calculs du cours inventés, pas benchmark du produit.

## 04 — Calculer le coût d’une restauration

2 GiB = 2 147 483 648 octets. À 5 GB/s décimaux, le transfert idéal prend environ 0,4295 s. Avec 70 ms de délai fixe ajouté, la restauration vaut environ 0,4995 s. À 1 GB/s, elle dépasse 2,217 s.

### Narration

Chiffrons maintenant le trajet. Notre état contient deux gibioctets, un peu plus de deux milliards d’octets. La valeur exacte est affichée sur le schéma. Le débit choisi pour cet exemple est de cinq milliards d’octets chaque seconde. Le tableau le note cinq gigaoctets décimaux par seconde. Nous gardons les unités binaires de capacité et les unités décimales de débit dans le programme, afin de ne pas perdre cette différence dans une approximation orale.

Le temps de transfert idéal est le volume divisé par le débit. Il vaut ici environ quatre cent vingt-neuf millisecondes et demie. Nous ajoutons soixante-dix millisecondes pour le délai fixe de restauration de notre scénario. Le total est donc proche de cinq cents millisecondes. Ce délai fixe est une hypothèse pédagogique, pas une latence annoncée ou mesurée chez un fournisseur.

Comparons avec le temps de recalcul retenu au départ : une seconde et deux dixièmes. Pour un état déjà trouvé et disponible sur ce chemin, la restauration paraît plus courte d’environ sept cents millisecondes. Cette comparaison ne compte pas encore la recherche de clé, l’écriture initiale ni les demandes qui ne retrouveront rien. Elle décrit seulement le cas de restauration réussi avec nos hypothèses.

Réduisons maintenant le débit à un gigaoctet décimal par seconde, sans changer le volume ni le délai fixe. Le transfert dépasse deux secondes quatorze centièmes, puis la restauration totale dépasse deux secondes vingt et un centièmes. Elle est alors plus lente que le recalcul supposé, avant même les autres frais. Ajouter beaucoup de capacité ne suffit donc pas à raccourcir ce trajet.

Le débit utilisé doit représenter le chemin utile. Une interface réseau peut annoncer un maximum en bits par seconde tandis qu’un tableau de stockage indique un débit agrégé en octets. Nous convertissons les unités et regardons le sens du transfert, les autres flux, les copies et les limites du connecteur. La plus grande valeur d’une fiche technique n’est pas automatiquement disponible à notre requête.

Le partage peut modifier fortement le résultat. Si quatre transferts partagent idéalement les cinq gigaoctets par seconde à parts égales, chacun dispose d’un gigaoctet et quart par seconde. Le laboratoire calcule ce cas simplifié. Dans le service réel, l’équité, les tailles et les files ne sont pas nécessairement aussi régulières ; nous devons observer le débit et les délais quand les demandes se croisent.

Nous avons ainsi une première règle de décision : restaurer doit être comparé au recalcul du même état utile, sur le même usage. Si le transfert est déjà trop lent dans le cas favorable, un bon taux de réutilisation ne corrigera pas forcément le problème de délai. Si le transfert semble intéressant, il faut encore vérifier combien de demandes en bénéficient réellement.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [NERSC — Roofline performance model](https://docs.nersc.gov/tools/performance/roofline/) — Documentation consultée le 3 décembre 2026. Relier travail arithmétique, trafic mémoire, bande passante et plafond de calcul ; exemples du cours inventés.

## 05 — Ajouter les misses, la recherche et l’écriture

Avec 60 % de hits, 10 ms de recherche par demande et une écriture répartie sur dix demandes, le temps moyen du modèle simplifié vaut environ 0,833 s, contre 1,2 s sans cache. Ce n’est ni le p95 ni la latence complète d’un service.

### Narration

Une restauration rapide n’aide pas une demande qui ne retrouve pas son état. Nous allons donc calculer un coût moyen simplifié. Supposons que soixante pour cent des demandes retrouvent l’état utile. Les autres doivent le recalculer. La recherche ajoute aussi un coût fixé ici à un centième de seconde par demande, que l’état soit présent ou absent.

Le calcul mélange alors deux chemins. Sur dix demandes, six utilisent la restauration, proche de cinq cents millisecondes. Les quatre autres demandent un recalcul d’une seconde et deux dixièmes. Nous ajoutons la recherche. Avant l’écriture, cela donne environ sept cent quatre-vingt-dix millisecondes par demande dans ce modèle moyen.

Il faut encore créer la copie que nous voulons retrouver. Nous retenons ici une écriture de même volume avec le même débit de cinq gigaoctets par seconde, puis nous répartissons son coût sur dix demandes. Cette convention est explicite et très simplifiée. Elle ajoute environ quarante-trois millisecondes par demande au compte de l’exercice. La moyenne finale est donc proche de huit cent trente-trois millisecondes.

Le gain calculé est d’environ trois cent soixante-sept millisecondes par rapport au temps de recalcul d’une seconde et deux dixièmes sans cache. Il dépend de toutes les hypothèses que nous venons de poser. En particulier, répartir l’écriture sur dix demandes suppose un scénario où ce coût peut être amorti de cette façon. Si une copie n’est presque jamais réutilisée, ce choix devient beaucoup moins favorable.

La condition de gain s’écrit simplement en mots : la fraction de demandes réutilisées, multipliée par le calcul économisé à chaque hit, doit dépasser les frais de recherche et d’écriture attribués. Le programme calcule un seuil d’environ sept virgule six pour cent avec nos valeurs. Ce seuil est une propriété de cet exemple, pas un taux de hit universel à viser dans un déploiement.

Cette moyenne ne décrit pas les délais extrêmes. Une restauration lente ou une file peut dégrader les demandes les plus pénalisées, même si le total de calcul baisse. Une écriture asynchrone peut aussi déplacer le coût hors du chemin visible sans supprimer sa consommation de bande passante. Nous gardons donc le modèle arithmétique comme aide au raisonnement, puis observons les distributions dans un vrai pilote.

Vous pouvez changer le débit, le taux de hit et le nombre de demandes qui amortissent l’écriture dans le laboratoire. Avant de regarder le résultat, essayez de prévoir le sens du changement. L’intérêt de l’outil est de relier une hypothèse à une conséquence, puis de savoir quelle mesure terrain manque encore pour défendre une décision.

### Sources

- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 06 — Lire une proposition Scality en gardant les garanties distinctes

Scality ADI décrit un étage GPU-Direct pour données éphémères et des étages durables distincts. Il faut demander le connecteur, le chemin complet, les garanties et les mesures de notre configuration, plutôt que transposer une latence fournisseur au délai du service.

### Narration

Plaçons maintenant une proposition de stockage dans ce raisonnement. Le livre blanc Scality ADI décrit un étage GPU-Direct pour des données éphémères, dont du KV cache, devant des étages de stockage durable. Cette distinction nous intéresse parce qu’elle sépare la vitesse recherchée pour un état recalculable de la protection attendue pour les données qui doivent survivre.

Dans la description fournisseur, cet étage de cache fait un compromis explicite sur la résilience, tandis que d’autres étages portent la conservation durable. Nous ne transformons pas ce choix en défaut ou en garantie générale. Nous demandons si la perte d’un bloc peut être traitée par recalcul dans notre service et quel délai cette perte ajoute aux usages concernés.

Une première question est donc : que stockons-nous réellement dans chaque étage ? Les poids, le corpus, les brouillons et les états de calcul n’ont pas la même fonction. Nous pouvons accepter de régénérer un état de préfixe perdu tout en exigeant de retrouver le document qui a servi de source. Le plan de données doit rendre ces responsabilités visibles, au lieu de ranger tous les contenus sous une même promesse de haute performance.

La deuxième question porte sur l’intégration. Quel moteur, quel backend de cache et quel connecteur utilisent ce chemin ? Quels formats et quelles versions sont supportés ? Où passent les données entre le stockage et la mémoire GPU ? Une présentation de plateforme ne suffit pas à démontrer que l’image de notre moteur sait emprunter ce trajet dans notre environnement matériel et réseau.

La troisième question porte sur la mesure. Nous voulons le volume utile, le nombre de flux, le taux de hit, le débit effectif et la distribution des temps de restauration. Une latence annoncée pour une opération de stockage ne donne pas directement le délai de restauration de deux gibioctets ni le temps jusqu’au premier token de l’utilisateur. Le laboratoire garde ses hypothèses séparées des objectifs commerciaux du fournisseur.

Nous examinons aussi les situations dégradées : bloc absent, stockage indisponible, entrée expirée ou service qui redémarre avec un cache froid. Le chemin de recalcul doit être prévu et assez dimensionné pour le périmètre admis. Une configuration très efficace quand tout est chaud peut se comporter autrement après un incident ou une mise à jour des poids.

La proposition devient alors testable. Nous pouvons comparer sans cache externe et avec le chemin retenu, sur le même modèle, le même trafic et les mêmes critères. Si nous observons davantage de capacité mais un délai moins bon, nous conservons les deux résultats. La bonne décision dépend de l’usage que cette capacité supplémentaire permet de servir et du délai qu’il peut accepter.

### Sources

- [Scality — ADI Technical Whitepaper v2.0](https://www.scality.com/hubfs/Scality-ADI-Technical-Whitepaper.pdf) — Livre blanc fournisseur 2026, consulté le 3 décembre 2026. Pages 34–35 : étage GPU-Direct éphémère et étages durables distincts. Objectifs fournisseur, pas mesure de notre pilote.
- [NVIDIA Dynamo v1.6.2 — Offload KV Cache Locally](https://docs.nvidia.com/dynamo/v1.6.2/cli/kv-cache-offloading/overview) — Documentation consultée le 3 décembre 2026. LMCache, HiCache et FlexKV sont des alternatives de backend ; routage conscient du cache et transfert prefill/decode sont des fonctions distinctes.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 07 — Préparer un essai qui distingue les causes du gain

Le pilote change un mécanisme à la fois, garde le trafic et les versions, puis mesure hits utiles, octets évités, restauration, attente et résultats acceptés. Les scénarios froids et dégradés restent dans le compte rendu.

### Narration

Nous avons les pièces pour préparer un essai réel. La première étape est une référence sans le nouveau mécanisme de cache, sur le trafic retenu. Nous conservons la version du modèle, le moteur, le matériel et les réglages. La qualité et les délais de cette référence donnent le point de comparaison, pas le meilleur nombre rencontré dans une présentation d’un autre environnement.

Nous activons ensuite une seule évolution cohérente avec la documentation de nos versions. Par exemple, un backend de cache compatible avec le moteur choisi. Nous vérifions son démarrage et le chemin des données avant de lui attribuer un gain. Un paramètre accepté sans erreur ne prouve pas que les demandes ont effectivement retrouvé leurs blocs dans l’étage attendu.

Le registre doit donc relier les demandes aux observations utiles : hits, misses, octets restaurés, calcul évité lorsque nous pouvons l’estimer, temps de recherche et de transfert. Il conserve aussi l’attente dans la file et le résultat accepté. Si la seule mesure est une baisse moyenne du calcul, nous risquons de manquer le délai ajouté aux utilisateurs les plus pénalisés.

Nous préparons trois conditions : cache froid, cache réutilisé et chemin dégradé. La première montre la construction et le remplissage ; la deuxième montre les possibilités de réutilisation ; la troisième vérifie ce qui arrive lorsque l’état manque ou devient inaccessible. Nous n’effaçons pas les demandes lentes de démarrage pour annoncer une performance qui ne serait disponible que dans les meilleures minutes.

La concurrence est ajoutée progressivement, en gardant le scénario d’arrivées défini. Des restaurations simultanées peuvent partager un bus, une carte réseau ou le stockage. Le gain observé à une requête ne se multiplie pas automatiquement par le nombre d’utilisateurs. Nous cherchons le point où le mécanisme aide encore le service et celui où il déplace le goulot d’étranglement.

Les données et les droits restent dans le protocole. Nous vérifions qu’un changement de tenant ou de révision n’obtient pas un état incompatible, et que l’expiration suit la règle prévue. La suppression ou l’invalidation d’une entrée doit pouvoir être observée. Le cache est une copie de travail ; il ne doit pas rendre invisibles les décisions sur la conservation et l’accès.

Le compte rendu rapproche enfin capacité, délais et complexité d’exploitation. Si le gain est faible mais la reprise devient difficile, nous pouvons choisir de ne pas activer ce chemin. Si le gain est utile pour certains préfixes fréquents, nous pouvons le limiter à ce périmètre. Une optimisation peut être pertinente sans devenir la règle de toutes les demandes.

### Sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [NVIDIA Dynamo v1.6.2 — Offload KV Cache Locally](https://docs.nvidia.com/dynamo/v1.6.2/cli/kv-cache-offloading/overview) — Documentation consultée le 3 décembre 2026. LMCache, HiCache et FlexKV sont des alternatives de backend ; routage conscient du cache et transfert prefill/decode sont des fonctions distinctes.
- [SGLang — RadixAttention](https://docs.sglang.ai/advanced_features/hicache_design.html) — Documentation consultée le 3 décembre 2026. Hiérarchie de cache et réutilisation de préfixes ; distinction cache, stockage et calcul.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 08 — Utiliser le modèle de calcul pour choisir les prochaines mesures

Le programme fourni calcule les deux chemins et vérifie les clés. L’exercice consiste à modifier une hypothèse, expliquer le résultat, puis identifier la mesure qui manque pour une configuration réelle.

### Narration

Ouvrons les résultats du laboratoire. Le premier calcul conserve un débit de cinq gigaoctets décimaux par seconde et soixante pour cent de hits. Avec nos frais de recherche et d’écriture, le temps moyen simplifié est proche de huit cent trente-trois millisecondes. Le second remplace seulement le débit par un gigaoctet par seconde et perd le bénéfice dans les mêmes conditions.

La table des clés montre ensuite un hit exact et trois misses attendus : autre modèle, autre tenant et autre suite de tokens. Ces cas ne vérifient pas un connecteur réel ; ils expliquent la règle de réutilisation que le pilote devra retrouver. Les sorties sont conservées dans un fichier de résultats pour que vous puissiez comparer vos modifications aux hypothèses d’origine.

L’exercice facultatif commence par une variation simple. Gardez le volume et le recalcul, puis réduisez le taux de hit ou le nombre de demandes sur lesquelles l’écriture est répartie. Avant d’exécuter, dites quel poste va peser davantage. Le programme donne ensuite le détail des temps, ce qui permet de corriger un raisonnement sans se limiter à une réponse bon ou mauvais.

Une deuxième variation change le volume et le débit ensemble. Cela rappelle qu’un stockage plus rapide peut aussi être utilisé pour des contextes beaucoup plus grands. Le ratio utile n’est pas seulement combien de fois l’interface est plus rapide que la précédente. Nous comparons le temps complet de restauration de l’état réellement demandé au temps de recalcul que cet état permet d’éviter.

Pour passer à une configuration réelle, remplacez les valeurs une par une par des observations rattachées à leur périmètre. Notez le volume utile, le chemin, la concurrence et les distributions de délai. Conservez les valeurs encore supposées. Ce mélange de mesures et d’hypothèses reste exploitable si leur statut est clair ; il devient trompeur si tout apparaît sous une même étiquette performance mesurée.

Le résultat de l’exercice est une courte proposition : pour quel usage le cache externe semble intéressant, avec quelle intégration compatible, et quelles mesures décideraient de la suite ? Vous pouvez conclure que la restauration est trop lente, que la capacité est utile malgré ce délai, ou que la réutilisation doit être mieux caractérisée. Chacune de ces conclusions répond à une question concrète du service.

Nous avons ainsi relié une optimisation logicielle à la mémoire, au bus et au stockage. La dernière formation de cette série utilisera la même discipline pour choisir ses dépendances et préparer un repli. Disposer d’une autre solution est utile lorsque nous pouvons montrer ce qu’elle sait reprendre, dans quels délais et avec quels résultats acceptés.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## Exercices facultatifs

### Restaurer le même état prend 2,2 s et le recalculer 1,2 s. Peut-on annoncer une accélération par hit sur ce chemin ?

Non : il faut changer le chemin ou accepter un autre bénéfice, par exemple la capacité.

La capacité et le délai sont deux résultats différents.

### Le tutoriel décrit LMCache, HiCache et FlexKV pour différents chemins. Comment les lire ?

Comme des alternatives de backend à qualifier avec le moteur et la version.

Le chemin doit former une combinaison compatible.

### Les tokens sont identiques mais la révision du modèle a changé. Que fait notre simulation ?

Elle produit un miss attendu.

La révision fait partie de la clé de l’exercice.

### Notre calcul donne 0,833 s en moyenne simplifiée. Qu’est-ce que cela démontre ?

Le résultat des hypothèses inventées ; le service réel reste à mesurer.

Les valeurs et les limites du calcul sont explicites.

## Glossaire

- **Offload** : Déplacement d’un état vers un autre étage mémoire ou stockage.
- **Hit** : État recherché trouvé et utilisable pour la demande considérée.
- **Miss** : État absent, incompatible ou non utilisable pour cette demande.
- **Tenant** : Périmètre d’isolation d’un usage ou d’un client dans un service partagé.
- **GiB** : Gibioctet : 1 073 741 824 octets ; distinct du GB décimal.
- **Amortissement du calcul** : Répartition conventionnelle d’un coût sur plusieurs demandes dans le modèle de l’exercice.

## Registre des sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.
- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.
- [SGLang — RadixAttention](https://docs.sglang.ai/advanced_features/hicache_design.html) — Documentation consultée le 3 décembre 2026. Hiérarchie de cache et réutilisation de préfixes ; distinction cache, stockage et calcul.
- [NERSC — Roofline performance model](https://docs.nersc.gov/tools/performance/roofline/) — Documentation consultée le 3 décembre 2026. Relier travail arithmétique, trafic mémoire, bande passante et plafond de calcul ; exemples du cours inventés.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [NVIDIA Dynamo v1.6.2 — Offload KV Cache Locally](https://docs.nvidia.com/dynamo/v1.6.2/cli/kv-cache-offloading/overview) — Documentation consultée le 3 décembre 2026. LMCache, HiCache et FlexKV sont des alternatives de backend ; routage conscient du cache et transfert prefill/decode sont des fonctions distinctes.
- [NVIDIA Dynamo v1.6.2 — KVBM configuration](https://docs.nvidia.com/dynamo/v1.6.2/reference/components/kvbm-configuration) — Documentation consultée le 3 décembre 2026. Niveaux mémoire/stockage et politiques de cache ; calculs du cours inventés, pas benchmark du produit.
- [Scality — ADI Technical Whitepaper v2.0](https://www.scality.com/hubfs/Scality-ADI-Technical-Whitepaper.pdf) — Livre blanc fournisseur 2026, consulté le 3 décembre 2026. Pages 34–35 : étage GPU-Direct éphémère et étages durables distincts. Objectifs fournisseur, pas mesure de notre pilote.
- [NVIDIA Dynamo v1.6.2 — Disaggregated serving](https://docs.nvidia.com/dynamo/v1.6.2/kubernetes/disaggregated-serving/overview) — Documentation consultée le 3 décembre 2026. Pools prefill/decode, transfert d’état et prérequis ; distinct du routage et de l’offload de cache.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
