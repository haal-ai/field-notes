# 204 — Servir plusieurs demandes : vLLM et SGLang

Un moteur partagé doit choisir quelles demandes admettre, les regrouper et gérer leur état. Nous suivons une petite file pour comprendre les mécanismes de vLLM et SGLang, puis préparer un pilote comparable.

## Objectif

Expliquer batching, allocation de cache et admission, puis choisir les mesures et vérifications d’un service d’inférence.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Un moteur de service organise le travail, pas seulement le modèle

Le moteur reçoit des requêtes, vérifie leur forme, les place en attente ou les admet, exécute le modèle et renvoie les résultats. Le modèle et son format doivent être supportés.

vLLM et SGLang proposent des moteurs ouverts. L’application, l’identité, les droits et l’exploitation du service restent des responsabilités à organiser.

### Narration

Notre moteur répond correctement à une personne. Maintenant, dix collègues se connectent. Ajouter leurs demandes dans une file ne suffit pas : il faut organiser la mémoire et le calcul sans faire attendre tout le monde. Nous allons voir comment deux moteurs, vLLM et SGLang, organisent ce travail.

Nous savons ce qu’une requête calcule et quelle mémoire elle peut demander. Sur une machine partagée, plusieurs demandes arrivent pendant que d’autres génèrent encore leur réponse. Le moteur doit organiser ce travail au lieu de lancer chaque requête comme si elle possédait seule la machine.

Le trajet commence à l’interface de service. Une application envoie des messages et des paramètres selon le format attendu. Le serveur vérifie la demande, choisit la configuration disponible et décide quand le travail peut commencer. Une requête reçue n’est donc pas nécessairement une requête déjà en calcul sur le GPU.

Le scheduler est la partie qui organise les étapes. Il tient compte des demandes actives, de celles qui attendent, des limites de calcul et du cache disponible. Une fois les données prêtes, il regroupe du travail pour le modèle et récupère les résultats. Le service transmet ensuite le texte ou d’autres sorties au client.

vLLM et SGLang fournissent des moteurs ouverts pour réaliser cette partie de l’inférence. Ils documentent des modèles, des formats, des kernels et des optimisations supportés. Nous allons expliquer leurs mécanismes avec des exemples communs, sans déclarer un vainqueur universel ni supposer que toutes leurs options sont interchangeables.

L’application reste distincte du moteur. Elle porte le besoin métier, les droits de l’utilisateur et les outils éventuellement utilisés par un agent. Le moteur peut produire une proposition d’appel d’outil, mais cela ne lui donne pas automatiquement l’autorité d’exécuter cet outil dans votre entreprise.

Pour comprendre les réglages, nous allons suivre de petites files de requêtes. Les durées et tailles choisies pour le cours sont inventées, puis calculées dans un simulateur fourni. Ce simulateur montre les décisions d’ordonnancement ; il n’exécute pas de modèle et ses résultats ne sont pas un benchmark des moteurs réels.

### Sources

- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.

## 02 — Décrire les demandes avant de choisir un réglage

Trois demandes inventées : A, 64 tokens d’entrée et 256 de sortie ; B, 4096 et 32 ; C, 128 et 64. Elles ne présentent pas le même travail ni la même durée de conservation d’état.

Les longueurs, le nombre de demandes actives et leur rythme d’arrivée sont plus utiles qu’un simple nombre d’utilisateurs.

### Narration

Un nombre d’utilisateurs ne décrit pas suffisamment le trafic. Une personne peut envoyer un court message ou un gros ensemble de fichiers. Deux services avec cent utilisateurs peuvent donc demander des quantités de calcul et de mémoire très différentes au même moment.

Prenons trois demandes fictives. A contient soixante-quatre tokens d’entrée et demande deux cent cinquante-six tokens de sortie. B contient quatre mille quatre-vingt-seize tokens d’entrée et trente-deux de sortie. C contient cent vingt-huit tokens d’entrée et soixante-quatre de sortie. Nous avons choisi ces tailles pour distinguer leurs profils.

