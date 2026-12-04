# 205 — Du GPU au rack et au data center

Répartir un modèle entre plusieurs accélérateurs ajoute des échanges et des dépendances. Nous suivons les principaux modes de répartition, puis leurs besoins de réseau, d’électricité et de refroidissement.

## Objectif

Relier la répartition du calcul à une topologie de machines et à ses contraintes physiques, sans confondre capacités additionnées et service rendu.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Ajouter des accélérateurs : pour faire tenir ou pour servir davantage ?

On peut répartir une même exécution entre plusieurs accélérateurs ou créer plusieurs répliques du modèle. Ces deux choix ne répondent pas au même besoin.

Le total des mémoires ne constitue pas automatiquement une mémoire locale unique. La répartition définit ce qui reste sur chaque appareil et ce qui doit circuler.

### Narration

Nous savons faire tourner le moteur. Il lui faut maintenant une installation capable de suivre : des accélérateurs, de la mémoire, des connexions, de l’électricité et du refroidissement. Agrandissons le dessin du GPU jusqu’au bâtiment, en regardant ce qui peut limiter l’ensemble.

La 204 a organisé les demandes sur un moteur partagé. Si une seule machine ne suffit pas, nous pouvons ajouter des accélérateurs. Mais ce nombre supplémentaire ne dit pas encore ce qui sera amélioré. Nous devons préciser si nous voulons faire tenir une exécution ou servir davantage d’exécutions indépendantes.

Dans le premier cas, le modèle ou son travail est réparti entre plusieurs appareils. Chaque partie doit arriver au bon endroit, au bon moment. Des échanges relient les étapes. Dans le second cas, nous conservons plusieurs copies et distribuons les demandes entre elles. Une requête peut alors rester dans une seule copie, si elle y tient.

Ces deux choix ont des besoins de mémoire et de réseau différents. Quatre accélérateurs de capacité identique ne forment pas automatiquement une grande carte dont toutes les données seraient aussi proches. Le logiciel peut organiser une vue commune de certains espaces, mais les temps d’accès et les règles de placement restent à comprendre.

Prenons une répartition fictive de quatre appareils. Chacun possède sa mémoire locale et ses unités de calcul. Nous pouvons leur donner des morceaux d’une matrice, des blocs successifs du réseau ou des requêtes indépendantes. Le dessin physique reste semblable ; le chemin des données change fortement selon ce choix.

Nous allons ouvrir ces répartitions avant de regarder le rack. Cela permettra de comprendre pourquoi deux armoires contenant le même nombre de puces peuvent servir différemment un modèle. La topologie ne se limite pas à la quantité de matériel ; elle décrit les connexions et les distances que les données doivent parcourir.

Le cours restera technique. Les coûts d’achat, les positions commerciales et les choix de souveraineté sont traités dans d’autres branches du parcours. Ici, nous voulons pouvoir dessiner où se trouve chaque partie du travail, nommer les échanges et dire quelles ressources physiques doivent les soutenir.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.

## 02 — Tensor parallel : partager une opération

Une matrice peut être découpée entre appareils. Une projection découpée par colonnes produit des morceaux de sortie ; d’autres découpages produisent des contributions à additionner.

Les communications nécessaires dépendent de ce découpage et des opérations suivantes. La capacité mémoire gagnée peut s’accompagner d’échanges fréquents.

### Narration

Le tensor parallel répartit des tenseurs et leurs opérations entre plusieurs appareils. Un tenseur est ici un tableau numérique, avec ses dimensions. Au lieu de garder toute une matrice de poids sur une seule puce, nous pouvons donner des morceaux de cette matrice à plusieurs puces.

Prenons une projection inventée avec quatre composantes d’entrée et quatre de sortie. Nous coupons la matrice en deux groupes de colonnes. Chaque appareil reçoit les quatre composantes d’entrée, mais ne calcule que deux composantes de sortie. En réunissant les deux morceaux, nous retrouvons les quatre composantes attendues.

Ce découpage par colonnes n’est pas le seul. Avec un autre découpage, plusieurs appareils peuvent calculer des contributions à une même sortie. Il faut alors les additionner selon l’opération prévue. Des échanges collectifs assurent ces regroupements ; la 209 ouvrira leurs formes et leur coût réseau.

