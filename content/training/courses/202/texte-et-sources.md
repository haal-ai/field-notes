# 202 — Prefill, decode et états conservés

Suivons le premier token puis les suivants. Nous calculons le KV cache, examinons ce qui peut être réutilisé et séparons les gains possibles des coûts de lecture et de transfert.

## Objectif

Tracer une génération causale et calculer un budget de KV cache sous des hypothèses explicites.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Le prefill prépare le premier choix de sortie

Le prefill traite le préfixe connu. Dans un decoder causal classique, ses positions peuvent être calculées ensemble, avec le masque approprié.

La sortie de la dernière position fournit les logits du premier token à générer. Cela ne produit pas en parallèle tous les tokens futurs de la réponse.

### Narration

Deux demandes arrivent sur le même service. La première contient un long document ; la seconde attend une longue réponse. Elles mobilisent le même modèle, mais pas de la même façon. Suivons leurs calculs pour comprendre ce qu’il faut accélérer et ce qu’il faut conserver.

La 201 a ouvert les opérations d’un bloc. Nous allons maintenant les replacer dans le temps. Pourquoi la première réponse peut-elle demander une attente différente des suivantes ? Et pourquoi la mémoire augmente-t-elle alors que les poids du modèle restent les mêmes ? Le prefill et le decode permettent de répondre précisément.

Au départ, le moteur connaît le préfixe complet. Prenons trois tokens d’entrée dans un petit exemple. Il peut préparer leurs vecteurs et traverser les blocs avec plusieurs positions traitées ensemble. Le masque causal conserve les dépendances autorisées : la première position ne profite pas de la deuxième simplement parce que le calcul est regroupé.

À la dernière position d’entrée, le modèle produit des logits pour le prochain token. Le service applique sa règle de génération et choisit un candidat. C’est le premier token de sortie visible. Nous ne sommes pas obligés de lancer un passage séparé pour chacune des trois positions d’entrée, puisqu’elles étaient connues dès le départ.

Cette possibilité de travail parallèle ne prédit pas toute la réponse à l’avance. Le cinquième token de notre suite dépendra du quatrième choisi. Dans la génération autorégressive classique que nous suivons, les prochains choix se construisent donc successivement. Des méthodes spéculatives peuvent organiser autrement une partie du travail, mais elles ne sont pas notre hypothèse de calcul ici.

Les poids du modèle n’ont pas changé pendant le prefill. En revanche, les blocs ont produit des états qui dépendent de ce préfixe. Dans les couches à attention causale complète, conserver les keys et values de ces positions évitera une partie du travail lors de l’étape suivante.

Nous allons suivre cet état avec un compteur de positions. C’est plus sûr que de dire vaguement que le modèle se souvient du prompt. Le compteur nous dira ce qui a réellement traversé les blocs, et nous évitera une erreur fréquente : compter un token tout juste choisi comme s’il avait déjà été traité en entrée.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.

## 02 — Un token choisi n’est pas encore une nouvelle ligne de cache

Après le prefill de trois positions, le cache contient les K et V de ces trois positions, dans les couches concernées. Le token 4 vient d’être choisi.

Il faudra traiter ce token 4 en entrée pour produire son état et les logits du token 5. On distingue donc tokens choisis et positions déjà calculées.

### Narration

Juste après le prefill, nous avons trois positions calculées et un premier token de sortie choisi. Le cache décrit les positions qui ont traversé les blocs. Le simple fait de choisir le token suivant n’ajoute pas automatiquement ses keys et values à toutes les couches du modèle.

Notre compteur de cache vaut donc trois positions. Dans chaque couche concernée, nous conservons les keys et values du préfixe. Nous ne conservons pas seulement un mot de résumé. Il s’agit de tableaux numériques dont les dimensions dépendent notamment du nombre de couches, des têtes de key et value et de leur largeur.