La demande B apporte un gros travail initial. La demande A garde une génération plus longue. Leur coût réel dépend du modèle et du moteur, mais nous savons déjà qu’elles ne se résument pas au même nombre de tokens totaux distribués de la même façon dans le temps. La file doit organiser leurs besoins simultanés.

Le rythme d’arrivée ajoute une autre dimension. Si dix demandes arrivent ensemble, l’attente ne ressemble pas forcément à dix demandes réparties sur une minute. Les périodes calmes et les pointes doivent donc être représentées dans le pilote. Une moyenne lissée peut cacher le moment où la file grossit.

Le niveau de service attendu compte aussi. Une réponse interactive a besoin d’un délai acceptable avant le premier token et pendant la génération. Une tâche de nuit peut tolérer plus d’attente si le résultat est prêt avant une échéance. Ces choix influencent les limites d’admission et la manière de regrouper le travail.

Nous gardons donc les longueurs et les arrivées avec les résultats. Pour isoler le mécanisme de regroupement, notre prochain exemple supposera que les préfixes sont déjà prêts et que chaque étape de decode prend le même temps. Cette hypothèse retire une difficulté à la fois ; nous réintroduirons ensuite les prefills longs et la mémoire.

### Sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.

## 03 — Le continuous batching remplace les demandes terminées

Simulateur inventé : trois places de decode, cinq étapes, une sortie par place active et par étape. A finit après 2 étapes, B après 5, C après 3.

Un lot statique produit 10 tokens sur 15 places-étapes. En remplaçant A par D et C par E, notre lot continu utilise les 15 places. Même durée d’étape et prefills déjà faits : ce sont des hypothèses, pas un gain mesuré.

### Narration

Un batch regroupe des lignes de travail qui utilisent le même modèle. Dans un lot statique simple, on peut attendre que toutes les requêtes initiales terminent avant de lancer un nouveau lot. Les requêtes courtes laissent alors des places inutilisées pendant que la plus longue continue.

Notre petit simulateur dispose de trois places et de cinq étapes de decode. Une place active produit un token à chaque étape. A a besoin de deux étapes, B de cinq et C de trois. Nous supposons les préfixes déjà traités et des étapes de même durée, quelle que soit leur occupation. Ces hypothèses rendent le dessin calculable.

Avec un lot statique, les sorties utiles sont deux plus cinq plus trois, soit dix tokens. Les trois places sur cinq étapes offrent quinze places-étapes. Cinq restent vides après la fin des demandes courtes. Ce nombre décrit le rangement de notre simulateur, pas l’utilisation réelle d’un GPU.

Un lot continu peut admettre une autre demande dès qu’une place se libère. Nous mettons D, qui a besoin de trois étapes, après A. Puis E, qui a besoin de deux étapes, après C. D travaille aux étapes trois, quatre et cinq ; E aux étapes quatre et cinq. Nous produisons ainsi quinze tokens dans les quinze places de cet exemple.

Le gain réel n’est pas automatiquement de cinquante pour cent. Dans un moteur, admettre D et E peut demander du prefill et du cache, et une étape plus remplie peut durer plus longtemps. Le simulateur isole l’intérêt de ne pas attendre la fin d’un lot entier. Les autres coûts devront être remis dans la mesure.

Le continuous batching est donc une règle d’admission et d’ordonnancement, pas une accélération magique de chaque requête. Pour l’utiliser, le moteur doit aussi ranger l’état de demandes de longueurs différentes. C’est le rôle de l’allocation de cache par blocs que nous allons ouvrir maintenant.

### Sources

- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.

## 04 — Ranger le cache par blocs plutôt que réserver partout le maximum

Avec des blocs fictifs de 4 positions, une requête de longueur 5 utilise 2 blocs et celle de longueur 7 en utilise aussi 2. On stocke 12 positions utiles dans 16 places allouées.