Une projection ne décrit pas tout le bloc. L’opération suivante peut avoir besoin des morceaux réunis ou d’une autre répartition. Les échanges peuvent donc revenir à plusieurs endroits pendant la traversée du modèle. Il faut regarder le plan complet avant de supposer que le réseau ne sert qu’au début et à la fin de la requête.

Le gain de mémoire dépend aussi de ce qui est réellement partagé. Certains tenseurs ou états peuvent être répliqués. Un modèle à quatre appareils ne divise donc pas toujours toute la mémoire par quatre. Le moteur et la configuration donnent les règles exactes ; un calcul de poids seuls doit rester identifié comme une partie du budget.

Cette stratégie peut aider une grande exécution à tenir et à utiliser davantage de calcul. Elle demande souvent des communications rapides entre les participants. C’est pourquoi le placement dans un groupe bien connecté peut compter davantage que le seul nombre de cartes disponibles. Une autre répartition sépare plutôt les blocs successifs du modèle.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.

## 03 — Pipeline parallel : placer les blocs sur plusieurs étapes

Exemple inventé : trois étapes successives de 5 ms, transferts ignorés. Une requête traverse les trois en 15 ms au minimum.

Trois requêtes indépendantes peuvent remplir le pipeline et terminer aux instants 15, 20 et 25 ms. Cela améliore l’occupation sans réduire leur chaîne de dépendances à une seule étape.

### Narration

Le pipeline parallel sépare des blocs successifs du modèle entre des étapes. Un premier appareil traite sa partie, transmet la représentation suivante, puis un autre appareil continue. Nous répartissons donc la profondeur du réseau plutôt que les colonnes d’une seule projection.

Imaginons trois étapes de cinq millisecondes chacune. Nous ignorons les transferts pour isoler le principe. Une requête doit passer par les trois étapes dans l’ordre. Son premier passage complet demande donc au moins quinze millisecondes. Les trois appareils ne peuvent pas calculer simultanément trois étapes de cette même représentation sans attendre les résultats précédents.

Avec plusieurs requêtes indépendantes, nous pouvons remplir le pipeline. Pendant que la première passe à la deuxième étape, la seconde commence la première. Puis une troisième entre derrière elles. Dans notre exemple idéal, leurs sorties complètes arrivent aux instants quinze, vingt et vingt-cinq millisecondes.

Le remplissage et la fin laissent des moments où certaines étapes ne travaillent pas. On parle souvent de bulles de pipeline. Si une étape prend beaucoup plus de temps que les autres, elle impose aussi un rythme et les autres peuvent attendre. La répartition doit donc tenir compte du coût des blocs, pas seulement de leur nombre.

Pendant une génération autorégressive, le prochain token d’une même requête dépend du choix précédent. Remplir le pipeline avec plusieurs demandes ne signifie pas que tous les tokens futurs de chaque demande sont déjà connus. Pour une même requête, un token dépend toujours du token précédent, même lorsque les calculs de plusieurs demandes se superposent.

La latence d’une requête et le débit global restent donc deux objectifs distincts. Les transferts et les files du vrai système s’ajoutent à notre dessin idéal. Le pipeline peut être utile pour répartir les poids et occuper les appareils, mais son bénéfice doit être mesuré sur le trafic attendu. Regardons maintenant le cas où nous évitons de partager une même exécution en gardant plusieurs copies complètes.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.

## 04 — Data parallel : plusieurs copies, plusieurs demandes

Une réplique de service conserve une copie du modèle ou un groupe qui exécute ce modèle. Le routeur distribue les demandes entre ces répliques.

Ajouter des répliques augmente la capacité potentielle de service. Cela ne permet pas à une copie trop petite de charger un modèle qui ne tient pas dans sa propre répartition.

### Narration

Dans le data parallel appliqué au service, plusieurs répliques exécutent le même modèle pour des demandes différentes. Une réplique peut tenir sur une carte ou utiliser elle-même plusieurs appareils en tensor ou pipeline parallel. Il faut donc distinguer le nombre de répliques et la taille de chaque groupe d’exécution.