Le token quatre est maintenant connu comme identifiant de sortie. Pour avancer, le moteur va le réintroduire dans le modèle à la position suivante. Ses projections produiront alors une nouvelle key et une nouvelle value dans chaque couche d’attention concernée. C’est cette étape de calcul qui fera passer le compteur de trois à quatre.

Cette différence devient utile lorsque l’on compte exactement la mémoire d’une génération. Si l’on s’arrête immédiatement après un token choisi, le dernier token n’a pas forcément été repassé dans le modèle. Pour réserver une capacité, on prend souvent une borne prudente sur les positions possibles ; pour expliquer une trace précise, on compte celles qui ont réellement été traitées.

Ce détail ne doit pas rendre le dimensionnement opaque. Il suffit de définir la lettre utilisée dans la formule. Dans ce cours, la longueur de cache désigne toujours le nombre de positions conservées. Nous ne remplaçons pas silencieusement cette valeur par le nombre total de tokens affichés à l’utilisateur.

Nous savons maintenant ce qui est déjà prêt. Suivons une étape de decode complète pour voir ce que le moteur réutilise et ce qu’il doit encore calculer. Le cache évite des opérations répétées, mais il n’enlève pas le travail de la nouvelle position ni la lecture d’une partie du passé.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.

## 03 — Une étape de decode : réutiliser le passé et calculer le présent

Le token 4 traverse les blocs. Sa query utilise les K/V conservés des positions précédentes et ceux de la position courante autorisée.

Après ce passage, les états vont jusqu’à la position 4 et les logits permettent de choisir le token 5. Les anciennes projections K/V ne sont pas recalculées dans notre cas causal inchangé.

### Narration

Le moteur prend le token quatre choisi et prépare sa représentation à la quatrième position. Dans la première couche d’attention, il calcule les projections nécessaires pour cette nouvelle position. Il dispose déjà des keys et values du préfixe pour cette couche.

La nouvelle query consulte les positions autorisées. Elle calcule ses rapprochements avec les keys conservées, ainsi qu’avec la key courante selon le masque du modèle. Les coefficients servent à combiner les values. Puis les autres opérations du bloc transforment le résultat avant son passage à la couche suivante.

À chaque couche, le moteur utilise l’état de cette couche. Il ne suffit pas de garder un seul cache global qui remplacerait tous les blocs. Les représentations et leurs projections diffèrent entre couches. Le calcul du présent progresse donc dans la profondeur du modèle, avec les états appropriés à chaque étape.

À la fin du passage, le moteur produit les logits pour le token cinq. Le service peut choisir ce prochain token. Le cache va maintenant jusqu’à la quatrième position. Si la génération continue, le cinquième token choisi sera traité à son tour. La boucle avance d’une position calculée à chaque étape classique de decode.

Les anciennes keys et values restent valables parce que le préfixe et les règles de calcul correspondantes n’ont pas changé. Cela suppose notamment le même modèle, le bon ordre et les mêmes paramètres de position. Réutiliser un état calculé pour un autre préfixe serait un changement du problème, pas une accélération équivalente.

Nous pouvons donc décrire le gain sans exagérer : nous évitons de recalculer certaines projections du passé. Nous ne transformons pas une longue conversation en opération de coût constant. Plus de positions conservées peuvent encore signifier davantage de données à lire et davantage de rapprochements pour la nouvelle query. Regardons cette différence avant de compter les octets.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.

## 04 — Réutiliser ne veut pas dire ne plus lire

Pour une tête classique, une query de decode compare son vecteur à T keys accessibles. Éviter de recalculer les anciens K/V ne supprime pas cette lecture.

Les nombres d’opérations ne prédisent pas seuls le débit réel : forme des matrices, batching, kernels et mémoire interviennent aussi.

### Narration

Pour comprendre la limite du cache, séparons calculer un état et le relire. Le moteur a déjà calculé les keys et values des positions précédentes. Mais la nouvelle query doit encore utiliser cet état pour produire sa propre combinaison. Ce travail dépend de la longueur accessible.