Le moteur relie les blocs logiques aux blocs physiques. Cette organisation limite certains gaspillages ; elle ne réduit pas les données utiles K/V elles-mêmes.

### Narration

Les demandes de notre file n’ont pas toutes la même longueur. Réserver dès le départ leur maximum possible dans une grande zone continue peut gaspiller de la place. Une allocation par blocs permet de donner de la mémoire au fur et à mesure et de réutiliser les blocs libérés.

Prenons des blocs inventés de quatre positions. La demande A conserve cinq positions. Elle utilise donc deux blocs, soit huit places, avec trois places encore vides dans le dernier bloc. La demande B conserve sept positions. Elle utilise elle aussi deux blocs, avec une place vide.

Au total, douze positions utiles occupent seize places allouées. Quatre places sont inutilisées à cet instant, soit un quart de l’allocation. L’exemple montre que le rangement par blocs peut encore avoir un gaspillage interne. Une taille de bloc n’est donc pas un synonyme de mémoire entièrement utile.

Le moteur conserve une table de correspondance. Les positions logiques d’une requête peuvent pointer vers différents blocs physiques, sans imposer que toute la requête occupe une seule zone continue. Les kernels doivent savoir lire cette organisation. C’est une partie importante de l’attention paginée. C’est notamment l’organisation employée par vLLM pour ses pages de mémoire.

La pagination ne compresse pas automatiquement les composantes de chaque key et value. Le volume utile de la 202 reste à fournir, auquel s’ajoutent le rangement et ses métadonnées. Le gain vient notamment d’une allocation plus souple et de la réutilisation de zones, pas du remplacement arbitraire des états par moins de valeurs.

Les choix réels dépendent de la version et du type de cache. Certains états hybrides imposent des règles différentes. Nous lisons donc l’implémentation supportée avant d’appliquer notre petit calcul à une production. Et lorsque des préfixes sont partagés, le routage et la politique d’éviction deviennent aussi importants que la taille des blocs.

### Sources