Prenons deux répliques, chacune assez grande pour son modèle et ses états. Le routeur peut envoyer une demande à la première et une autre à la seconde. Elles avancent sans devoir additionner leurs sorties à chaque bloc pour une seule requête. Leur réseau sert surtout aux échanges de service et aux mécanismes que leur architecture utilise réellement.

Les poids sont présents dans chaque réplique. Si notre modèle ne tient dans aucune d’elles, ajouter davantage de petites copies ne résout pas ce problème. Il faut modifier la répartition à l’intérieur d’une réplique, le format ou les ressources disponibles. Le total de mémoire du service entier ne suffit pas à rendre chaque copie exploitable.

L’état des demandes compte pour le routage. Une conversation en cours peut avoir un cache chaud sur sa réplique. La déplacer peut demander de transférer ou de recalculer cet état, selon les capacités du système. Nous retrouvons donc le compromis entre localité et équilibre de charge vu dans la 204.

Les répliques peuvent aussi aider à maintenir un service lorsqu’une partie du matériel s’arrête. Mais il faut détecter la panne, disposer de capacité et définir le traitement des demandes en cours. Un client ne doit pas recevoir un succès pour un travail perdu, et les reprises doivent rester maîtrisées au niveau de l’application.

Les modes de parallélisme peuvent ainsi se combiner : plusieurs groupes, chacun composé de plusieurs appareils. La topologie doit être choisie pour les échanges fréquents à l’intérieur du groupe et les échanges entre groupes. Dans les modèles à experts, une autre forme de répartition déplace les représentations vers les parties sélectionnées du réseau.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.

## 05 — Expert parallel : envoyer le travail vers les experts choisis

Un modèle mixture of experts (MoE) utilise un routeur pour sélectionner certains experts. Ceux-ci peuvent être répartis entre appareils.

Le nombre d’experts actifs ne décrit pas tous les poids à stocker. Les échanges, les experts très sollicités et l’équilibre de charge influencent le délai.

### Narration

Un modèle mixture of experts, souvent abrégé MoE, pour mixture of experts, contient plusieurs réseaux experts. Un routeur choisit lesquels participent pour une représentation donnée. Nous ouvrons ici le principe de leur placement, sans détailler toutes les méthodes de sélection apprises.

Imaginons huit experts répartis sur quatre appareils, avec deux experts sélectionnés pour notre token. Les poids des huit experts existent, même si deux seulement sont utilisés à cette étape. Ils doivent être conservés dans les mémoires prévues ou amenés au moment nécessaire. Le nombre actif ne devient donc pas automatiquement le volume total de stockage.

La représentation est envoyée vers les experts choisis. Leurs résultats doivent ensuite revenir et être combinés selon la règle du modèle. Si les experts sont sur d’autres appareils, ces mouvements traversent l’interconnexion. Les échanges de type all-to-all deviennent alors une opération importante à examiner ; la 209 montrera leur organisation.

La charge peut être déséquilibrée. Si beaucoup de tokens choisissent des experts placés sur le même appareil, celui-ci reçoit davantage de travail tandis que d’autres attendent. Ajouter des cartes sans changer le placement ou la distribution ne garantit pas de résoudre cet engorgement.

Les implémentations utilisent différentes stratégies pour limiter l’attente : organisation des lots, placement des experts ou adaptation des échanges. Il faut mesurer le modèle et le trafic réels. Nous ne transformons pas une capacité de routage annoncée par une puce en garantie de débit de tous les modèles à experts.

Nous avons maintenant trois façons de partager le modèle et une façon de multiplier les copies. Elles peuvent coexister dans une installation. Regardons donc où passent les échanges. Certains appareils communiquent directement par une connexion rapide. D’autres échanges traversent le réseau entre serveurs. Ce trajet influence les délais.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.

## 06 — Placer les échanges fréquents sur les chemins adaptés

La topologie décrit les connexions et les chemins entre appareils, mémoire hôte et réseau. Un même volume n’a pas le même coût sur chaque chemin.

On rapproche les communications fréquentes et exigeantes des connexions adaptées, puis on mesure leur coût. Le domaine logique de coopération ne se réduit pas au meuble rack.