Avec quatre positions accessibles, une tête compare la nouvelle query à quatre keys. Avec mille positions accessibles, elle la compare à mille keys dans notre attention complète classique. Nous isolons ici le nombre de rapprochements ; la largeur des vecteurs et les autres opérations ne disparaissent pas de chaque comparaison.

Sans réutilisation, une implémentation naïve pourrait refaire aussi les projections et les sorties des positions déjà traitées pour chaque nouveau token. Le cache évite cette répétition. Pendant le decode, on peut se concentrer sur la nouvelle position, en réutilisant les états passés qui restent valides.

Il serait pourtant faux d’en déduire qu’une réponse deux fois plus longue coûte exactement deux fois plus, ou qu’un contexte deux fois plus grand divise forcément le débit par deux. Les formes de calcul, les couches du modèle, le regroupement des requêtes et les optimisations de mémoire changent le comportement mesuré. Les nombres d’opérations expliquent une tendance, pas une durée universelle.

Les kernels d’attention peuvent organiser les lectures pour éviter de grands tableaux intermédiaires. Ils ne doivent pas changer le résultat mathématique attendu au-delà des effets numériques admis. Une représentation qui ne matérialise pas toute la matrice des scores peut donc rester une attention complète, même si son dessin mémoire diffère de la formule sur papier.