- [vLLM — Paged attention](https://docs.vllm.ai/en/latest/design/paged_attention/) — Documentation consultée le 3 décembre 2026. Organisation des blocs logiques et physiques de KV cache ; ne confond pas avec une réduction de la quantité utile de données.

## 05 — La réutilisation de préfixe dépend aussi du routage

Un préfixe chaud sur une instance ne profite pas forcément à une requête envoyée sur une autre. Le routage, la capacité et l’éviction influencent la réutilisation.

Un taux de succès doit annoncer son dénominateur : requêtes, blocs ou tokens. Ces mesures ne sont pas interchangeables.

### Narration

La 202 a expliqué ce qu’un préfixe identique permet de réutiliser. Nous ne refaisons pas ce mécanisme. Dans un service partagé, une autre question apparaît : la nouvelle demande arrive-t-elle sur l’instance qui possède cet état, et cet état y est-il encore disponible ?

Imaginons deux instances du même modèle. Le préfixe courant de l’équipe est chaud sur la première. Si le routeur envoie la demande suivante à la seconde, elle peut devoir refaire ce travail. Envoyer toujours vers la première favorise la localité, mais peut aussi y créer une file alors que l’autre dispose de capacité libre.

La politique doit donc rapprocher localité et équilibre de charge. Le bon choix dépend du coût du prefill évité, du temps d’attente ajouté et de la possibilité de transférer l’état. Le nom d’un cache ou d’un routeur ne donne pas une règle universelle qui optimiserait tous ces facteurs à la fois.

La mesure de succès demande aussi un dénominateur clair. Quarante réutilisations sur soixante recherches donnent deux tiers pour les recherches comptées. Mais si les blocs n’ont pas tous la même quantité utile, ce rapport ne décrit pas directement la part des tokens ou du calcul économisée. Une requête peut aussi réutiliser une partie de son début et recalculer la suite.

SGLang documente une organisation de cache à plusieurs niveaux, et vLLM documente la réutilisation automatique des préfixes ainsi que des mécanismes de transfert. Il faut regarder le modèle et le backend réellement utilisés. Ces familles de capacités ne sont pas des propriétés exclusivement réservées à un seul projet pour toujours.

Enfin, la localité doit respecter l’isolation des utilisateurs et les règles de données du service. Une optimisation de cache n’autorise pas un partage métier interdit. Nous pouvons maintenant remettre les longs prefills dans notre petite file : même avec une bonne localité, ils risquent de retarder les étapes de decode si le scheduler ne répartit pas leur travail.

### Sources

- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.
- [SGLang — RadixAttention](https://docs.sglang.ai/advanced_features/hicache_design.html) — Documentation consultée le 3 décembre 2026. Hiérarchie de cache et réutilisation de préfixes ; distinction cache, stockage et calcul.
- [SGLang — Prefill/decode disaggregation](https://docs.sglang.ai/advanced_features/pd_disaggregation.html) — Documentation consultée le 3 décembre 2026. Séparer les ressources de prefill et decode entraîne un transfert d’état ; dépendances et connecteurs documentés.

## 06 — Découper le prefill pour laisser avancer le decode

Budget inventé de 1024 tokens de travail par itération : 8 positions de decode plus 3 chunks de prefill de 256 font 776. Un quatrième chunk entier ferait 1032 et dépasserait ce budget.

Le chunked prefill répartit le travail d’un long préfixe entre itérations. Le nombre de tokens est un budget d’ordonnancement, pas une durée identique par token.

### Narration

Une longue entrée peut monopoliser une grande étape de calcul avant que les demandes déjà actives puissent produire leur token suivant. Le chunked prefill découpe ce préfixe en morceaux et permet au scheduler d’intercaler d’autres travaux. Le but est de maîtriser le partage des ressources.

Prenons un budget fictif de mille vingt-quatre tokens de travail par itération. Huit requêtes sont déjà en decode ; nous réservons une nouvelle position pour chacune. Il reste donc mille seize places dans ce budget pour du prefill, avant de tenir compte des autres contraintes du moteur.

Dans notre règle d’exercice, les morceaux de prefill font deux cent cinquante-six tokens et nous ne les divisons pas davantage. Trois morceaux utilisent sept cent soixante-huit tokens. Avec les huit positions de decode, cela fait sept cent soixante-seize. Un quatrième morceau entier ferait mille trente-deux au total et dépasserait le budget choisi.

Ce découpage entier est notre hypothèse pédagogique. Un moteur réel peut ajuster le dernier morceau ou employer d’autres contraintes de batch. Le réglage et son unité doivent donc être lus dans sa version documentée. Nous ne transformons pas notre règle de simulation en commande universelle pour vLLM ou SGLang.

Un token de prefill et un token de decode ne demandent pas forcément le même travail ni les mêmes mouvements. Le budget de tokens aide le scheduler à organiser une étape, mais il n’en donne pas directement la durée. Il faut observer le délai avant le premier token des nouveaux arrivants et les intervalles des demandes déjà actives.

Réduire les morceaux peut favoriser la réactivité d’une partie du trafic tout en prolongeant le prefill d’une longue demande. Les besoins du service décident de l’arbitrage. Et si les arrivées dépassent durablement la capacité, aucun découpage ne suffit : il faut une limite d’admission et une façon explicite de traiter l’attente.

### Sources

- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.

## 07 — Limiter la file plutôt que laisser l’attente grandir sans fin

L’admission vérifie les ressources et les limites. La backpressure rend explicite le fait qu’une capacité est saturée : attendre dans une file bornée, refuser ou proposer une reprise contrôlée.

Timeout, annulation et libération des ressources doivent être vérifiés ensemble. Déconnecter le client ne prouve pas automatiquement que tout calcul s’est arrêté.

### Narration

Le scheduler peut partager la capacité disponible. Il ne peut pas absorber sans limite un trafic durablement supérieur à cette capacité. Si nous acceptons toutes les demandes dans une file sans borne, nous risquons surtout de transformer une saturation en délais imprévisibles et en occupation supplémentaire.

Une politique d’admission définit ce qui peut commencer et ce qui peut attendre. Dans un exemple de service, seize demandes peuvent être actives et quatre en attente. La vingt et unième ne doit pas disparaître dans une file infinie. La passerelle ou le moteur doit répondre selon une règle connue : refus, délai annoncé ou autre mécanisme compatible avec l’application.

La backpressure transmet cette limite aux appelants. Une application peut alors réduire sa cadence ou réessayer selon une politique bornée. Des reprises immédiates et simultanées de tous les clients aggraveraient la pointe. Il faut donc penser le service et ses clients ensemble, pas seulement le nombre de places sur le GPU.

Les délais d’expiration demandent aussi un sens clair. Un timeout côté client peut se produire alors que le serveur travaille encore. Une annulation reçue peut nécessiter un traitement pour retirer la demande et libérer ses états. Le comportement précis dépend du moteur, du transport et de la configuration ; le pilote doit le tester.

Ajoutez un cas où une demande longue est interrompue, puis regardez les compteurs actifs et la mémoire. Vérifiez aussi ce que le client conserve comme état : réponse incomplète, erreur explicite ou possibilité de reprendre. Une sortie partielle ne doit pas être présentée comme une réponse complète simplement parce que la connexion a été fermée.

Ces limites rendent le service plus prévisible. Elles ne remplacent pas les droits et les quotas par utilisateur, qui protègent aussi les usages de l’équipe. Avant de configurer le pilote, nous devons maintenant vérifier une autre compatibilité : le modèle et les fonctions que l’application attend réellement du moteur choisi.

### Sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.

## 08 — Vérifier le modèle, le format et les sorties attendues

Le support porte sur une combinaison : architecture, révision des poids, format, matériel, moteur et fonctions utilisées.

Une API compatible ne garantit ni tous les paramètres ni tous les comportements. Un format de tool calling produit une proposition d’appel ; l’application reste responsable de son exécution.

### Narration

Choisir vLLM ou SGLang ne suffit pas à définir une configuration exploitable. Il faut vérifier que le moteur sait charger la révision du modèle, interpréter sa configuration et exécuter son format sur le matériel disponible. Un modèle récent ou hybride peut demander un backend particulier. Nous devons donc tester la bonne version du moteur sur le matériel prévu.

La fiche de support doit nommer ces éléments. Nous notons le modèle exact, sa révision, le format des poids et du cache, les accélérateurs, les pilotes et la version du moteur. Si une option expérimentale est nécessaire, elle reste identifiée comme telle dans le pilote. Le nom d’une famille de modèles n’est pas toujours assez précis.

Vérifions ensuite les fonctions de l’application. Texte seul, images, embeddings, sorties structurées et appels d’outils ne sollicitent pas les mêmes chemins. Une réponse de chat ordinaire réussie ne valide donc pas toutes ces fonctions. Les cas doivent couvrir celles que notre service utilisera effectivement.

Les interfaces compatibles avec une API répandue facilitent l’intégration. Elles ne promettent pas que tous les paramètres d’un autre service seront acceptés ou auront exactement le même effet. Le serveur local peut aussi exposer sa propre documentation d’API. Il faut la lire et conserver une requête minimale dont on comprend les champs.

Un appel d’outil illustre cette frontière. Le modèle peut produire un nom d’outil et des arguments. Le parser du service les met dans la forme attendue. Cela ne veut pas dire que l’outil a été exécuté, ni que les arguments étaient autorisés. Le harness de l’agent et les contrôles de l’application doivent traiter cette proposition.

Nous pouvons donc tester une interface commune sans nous lier obligatoirement au fournisseur d’un modèle. Mais l’interchangeabilité se démontre fonction par fonction sur les besoins du projet. Les sorties, les erreurs, les annulations et la qualité font partie de ce contrat. Le choix du moteur devient alors un choix vérifié, plutôt qu’une préférence fondée sur son seul nom.

### Sources

- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.

## 09 — Séparer prefill et decode seulement si le trajet complet y gagne

La disaggregation place prefill et decode sur des ressources distinctes. Elle impose routage, capacité adaptée et transfert de l’état requis.

On compare files, calculs et transferts sous un trafic donné. Une phase isolée plus rapide peut laisser la réponse complète inchangée ou plus lente.

### Narration

Nous avons jusqu’ici partagé les étapes sur un même ensemble de ressources. La disaggregation peut placer le prefill et le decode sur des ensembles distincts. Elle permet de dimensionner séparément deux types de travail, à condition de gérer les échanges entre eux.

Le préfixe est traité sur le groupe de prefill. L’état nécessaire au decode doit ensuite être disponible sur le groupe qui poursuivra la génération. Nous retrouvons donc le coût de transfert étudié dans la 202, auquel s’ajoutent le routage et la coordination. Nous ne recalculons pas ici la même borne pour lui donner l’apparence d’un nouveau gain.

Le bénéfice possible se trouve dans l’organisation du trafic. Une longue entrée peut utiliser des ressources de prefill adaptées sans bloquer directement tous les pas de decode. On peut aussi ajuster la capacité relative des groupes. Mais si l’un se remplit plus vite que l’autre ne le sert, une file apparaît à leur frontière.

Il faut mesurer le trajet complet. Le prefill peut devenir plus rapide alors que l’attente du groupe suivant ou le transfert rallonge le premier token. À l’inverse, la séparation peut améliorer la régularité des demandes actives. Le résultat dépend des longueurs, de la simultanéité et du réseau, pas seulement du mécanisme annoncé.

vLLM et SGLang documentent des voies de service désagrégé et leurs dépendances. Les connecteurs, les modèles et les états supportés ne sont pas à supposer identiques. Une configuration d’exemple est un point de départ à relire dans sa version, pas une garantie de fonctionnement sur toutes les installations.

Dans un premier pilote d’entreprise, une configuration plus simple peut être le bon point de comparaison. Nous la conservons pour vérifier si la complexité ajoutée apporte réellement la qualité de service recherchée. Les métriques doivent ensuite montrer où le temps a changé : dans la file, dans le calcul ou dans le chemin entre les deux.

### Sources

- [SGLang — Prefill/decode disaggregation](https://docs.sglang.ai/advanced_features/pd_disaggregation.html) — Documentation consultée le 3 décembre 2026. Séparer les ressources de prefill et decode entraîne un transfert d’état ; dépendances et connecteurs documentés.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.

## 10 — Observer la file, le calcul et la réponse vue du client

Mesures utiles : attente en file, durée du prefill, délai avant premier token, intervalles de sortie, réponse complète et erreurs.

Les métriques du serveur et les horodatages du client n’ont pas forcément le même périmètre. Il faut relier leur définition à la question posée.

### Narration

Un service peut afficher un bon débit total tout en donnant une mauvaise expérience à une partie des utilisateurs. Nous devons observer les étapes que le scheduler organise et le résultat que le client reçoit. Cela permet de comprendre un arbitrage au lieu de suivre un seul compteur.

La durée en file indique ce qui se passe avant le calcul admis. La durée du prefill décrit le travail initial selon le périmètre du moteur. Le délai avant le premier token, les intervalles de sortie et la durée complète décrivent d’autres moments. Ils peuvent se recouvrir ; on ne les additionne pas sans lire leur définition.

vLLM expose notamment des métriques pour la file des requêtes, le prefill, les intervalles entre tokens et la durée de bout en bout. Le nom exact, le type et les bornes d’histogramme doivent être lus dans la version déployée. Un compteur cumulé de tokens n’est pas une durée moyenne de requête.

Ajoutez des horodatages côté client. Le réseau, la passerelle et le regroupement des morceaux de texte peuvent créer un écart avec ce que le moteur voit. Si l’utilisateur attend deux secondes alors que le serveur ne compte qu’une partie de ce délai, les deux observations peuvent être correctes sur des périmètres différents.

Gardez aussi les erreurs, les interruptions et les demandes refusées. Un débit calculé uniquement sur les sorties réussies peut cacher une politique qui écarte les cas difficiles. Pour un pilote, nous devons savoir combien de demandes ont été soumises et combien ont réellement produit un résultat conforme au besoin.

Les chiffres deviennent alors utiles pour choisir une modification. Une file qui grossit pose une autre question qu’un prefill long sans attente ou qu’un decode irrégulier. La 207 construira une évaluation plus complète des résultats. Ici, nous allons préparer une comparaison de moteurs qui garde ces définitions au lieu de rechercher un classement universel.

### Sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.

## 11 — Comparer vLLM et SGLang sur une configuration connue

Un pilote comparable garde le modèle, les données, les critères et les limites explicites. Il relève versions, formats, réglages, état des caches et profils de trafic.

Les deux moteurs évoluent. Un résultat sur une combinaison donnée ne tranche pas tous les modèles, toutes les cartes et tous les usages.

### Narration

Nous pouvons maintenant comparer deux moteurs sur le besoin du projet. La question n’est pas lequel est meilleur dans l’absolu, mais quelle configuration produit nos résultats attendus avec les délais, la capacité et l’exploitation que nous pouvons tenir.

Gardons le modèle et sa révision, le format, le matériel et les critères de résultat. Relevons les versions des moteurs et leurs réglages. Certaines optimisations peuvent ne pas avoir d’équivalent exact ; nous les décrivons alors plutôt que prétendre que deux drapeaux portant des noms différents font nécessairement le même travail.

Préparons plusieurs profils de trafic. Des entrées courtes avec longues sorties, des entrées longues avec sorties courtes et un mélange représentatif permettent de voir des arbitrages différents. Nous n’utilisons pas une seule moyenne de tokens pour représenter toute la journée. Les pointes et les demandes interrompues restent présentes.

Séparons les essais à cache froid et à cache chaud. Une configuration qui réutilise un préfixe connu peut être pertinente pour l’équipe, mais le gain ne doit pas être attribué à toutes les demandes nouvelles. Nous notons aussi si le service était déjà chargé ou s’il a dû démarrer pour l’essai.

La qualité doit rester contrôlée. Un meilleur débit obtenu en raccourcissant les réponses, en changeant le format numérique ou en refusant certains cas n’est pas la même comparaison. Ces changements peuvent être justifiés, à condition de montrer ce qu’ils modifient dans le résultat utile et dans le nombre de demandes acceptées.

Enfin, examinons l’exploitation : diagnostiquer une erreur, mettre à jour le modèle, restaurer le service et observer les ressources. Un moteur rapide mais difficile à maintenir dans votre environnement peut coûter davantage de travail. Cette comparaison limitée mais complète donne une base de choix que l’on peut refaire lorsque les versions ou les usages évoluent.

### Sources

- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 12 — Commencer par un pilote simple et observable

Le pilote choisit un modèle supporté, une limite de trafic, des cas représentatifs et des métriques. Il vérifie d’abord une demande simple, puis la concurrence, les longues entrées et les interruptions.

La 205 reliera les besoins du moteur aux machines et à leurs connexions. Les comparaisons commerciales restent dans le niveau 50x.

### Narration

Le premier pilote n’a pas besoin d’activer toutes les optimisations ensemble. Il doit donner un point de départ compréhensible, avec une combinaison supportée et des limites de ressources connues. Nous pourrons ensuite modifier une variable et vérifier ce qu’elle apporte.

Commencez par une demande simple dont vous comprenez le format et le résultat attendu. Gardez la requête, la réponse et les versions utilisées. Vérifiez que le moteur charge le bon modèle et que l’application interprète bien ses sorties. Cette étape valide le chemin de base. La capacité en charge sera mesurée ensuite.

Ajoutez ensuite plusieurs demandes et les profils longs. Observez la file, les temps de sortie et le cache. Augmentez la charge progressivement, avec une limite de dépenses et un arrêt possible. Les exercices de simulation permettent déjà de comprendre ces décisions sans disposer d’un GPU ; ils ne remplacent pas ces mesures réelles.

Testez une interruption et une saturation. Le client reçoit-il un état compréhensible ? Les demandes arrêtées cessent-elles de retenir les ressources prévues ? Les nouvelles demandes peuvent-elles continuer ? Ces cas comptent pour un service d’équipe, même si une courte démonstration de chat les montre rarement.

Gardez enfin la configuration de référence avant de tester le batching, les caches ou la séparation des phases. Vous aurez ainsi un résultat auquel revenir et une trace expliquant pourquoi une option a été retenue. Un tableau de chiffres sans les conditions du test serait difficile à réutiliser après une mise à jour.

Nous avons relié les opérations d’une requête au fonctionnement d’un moteur partagé. La 205 ouvrira la répartition sur plusieurs accélérateurs et leur topologie : quelle mémoire reste locale, quelles données traversent une liaison et pourquoi la forme du réseau compte. Nous resterons dans la technique ; l’état des offres et leurs stratégies appartiennent aux analyses de marché prévues dans le parcours.

### Sources

- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.

## Exercices facultatifs

### Deux places, quatre étapes égales. A finit en 1 étape, B en 4. Sans nouveau prefill à faire, C peut utiliser les 3 dernières étapes après A. Combien de sorties utiles avec ce remplacement ?

8

A : 1, B : 4, C : 3 ; huit places-étapes sont utilisées.

### Blocs de 8 positions ; deux requêtes conservent 9 et 15 positions. Combien de places allouées pour les deux ?

32

Deux blocs de huit pour chacune : quatre blocs, soit trente-deux places.

### Budget 600, decode 20 positions, chunks entiers de 200. Combien de chunks entiers peut-on ajouter ?

2

20 + 2×200 = 420 ; un troisième ferait 620 et dépasserait 600.

### Une réponse de chat fonctionne via une API compatible. Qu’a-t-on déjà vérifié ?

Ce cas de chat sur cette configuration ; les autres fonctions restent à tester.

La conclusion garde le périmètre réellement exercé.

## Glossaire

- **Scheduler** : Partie du moteur qui choisit et regroupe le travail à exécuter.
- **Continuous batching** : Admission de nouvelles demandes au fil des étapes quand des places ou ressources se libèrent.
- **Paged attention** : Organisation qui permet à l’attention d’utiliser un cache réparti en blocs physiques.
- **Chunked prefill** : Découpage du prefill en morceaux répartis entre des itérations de service.
- **Backpressure** : Mécanisme qui rend une limite de capacité explicite pour les appelants.
- **Disaggregation** : Séparation de phases ou fonctions sur des ressources distinctes, avec les échanges nécessaires.
- **API** : Application Programming Interface : contrat d’échange entre programmes ; compatibilité à vérifier fonction par fonction.

## Registre des sources

- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [vLLM — Paged attention](https://docs.vllm.ai/en/latest/design/paged_attention/) — Documentation consultée le 3 décembre 2026. Organisation des blocs logiques et physiques de KV cache ; ne confond pas avec une réduction de la quantité utile de données.
- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.
- [SGLang — RadixAttention](https://docs.sglang.ai/advanced_features/hicache_design.html) — Documentation consultée le 3 décembre 2026. Hiérarchie de cache et réutilisation de préfixes ; distinction cache, stockage et calcul.
- [SGLang — Prefill/decode disaggregation](https://docs.sglang.ai/advanced_features/pd_disaggregation.html) — Documentation consultée le 3 décembre 2026. Séparer les ressources de prefill et decode entraîne un transfert d’état ; dépendances et connecteurs documentés.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