### Narration

Le dessin d’une topologie doit montrer davantage que des boîtes identiques. Chaque accélérateur possède sa mémoire locale. Des connexions le relient à un processeur hôte, à d’autres accélérateurs ou à une interface réseau. Ces chemins n’ont pas tous le même débit, la même latence ni la même concurrence.

Les échanges fréquents du tensor parallel peuvent demander une liaison très rapide entre participants. Une répartition pipeline ajoute des transferts entre étapes. Les répliques de service indépendantes peuvent avoir moins de communications de calcul entre elles. Nous choisissons donc le placement en partant du mode de répartition, pas en regroupant seulement les numéros de cartes.

La proximité du processeur et de la mémoire hôte compte aussi. Sur une machine à plusieurs domaines mémoire, un processus peut traverser un chemin supplémentaire pour atteindre certains périphériques. Les mesures doivent tenir compte de ce placement. Le nom d’un serveur ne suffit pas à décrire toutes ses connexions internes.

On distingue souvent scale-up et scale-out. Le scale-up rapproche des accélérateurs dans un domaine fortement connecté. Le scale-out relie des groupes par un réseau plus large. Les frontières et les produits évoluent ; ces mots décrivent une organisation de coopération, pas une promesse que tous les accès deviennent uniformes.

Une armoire peut contenir un groupe complet ou seulement une partie de l’installation. Certains ensembles logiques traversent plusieurs armoires. À l’inverse, plusieurs services distincts peuvent partager le même meuble. Il faut donc donner la taille du domaine et les chemins des données dans le plan technique.

La 209 comparera les bus, les collectives et les réseaux avec des débits correctement définis. Pour l’instant, regardons un ensemble commercial documenté afin de comprendre comment lire ses totaux. Nous allons distinguer sa mémoire GPU, sa mémoire CPU et ses connexions, au lieu de prendre leur somme pour une seule grande mémoire locale.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.

## 07 — Lire GB300 NVL72 sans additionner des débits incompatibles

La page NVIDIA consultée décrit 72 GPU Blackwell Ultra et 36 CPU Grace, avec environ 20 To de mémoire GPU et 17 To de mémoire CPU. Elle annonce jusqu’à 576 To/s de bande passante GPU agrégée.

Ces totaux décrivent des composants et interfaces distincts. Ils ne donnent ni une mémoire locale uniforme ni le débit applicatif d’une seule requête.

### Narration

Prenons l’exemple documenté du GB trois cents NVL soixante-douze. La page NVIDIA décrit soixante-douze GPU Blackwell Ultra et trente-six CPU Grace dans un ensemble refroidi par liquide. Nous lisons ces éléments pour comprendre l’architecture ; nous ne reprenons pas ses comparaisons commerciales comme des mesures de notre service.

La mémoire annoncée distingue les GPU et les CPU. La page donne environ vingt téraoctets côté GPU et dix-sept téraoctets côté CPU. Les réunir dans une ligne appelée mémoire rapide ne supprime pas la différence de chemin pour y accéder. Le logiciel et la répartition doivent savoir où les données sont placées.

Le débit mémoire GPU annoncé est agrégé. Jusqu’à cinq cent soixante-seize téraoctets par seconde additionnent les interfaces concernées de l’ensemble. Une seule requête ne reçoit pas automatiquement ce débit sur un seul accès. Il faut que son travail soit réparti et que les données nécessaires puissent être fournies dans cette organisation.

Le réseau entre les GPU constitue encore une autre interface. Il sert à leur coopération, avec ses propres capacités et ses échanges. Additionner son chiffre à la bande passante mémoire pour annoncer un débit unique de tokens n’aurait pas de sens. Les volumes, les sens et le niveau d’agrégation doivent être conservés.

Cet exemple montre pourquoi le rack est une unité de conception importante : calcul, communications, puissance et refroidissement sont organisés ensemble. Mais il ne garantit pas que tous les modèles utilisent ces ressources de la même façon. Le moteur et la topologie de parallélisme restent indispensables pour transformer cet ensemble en service.