Cette distinction prépare le diagnostic d’un service lent. Nous regarderons si le travail attend le calcul, les données, le scheduler ou une autre ressource. Avant cela, il faut savoir combien de données le cache représente. Sa taille se calcule assez simplement pour notre cas classique, si nous utilisons les bons nombres de têtes et les bonnes unités.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [vLLM — Paged attention](https://docs.vllm.ai/en/latest/design/paged_attention/) — Documentation consultée le 3 décembre 2026. Organisation des blocs logiques et physiques de KV cache ; ne confond pas avec une réduction de la quantité utile de données.

## 05 — Calculer un KV cache classique en octets

Hypothèses : 32 couches à attention complète, 8 têtes KV, largeur 128, K et V à 2 octets chacun. Par position : 2×32×8×128×2 = 131072 octets, soit 128 KiB.

4096 positions occupent 512 MiB par requête. Seize requêtes de cette même longueur occupent 8 GiB, hors allocations et autres mémoires.

### Narration

Notre exemple de dimensionnement est maintenant défini. Il comporte trente-deux couches d’attention complète, huit têtes de key et value par couche et cent vingt-huit composantes par tête. Chaque composante occupe deux octets. Nous comptons les keys et les values, donc deux ensembles de données.

Pour une position, nous multiplions ces cinq facteurs. Deux, pour key et value ; trente-deux couches ; huit têtes ; cent vingt-huit composantes ; puis deux octets. Le résultat vaut cent trente et un mille soixante-douze octets. Cela représente cent vingt-huit kibioctets. Un kibioctet vaut mille vingt-quatre octets.

Avec quatre mille quatre-vingt-seize positions conservées, la taille devient cinq cent trente-six millions huit cent soixante-dix mille neuf cent douze octets. Nous afficherons surtout cinq cent douze mébioctets, soit un demi-gibioctet. Ces unités binaires évitent de mélanger un milliard d’octets et une puissance de deux.

Seize requêtes de cette même longueur occupent huit gibioctets pour ces seuls états utiles. Si les requêtes ont des longueurs différentes, nous additionnons leurs positions conservées au lieu de multiplier automatiquement par la longueur maximale annoncée du service. Le moteur peut cependant réserver ses blocs selon une autre politique d’allocation.

Ce chiffre n’inclut pas les poids, les activations temporaires, les espaces de travail ou la perte liée au rangement des blocs. Il ne prouve donc pas qu’une machine avec huit gibioctets libres pourrait servir exactement ces seize requêtes. Il donne la partie utile du cache sous nos hypothèses explicites.

Nous avons utilisé huit têtes KV et non un nombre de queries choisi au hasard. Ce détail change fortement le résultat lorsque plusieurs queries partagent les mêmes keys et values. Regardons cette économie avant de toucher à la précision des nombres conservés.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.

## 06 — Le partage des têtes réduit certains états, pas tout le modèle

À hypothèses égales, passer de 32 têtes KV à 8 divise cette taille utile par 4. Cela ne divise pas automatiquement toute la mémoire ou le temps par 4.

Le nombre de têtes query peut rester différent. Il faut relever num_key_value_heads, pas déduire le cache de la seule largeur cachée.

### Narration

La leçon deux cent un a distingué les têtes parallèles et les blocs successifs. Utilisons cette distinction. Une tête query pose une question aux données conservées dans les têtes key et value. Avec la grouped-query attention, plusieurs têtes query partagent ces mêmes données. Le cache n’a pas à conserver une copie indépendante de ces données pour chaque query.

Prenons trente-deux têtes de query et huit têtes KV. Chaque groupe KV sert ici quatre queries. Le cache utile de notre exemple précédent reste calculé avec huit têtes. Si nous avions trente-deux têtes KV avec les mêmes couches, la même largeur et la même précision, il serait quatre fois plus grand.

Pour quatre mille quatre-vingt-seize positions, nous comparons donc cinq cent douze mébioctets à deux gibioctets, uniquement pour ces états. Cette comparaison garde tous les autres facteurs identiques. Elle ne dit pas que deux modèles réels différents ont forcément ces mêmes caractéristiques ou la même qualité.

Le facteur quatre ne s’applique pas à toute l’inférence. Les queries doivent encore être calculées. Les poids des autres projections, le réseau feed-forward et les espaces de travail ne se réduisent pas tous dans la même proportion. Un gain de taille dans un composant ne constitue donc pas une mesure de vitesse du service entier.

La configuration publiée de Qwen que nous avons lue utilise un autre rapport : vingt-quatre queries pour quatre têtes KV dans ses couches d’attention complète. Il faut lire ses dimensions et ses types de couches au lieu de lui appliquer directement notre configuration fictive à trente-deux couches identiques.

Nous disposons maintenant de deux leviers distincts : combien de vecteurs doivent être conservés, et combien d’octets chaque composante occupe. Le premier vient de l’architecture et de l’état demandé. Le second dépend du format de stockage et du support du moteur. Le changer demande une vérification numérique et opérationnelle, pas seulement une division sur un tableau.

### Sources

- [Grouped-query attention](https://arxiv.org/abs/2305.13245v3) — Recherche 2023 ; référence de mécanisme. Plusieurs têtes query partagent des têtes key/value ; le ratio dépend de la configuration.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.

## 07 — Changer le format du cache demande un support réel

Réduire chaque composante de 2 octets à 1 octet diviserait par deux le volume brut de notre exemple. Échelles, métadonnées et allocations peuvent ajouter un surcoût.

La quantification des poids et celle du KV cache sont des choix distincts. Formats, kernels, matériel et qualité doivent être vérifiés ensemble.

### Narration

Nous conservons les mêmes couches, les mêmes têtes et les mêmes positions. Que se passe-t-il si une composante occupe un octet au lieu de deux ? Dans la formule brute, un facteur est divisé par deux. Le volume des valeurs serait donc divisé par deux, toutes choses égales par ailleurs.

Notre requête de cinq cent douze mébioctets passerait ainsi à deux cent cinquante-six mébioctets pour ses valeurs utiles. Mais un format réel peut ajouter des échelles ou d’autres métadonnées. Le moteur range aussi ces données dans des blocs. Le total alloué ne suit donc pas nécessairement cette division exacte.

La représentation des nombres change. Deux octets peuvent par exemple représenter du bfloat seize, un format flottant. Un octet peut servir à certains formats flottants sur huit bits ou à d’autres représentations quantifiées. Le nom du format doit être précisé ; un simple nombre de bits ne décrit pas toutes ses propriétés numériques.

Le moteur et le matériel doivent savoir exécuter ce choix. Une option affichée dans une documentation n’est pas une garantie pour tous les modèles et toutes les cartes. Il faut vérifier la combinaison supportée, puis comparer les résultats sur les tâches attendues et les durées réellement observées.

La précision des poids ne définit pas automatiquement celle du cache. Un modèle chargé avec des poids compacts peut garder ses keys et values dans un autre format. À l’inverse, réduire l’état du cache ne signifie pas que les matrices de paramètres ont changé. Nous reviendrons à ces différentes occupations dans la 203.

Ce levier peut permettre davantage de positions ou de requêtes dans la même mémoire, mais ce potentiel demande une mesure du système complet. Nous n’annonçons pas de gain de débit à partir des seuls octets. Un autre levier touche plutôt le nombre de positions conservées : certaines couches sont conçues pour ne regarder qu’une fenêtre de l’historique.

### Sources

- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.

## 08 — Une fenêtre ou un bloc hybride change la formule

Pour des couches réellement limitées à W positions, le stockage peut plafonner selon W et leur implémentation. Tronquer arbitrairement un modèle à attention complète n’est pas une opération équivalente.

Un modèle hybride demande de compter séparément les couches complètes, les fenêtres et les états récurrents ou linéaires.

### Narration

La formule précédente supposait que toutes les couches conservaient l’ensemble des positions utiles de l’historique. Certaines architectures choisissent une attention sur une fenêtre. Dans ce cas, une couche ne consulte qu’un nombre limité de positions récentes selon ses règles.

Imaginons que toutes les couches de notre exemple soient réellement conçues pour une fenêtre de mille vingt-quatre positions. Le volume utile maximal de ces couches serait alors cent vingt-huit mébioctets par requête, au lieu de cinq cent douze pour quatre mille quatre-vingt-seize positions conservées. Nous avons changé l’hypothèse d’architecture, pas simplement trouvé une compression gratuite du même calcul.

Supprimer les anciennes keys d’un modèle qui en a besoin change son comportement. Le moteur ne peut pas garantir la même réponse en retirant arbitrairement trois quarts de l’historique. Une fenêtre doit correspondre à ce que le modèle et son implémentation supportent. Les effets à travers plusieurs blocs demandent aussi de suivre leur organisation réelle.

Un modèle hybride peut mêler plusieurs types de couches. Certaines gardent une attention complète ; d’autres utilisent un état de taille ou de forme différente. Nous additionnons alors les parties avec leurs propres règles. Appliquer le maximum de contexte à toutes les couches comme si elles étaient identiques peut fortement fausser le budget.

La configuration Qwen consultée fournit par exemple des paramètres pour ses couches d’attention linéaire en plus des champs d’attention complète. Ces paramètres ne suffisent pas à eux seuls à garantir la quantité effectivement allouée par un moteur. Il faut aussi regarder le code de l’état et sa précision, puis vérifier l’exécution.

Cette discipline évite une fausse promesse : faire tenir un long contexte sur le papier sans avoir compté ses différents états. Nous allons maintenant regarder une réutilisation qui conserve le même préfixe plutôt que le tronquer. Elle est particulièrement utile lorsque plusieurs demandes commencent exactement par les mêmes tokens.

### Sources

- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.

## 09 — Réutiliser un préfixe exact entre plusieurs demandes

Le prefix caching peut réutiliser des états de tokens identiques au même endroit, avec les paramètres compatibles. Il évite une partie du prefill ; il ne fournit pas une réponse déjà rédigée.

Les différences de tokens, de modèle ou de contexte invalident la partie correspondante. Isolation, capacité et éviction restent à gérer.

### Narration

Supposons que deux demandes commencent par les mêmes mille tokens de consignes et de documentation. Leurs vingt tokens suivants diffèrent. Si le moteur reconnaît le préfixe exact et conserve son état compatible, il peut éviter de recalculer une partie de ce début commun.

Ce partage porte sur des états de calcul. Il ne signifie pas que les deux réponses seront identiques. Les parties différentes de la demande doivent encore être traitées, puis la génération doit suivre leur contexte respectif. Le prefix caching n’est donc pas un cache de réponses finales ni une recherche sémantique de textes proches.

L’identité doit être définie au niveau attendu par le moteur. Deux phrases équivalentes pour un humain peuvent donner des tokens différents. Un changement tôt dans le préfixe peut aussi invalider l’état des positions suivantes, car leur calcul dépendait de ce qui les précédait. Le modèle et les règles de position doivent rester compatibles.

L’allocation par blocs peut imposer une granularité. Le moteur réutilise les morceaux qu’il sait identifier et conserver ; il ne promet pas toujours de réemployer exactement tous les tokens communs que nous avons comptés dans la phrase. La documentation du moteur explique les clés et les limites de ce mécanisme.

Le cache occupe de la mémoire et peut être évincé. Un résultat excellent sur un préfixe déjà chaud ne prédit donc pas automatiquement le temps d’une première demande ou d’un trafic très varié. Pour comparer, il faut séparer les essais à cache chaud et les essais à cache froid, puis regarder ce qui représente l’usage réel.

Enfin, le partage ne doit pas supprimer les limites entre utilisateurs. Les informations et les effets observables de cache demandent une isolation adaptée au service. Nous approfondirons les protocoles et les contrôles côté agents dans une autre branche. Ici, retenons que gagner du prefill ne retire ni les besoins de sécurité ni les lectures nécessaires au decode.

### Sources

- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.

## 10 — Déplacer le cache peut coûter plus que le recalcul évité

Transférer 512 MiB sur un chemin de 25 Go/s prend au moins environ 21,5 ms de données seules, avec des unités décimales pour le débit.

Latence, protocole, copies, contention et synchronisation s’ajoutent. Le transfert doit être comparé au travail évité ; séparer prefill et decode n’est pas un gain automatique.

### Narration

Un moteur peut séparer les ressources qui font le prefill de celles qui font le decode. Cela permet d’adapter leur capacité à des profils de travail différents. Mais les données nécessaires doivent arriver à destination. Le KV cache ne se transporte pas gratuitement parce qu’il a déjà été calculé.

Prenons notre cache utile de cinq cent douze mébioctets. Le chemin offre, dans cet exemple inventé, vingt-cinq gigaoctets par seconde dans le sens du transfert. Nous utilisons un gigaoctet décimal, soit un milliard d’octets. Le volume du cache reste lui exprimé avec des unités binaires ; il faut donc convertir avant de diviser.

Le volume vaut un peu plus de cinq cent trente-six millions d’octets. En le divisant par vingt-cinq milliards d’octets par seconde, nous obtenons environ zéro virgule zéro deux un cinq seconde. Cela fait vingt et une virgule cinq millisecondes. C’est une borne idéale pour les données seules, pas une mesure de réseau ni un délai de service garanti.

Il faut ajouter les coûts du chemin réel : lancement du transfert, protocole, copies éventuelles, concurrence avec les autres flux et synchronisation avec les calculs. Le débit publié d’un lien ne garantit pas que notre cache utilisera toute cette capacité à lui seul. Certains transferts peuvent aussi se superposer à du calcul ; cela doit être démontré dans le système mesuré.

Le bon choix dépend du travail évité et de la charge. Si déplacer l’état prend davantage de temps que ce que nous économisons, la séparation peut être défavorable pour ce cas. À l’inverse, elle peut faciliter le partage des ressources ou augmenter le service utile sur un trafic adapté. La 204 examinera cet arbitrage au niveau du moteur.

Nous avons jusqu’ici parlé de volumes et d’étapes internes. Pour l’utilisateur, ces opérations apparaissent sous forme d’attente avant le premier token et de rythme de génération ensuite. Finissons par un calcul simple qui sépare ces deux observations sans les attribuer trop vite à une seule cause matérielle.

### Sources

- [SGLang — Prefill/decode disaggregation](https://docs.sglang.ai/advanced_features/pd_disaggregation.html) — Documentation consultée le 3 décembre 2026. Séparer les ressources de prefill et decode entraîne un transfert d’état ; dépendances et connecteurs documentés.

## 11 — Mesurer le premier token et la réponse complète

Exemple inventé : 200 ms avant le premier token, puis 20 intervalles de 30 ms. La réponse de 21 tokens arrive en 800 ms.

TTFT (time to first token) et délais entre tokens décrivent des moments différents. Leur valeur côté utilisateur peut inclure réseau, file et autres traitements.

### Narration

Plaçons-nous du côté de l’utilisateur. Le temps avant le premier token s’appelle souvent TTFT, pour time to first token. Il va du début de mesure choisi jusqu’à l’arrivée du premier morceau de sortie correspondant. Sa définition exacte doit accompagner le chiffre, car un client et un serveur ne voient pas toujours le même début ni la même fin.

Prenons deux cents millisecondes avant le premier token. Notre exemple inventé produit ensuite vingt autres tokens, avec trente millisecondes entre deux arrivées successives. Il y a donc vingt intervalles après le premier token, pour une réponse de vingt et un tokens au total.

Les vingt intervalles représentent six cents millisecondes. En ajoutant les deux cents du départ, nous obtenons huit cents millisecondes jusqu’au dernier token. Multiplier vingt et un par trente puis ajouter deux cents compterait un intervalle supplémentaire. Le nombre de tokens et le nombre d’intervalles ne sont pas identiques dans cette définition.

Le premier délai peut inclure une file d’attente, du prefill et des échanges réseau. Les intervalles suivants peuvent refléter le decode, mais aussi le regroupement des messages envoyés au client ou des attentes dans le service. Un chiffre observé ne suffit donc pas à désigner directement une mémoire trop lente ou un GPU insuffisant.

Un service peut aussi produire des tokens internes qui ne sont pas tous montrés immédiatement. Il faut alors préciser si la mesure concerne les tokens du moteur, les morceaux de texte transmis ou le texte visible. Pour comparer deux essais, nous conservons le même périmètre et nous comptons les erreurs ou interruptions au lieu de les faire disparaître.

Nous pouvons maintenant relier attente, cache et progression. Un long prefill et un long decode ne posent pas exactement les mêmes questions. Nous disposons aussi d’un budget d’état pour préparer la capacité. Il reste à reprendre la configuration hybride réelle de la 201, afin de bien marquer où notre formule classique s’applique et où elle doit être complétée.

### Sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.

## 12 — Appliquer la bonne formule à la bonne partie du modèle

Pour les 16 couches full attention de la configuration Qwen consultée : 2×16×4×256×2 = 65536 octets par position à 2 octets par composante. À 4096 positions : 256 MiB.

Ce calcul exclut les 48 couches linear attention, les poids et tous les autres états. Il ne dimensionne pas le modèle complet.

### Narration

Revenons à la configuration publiée que nous avons ouverte dans la 201. Elle contient seize couches d’attention complète, quatre têtes KV et une largeur de tête de deux cent cinquante-six. Nous pouvons calculer la partie correspondante de l’état, à condition d’annoncer le format choisi.

Supposons deux octets par composante de ces keys et values. Deux ensembles, seize couches, quatre têtes, deux cent cinquante-six composantes et deux octets donnent soixante-cinq mille cinq cent trente-six octets par position. Cela représente soixante-quatre kibioctets pour cette partie du modèle.

À quatre mille quatre-vingt-seize positions conservées, nous obtenons deux cent cinquante-six mébioctets. Ce nombre est le résultat de notre hypothèse de format appliquée aux champs des couches complètes. Ce n’est ni une mesure d’occupation du moteur ni le total mémoire du modèle Qwen.

Les quarante-huit couches d’attention linéaire conservent leurs propres états selon l’implémentation. Elles ne valent pas zéro parce que nous ne leur avons pas appliqué la formule du cache complet. Il faut aussi compter leurs buffers, les allocations temporaires et les autres composants. La bonne démarche est d’additionner les budgets documentés puis de vérifier ce que le moteur alloue réellement.

Vous pouvez maintenant lire un budget de cache en posant quatre questions : quelles couches, quelles têtes, quelles positions et quel format ? Si l’un de ces éléments manque, une formule précise en apparence peut donner un résultat faux. Les exercices changent les nombres pour vérifier ce raisonnement plutôt que la mémoire d’un seul exemple.

La 203 élargit le bilan : poids, cache, activations, espaces de travail et transferts doivent cohabiter dans la mémoire disponible. Nous verrons pourquoi un modèle peut tenir sur une carte tout en laissant trop peu de place pour servir le trafic, et pourquoi conserver plus d’état n’est utile que si la machine peut aussi le fournir assez vite au calcul.

### Sources

- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.

## Exercices facultatifs

### Un prefill traite 5 positions puis choisit le token 6. Combien de positions ont déjà leur état calculé, à cet instant ?

5

Le prefill a traité les cinq positions ; la sixième le sera au passage suivant.

### Un cache classique compte 4 couches, 2 têtes KV, largeur 8, 2 octets par composante et 100 positions. Quel volume utile pour K et V ?

25600 octets.

2 × 4 × 2 × 8 × 2 × 100 = 25600 octets.

### Premier token à 100 ms, puis 9 intervalles de 20 ms. Combien de temps jusqu’au dernier token ?

280 ms pour 10 tokens.

100 + 9×20 = 280 ms ; 1 premier token et 9 suivants.

### Une configuration hybride a 12 couches full attention et 36 couches avec un autre état. Peut-on calculer tout son cache comme 48 couches full attention ?

Non ; il faut additionner les états propres à chaque type.

La formule classique couvre seulement les couches auxquelles ses hypothèses s’appliquent.

## Glossaire

- **Prefill** : Traitement du préfixe connu pour préparer l’état et le premier choix de sortie.
- **Decode** : Étapes successives qui traitent les nouveaux tokens et permettent les choix suivants.
- **KV cache** : Key/value cache : états conservés dans les couches concernées pour éviter de recalculer les K/V passés compatibles.
- **KiB, MiB, GiB** : Unités binaires : 1024 octets, 1024² octets, 1024³ octets.
- **Prefix caching** : Réutilisation d’états compatibles pour un début de séquence identique ; pas un cache de réponses.
- **TTFT** : Time to first token : délai avant le premier token selon un début et une fin de mesure explicités.
- **Cache chaud** : État de calcul déjà disponible et réutilisable pour l’essai.
- **Cache froid** : État utile absent : il faut le calculer ou le charger.

## Registre des sources

- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.
- [Grouped-query attention](https://arxiv.org/abs/2305.13245v3) — Recherche 2023 ; référence de mécanisme. Plusieurs têtes query partagent des têtes key/value ; le ratio dépend de la configuration.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.
- [vLLM — Paged attention](https://docs.vllm.ai/en/latest/design/paged_attention/) — Documentation consultée le 3 décembre 2026. Organisation des blocs logiques et physiques de KV cache ; ne confond pas avec une réduction de la quantité utile de données.
- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.
- [SGLang — Prefill/decode disaggregation](https://docs.sglang.ai/advanced_features/pd_disaggregation.html) — Documentation consultée le 3 décembre 2026. Séparer les ressources de prefill et decode entraîne un transfert d’état ; dépendances et connecteurs documentés.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