Nous pouvons donc lire une annonce en séparant quatre questions : combien d’appareils, quelle mémoire locale, quels chemins de communication et quelles conditions de fonctionnement ? Cette grille s’applique aussi aux ensembles d’autres vendeurs. Les connexions et les logiciels diffèrent, mais la nécessité de placer le travail et son état reste la même.

### Sources

- [NVIDIA — GB300 NVL72](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) — Documentation consultée le 3 décembre 2026. Spécifications fournisseur : 72 GPU Blackwell Ultra, 36 CPU Grace, mémoire et connexions ; les maxima ne sont pas un benchmark applicatif.

## 08 — Trainium et TPU : d’autres ensembles conçus pour coopérer

AWS documente des UltraServers Trainium3 jusqu’à 144 puces, avec NeuronLink/NeuronSwitch et un réseau scale-out. Google Cloud décrit des ensembles TPU reliés par leur interconnexion.

Ces systèmes combinent eux aussi matériel, réseau et logiciel. Les tailles de domaine ne sont pas des classements de performance entre architectures.

### Narration

NVIDIA n’est pas le seul à concevoir un ensemble qui dépasse la carte isolée. AWS et Google organisent aussi les puces, leur mémoire, leurs connexions et le logiciel pour exécuter des travaux répartis. Nous regardons ici leurs structures, pas leurs prix ni leurs parts de marché.

AWS décrit des UltraServers Trainium trois pouvant aller jusqu’à cent quarante-quatre puces. Les communications proches utilisent notamment NeuronLink et NeuronSwitch, puis le réseau relie des ensembles à plus grande échelle. Le chiffre de puces définit une taille de configuration annoncée ; il ne signifie pas deux fois la performance d’un système à soixante-douze GPU.

Google Cloud décrit des groupes de TPU et leurs connexions, avec des hôtes qui exécutent une autre partie du logiciel. TPU signifie Tensor Processing Unit. La compilation et le runtime doivent placer les opérations sur ces ressources. Le réseau interne et la forme des groupes comptent pour la façon dont les données sont réparties.

Le principe commun est la conception de bout en bout. Le modèle doit être supporté, ses opérations exécutables et ses états placés dans les mémoires adaptées. Un code de haut niveau similaire ne garantit pas la même préparation, les mêmes formats ni la même performance sur toutes les architectures.

Pour une entreprise, le test technique doit donc porter sur la combinaison disponible. Nous vérifions les fonctions du moteur et du modèle, la capacité réellement accessible et les chemins de communication documentés. Les annonces de compatibilité sont un point de départ à exercer sur les usages prévus, pas une raison de sauter le pilote.

Ces familles de systèmes confirment surtout une évolution de l’unité pratique de conception : la puce, la machine et le réseau sont pensés ensemble. Cela nous conduit aux deux contraintes physiques qui accompagnent toute cette capacité. Il faut amener la puissance électrique et évacuer la chaleur de façon compatible avec la densité installée.

### Sources

- [AWS — Trainium](https://aws.amazon.com/ai/machine-learning/trainium/) — Documentation consultée le 3 décembre 2026. Exemple d’accélérateurs et d’UltraServers conçus comme des ensembles connectés ; ne décrit pas une mémoire uniforme universelle.
- [Google Cloud — TPU system architecture](https://cloud.google.com/tpu/docs/intro-to-tpu) — Documentation consultée le 3 décembre 2026. Puces, hôtes et interconnexion dans les ensembles TPU ; exemple d’architecture distincte d’un rack NVIDIA.

## 09 — La puissance électrique devient une contrainte de placement

Exemple inventé : huit accélérateurs à 1 kW plus 2 kW pour le reste du serveur donnent 10 kW. Huit serveurs identiques demandent 80 kW à cet instant.

Ce sont des puissances, pas des énergies. Alimentation, distribution et refroidissement doivent supporter les profils réels et les contraintes de l’installation.

### Narration

Répartir davantage d’accélérateurs dans une armoire augmente la puissance qu’elle peut demander et la chaleur qu’elle doit évacuer. La densité n’est donc pas seulement une question de place disponible dans le meuble. Elle engage l’alimentation et les installations du site.

Prenons un exemple entièrement inventé. Un serveur contient huit accélérateurs consommant chacun un kilowatt à l’instant considéré. Les autres composants demandent deux kilowatts. Le total du serveur vaut donc dix kilowatts. Avec huit serveurs identiques dans notre groupe, nous obtenons quatre-vingts kilowatts de puissance instantanée.

Nous n’avons pas annoncé quatre-vingts kilowattheures. Pour obtenir une énergie, il faudrait suivre la puissance pendant une durée. La 208 fera ces calculs avec leurs périmètres. Ici, le nombre sert à vérifier si les chemins électriques et thermiques peuvent accepter la charge au moment où elle se produit.

La puissance nominale d’une alimentation ne doit pas être additionnée comme si tout était consommé en permanence. Une redondance peut aussi réserver une capacité pour une panne. Le plan électrique doit considérer les limites des équipements, les profils d’usage et les exigences du site. Notre exemple ne prescrit aucune modification de l’installation.

Les variations rapides et les limites configurées peuvent influencer la performance. Un système qui réduit ses fréquences pour rester dans une enveloppe ne se comporte pas comme le maximum de calcul d’une fiche technique. Il faut donc relever les conditions de puissance et de température lorsque l’on mesure le débit.

Presque toute l’électricité utilisée par les équipements finit sous forme de chaleur à évacuer. Cela ne signifie pas qu’un ventilateur ou une pompe consomme la même puissance que le calcul ; ce sont des postes supplémentaires. Ouvrons maintenant le trajet thermique pour distinguer la circulation de liquide et le rejet de cette chaleur à l’extérieur.

### Sources

- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [NVIDIA — GB300 NVL72](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) — Documentation consultée le 3 décembre 2026. Spécifications fournisseur : 72 GPU Blackwell Ultra, 36 CPU Grace, mémoire et connexions ; les maxima ne sont pas un benchmark applicatif.

## 10 — Du composant à l’extérieur : plusieurs étapes de refroidissement

Exemple thermique idéal : évacuer 80 kW avec de l’eau gagnant 10 °C demande environ 1,91 kg/s, soit 115 L/min avec 1 kg/L.

Ce débit est une circulation de boucle, pas une consommation d’eau neuve. La façon de rejeter la chaleur à l’extérieur détermine d’autres besoins.

### Narration

Le refroidissement relie plusieurs interfaces. La chaleur quitte le composant, traverse un matériau et un échangeur, puis rejoint une boucle de bâtiment ou l’air du site. Elle doit enfin être rejetée dehors ou utilisée ailleurs. Dire refroidissement liquide décrit une partie de ce trajet, pas tout le système.

Faisons un calcul thermique idéal avec nos quatre-vingts kilowatts fictifs. L’eau arrive à trente degrés et repart à quarante degrés dans l’exemple. Elle gagne donc dix degrés. Nous utilisons une capacité thermique d’environ quatre mille cent quatre-vingts joules par kilogramme et par degré, avec une masse d’un kilogramme par litre pour simplifier.

Le débit massique nécessaire est la puissance divisée par la capacité thermique et par l’écart de température. La puissance vaut quatre-vingt mille watts. Nous la divisons par la capacité thermique de l’eau, puis par l’écart de dix degrés. Nous obtenons environ un virgule quatre-vingt-onze kilogramme par seconde. Cela fait environ cent quinze litres par minute sous notre hypothèse de densité.

Ce nombre décrit l’eau qui circule dans une boucle pour transporter la chaleur. Il ne signifie pas que le centre prélève ou consomme cent quinze litres d’eau neuve chaque minute. Une boucle fermée peut réutiliser cette eau. Le rejet extérieur peut ensuite utiliser des technologies et des ressources différentes.

Les températures de notre calcul ne constituent pas une recommandation pour un matériel donné. Les limites du fabricant, les matériaux, les échanges et les conditions du site doivent être respectés. Le but du calcul est de voir pourquoi la puissance et l’écart de température dimensionnent un débit de circulation.

Ce trajet thermique doit être intégré au plan de l’installation. Une machine annoncée très dense ne sera utile que si son alimentation et son refroidissement sont disponibles avec les conditions requises. La 208 mesurera les ressources et l’efficacité ; pour terminer notre architecture de service, il reste aussi à prévoir ce qui se passe lorsqu’un composant ou un groupe s’arrête.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.

## 11 — Le groupe d’exécution devient aussi un domaine de panne

Une exécution répartie peut dépendre de tous ses participants. La perte d’un appareil peut arrêter le groupe même si ses voisins fonctionnent.

Des répliques et un routage sain peuvent maintenir une partie du service, à condition de prévoir capacité, état des demandes et reprise. Une redondance dessinée ne prouve pas une continuité testée.

### Narration

Plusieurs appareils coopèrent maintenant pour une exécution. Cette dépendance change la façon de penser les pannes. Une carte disponible n’est pas toujours une capacité utile si le groupe dont elle fait partie attend un participant ou une communication qui ne répond plus.

Dans une répartition tensor parallel, une opération collective peut demander la contribution de tous les membres. Si l’un disparaît, le calcul ne peut pas simplement inventer sa partie et garder le même résultat. Le moteur doit détecter l’échec et appliquer la politique prévue, plutôt que rester indéfiniment bloqué.

Une réplique indépendante peut continuer à servir d’autres demandes. Mais il faut qu’elle ait assez de capacité et que le routeur sache éviter le groupe défaillant. Les vérifications de santé doivent correspondre à un service réellement prêt, pas seulement à un processus encore présent en mémoire.

Les demandes en cours nécessitent une décision explicite. Peut-on les refaire à partir de leur entrée ? Leur état peut-il être transféré ? Le client a-t-il déjà reçu une partie de la réponse ? Ces questions influencent le comportement de reprise. Si une application exécute ensuite des actions, elle doit aussi éviter de les dupliquer aveuglément.

L’électricité, le réseau et le refroidissement peuvent créer des pannes communes à plusieurs répliques. Placer deux copies dans le même domaine physique ne protège pas de toutes les interruptions du site. Le niveau de séparation doit être choisi selon le besoin de continuité, puis testé avec les responsables de l’exploitation.

Nous n’avons donc pas fini une architecture en dessinant plus de boîtes ou une flèche de secours. Il faut des observations, des arrêts possibles et un essai de reprise. La fiche finale reliera ces contraintes à la répartition du modèle et au trafic, pour que le dimensionnement technique reste lisible par l’équipe qui devra exploiter le service.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.

## 12 — Produire un plan technique que l’on peut vérifier

Le plan nomme la répartition du modèle, les mémoires locales, les groupes et chemins de communication. Il ajoute les hypothèses de puissance, de refroidissement et de reprise.

La 209 approfondit les réseaux. La branche agents part de la 104 vers la 206 ; le parcours ne force pas à suivre toutes les spécialisations dans l’ordre numérique.

### Narration

Nous pouvons maintenant dessiner un plan de service technique. Il doit montrer ce qui se trouve sur chaque appareil et ce qui traverse chaque connexion. Ce dessin est plus utile qu’un nombre total de GPU, parce qu’il relie les ressources aux opérations du modèle.

Commencez par la répartition. Une réplique utilise-t-elle une seule carte, plusieurs morceaux de matrices, plusieurs étapes de blocs ou des experts répartis ? Donnez la taille du groupe et le nombre de répliques. Ces deux nombres répondent à des questions différentes et ne doivent pas être fusionnés dans un seul total de capacité.

Ajoutez les mémoires et les chemins de données. Le budget de la 203 doit rester valable par appareil ou par groupe selon le placement. Les échanges fréquents doivent être identifiés. Le modèle peut tenir sur le papier tout en étant ralenti par un chemin externe utilisé à chaque étape.

Ajoutez les contraintes du site. La puissance, les profils de température et le refroidissement doivent être compatibles avec le matériel réellement choisi. Précisez les hypothèses qui viennent d’un calcul de cours, celles du fournisseur et celles mesurées pendant le pilote. Cela évite de transformer un maximum de fiche technique en condition garantie de fonctionnement.

Terminez par l’exploitation et la reprise. Quel groupe est affecté par une panne ? Quelle capacité reste disponible ? Que devient la demande du client ? Ces questions doivent recevoir un test et une observation, pas seulement une intention. Le plan devient alors une base de dialogue avec les équipes réseau, système et bâtiment.

Pour continuer cette branche, la 209 ouvrira les collectives, les bus et les réseaux avec leurs débits et leurs latences. Si votre besoin concerne plutôt les agents, la 206 repart des acquis de la 104. Les cartes conservent ces chemins distincts : chaque cours ajoute ce qui lui sert, sans imposer de refaire les bases déjà comprises ni de suivre toutes les spécialisations.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — GB300 NVL72](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) — Documentation consultée le 3 décembre 2026. Spécifications fournisseur : 72 GPU Blackwell Ultra, 36 CPU Grace, mémoire et connexions ; les maxima ne sont pas un benchmark applicatif.
- [AWS — Trainium](https://aws.amazon.com/ai/machine-learning/trainium/) — Documentation consultée le 3 décembre 2026. Exemple d’accélérateurs et d’UltraServers conçus comme des ensembles connectés ; ne décrit pas une mémoire uniforme universelle.
- [Google Cloud — TPU system architecture](https://cloud.google.com/tpu/docs/intro-to-tpu) — Documentation consultée le 3 décembre 2026. Puces, hôtes et interconnexion dans les ensembles TPU ; exemple d’architecture distincte d’un rack NVIDIA.

## Exercices facultatifs

### Un modèle ne tient pas dans une réplique d’une seule carte. Ajouter quatre copies identiques de cette carte résout-il ce manque sans partager le modèle ?

Non ; chaque copie garde le même problème de capacité.

Il faut modifier la répartition interne, le format ou la ressource de chaque réplique.

### Quatre étapes successives de 3 ms, transferts ignorés. Quelle borne pour le premier passage complet d’une requête ?

12 ms.

La requête doit traverser 4×3 ms dans l’ordre.

### Six serveurs demandent chacun 12 kW à un instant. Quel est le total ?

72 kW.

6×12 = 72 kW instantanés.

### Une boucle fermée fait circuler 60 L/min. Peut-on en déduire qu’elle consomme 60 litres d’eau neuve par minute ?

Non ; il faut connaître les pertes et le rejet de chaleur.

Le débit de circulation ne donne pas les prélèvements ni l’évaporation.

## Glossaire

- **Tensor parallel** : Répartition de tenseurs et de leurs opérations entre plusieurs appareils.
- **Pipeline parallel** : Répartition de blocs successifs entre des étapes qui peuvent traiter différentes requêtes en chevauchement.
- **Data parallel de service** : Plusieurs répliques du modèle ou de son groupe d’exécution pour des demandes différentes.
- **Expert parallel** : Placement des experts sur plusieurs appareils et routage des représentations vers les experts sélectionnés.
- **Scale-up** : Coopération dans un domaine d’accélérateurs fortement connecté ; portée précise selon l’architecture.
- **Scale-out** : Extension entre groupes ou serveurs par un réseau plus large.
- **Domaine de panne** : Ensemble de composants ou services qui peuvent être affectés ensemble par une interruption.
- **TPU** : Tensor Processing Unit : famille d’accélérateurs de Google.

## Registre des sources

- [vLLM — Automatic prefix caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 3 décembre 2026. Réutilisation des blocs d’un préfixe exact ; sécurité et isolation à configurer.
- [NVIDIA — GB300 NVL72](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) — Documentation consultée le 3 décembre 2026. Spécifications fournisseur : 72 GPU Blackwell Ultra, 36 CPU Grace, mémoire et connexions ; les maxima ne sont pas un benchmark applicatif.
- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [AWS — Trainium](https://aws.amazon.com/ai/machine-learning/trainium/) — Documentation consultée le 3 décembre 2026. Exemple d’accélérateurs et d’UltraServers conçus comme des ensembles connectés ; ne décrit pas une mémoire uniforme universelle.
- [Google Cloud — TPU system architecture](https://cloud.google.com/tpu/docs/intro-to-tpu) — Documentation consultée le 3 décembre 2026. Puces, hôtes et interconnexion dans les ensembles TPU ; exemple d’architecture distincte d’un rack NVIDIA.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.
- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
