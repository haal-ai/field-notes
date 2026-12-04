# 209 — Réseaux : faire communiquer accélérateurs et serveurs

Nous suivons les volumes et les échanges nécessaires à un modèle réparti. Les bus, les collectives et le réseau sont comparés avec des unités, des sens de transfert et des hypothèses explicites.

## Objectif

Calculer une borne de transfert, distinguer débit et latence, puis relier une opération collective à la topologie qui la transporte.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Une répartition de modèle crée un programme de communications

Le réseau transporte les échanges imposés par la répartition : résultats partiels, représentations, états ou trafic de service. Leur fréquence compte autant que leur volume.

La mémoire locale, une interconnexion entre accélérateurs et le réseau entre serveurs ne sont pas la même interface. Le cours part du trajet réellement utilisé.

### Narration

Deux accélérateurs très rapides attendent le même échange. Le problème se trouve entre les machines. Nous allons suivre les messages, compter les octets et regarder la topologie pour comprendre pourquoi la vitesse annoncée d’un port ne prédit pas la durée d’un calcul distribué.

La 205 a réparti des matrices, des blocs et des experts entre plusieurs appareils. Chaque répartition crée des échanges. Nous allons les ouvrir pour comprendre pourquoi un modèle peut tenir sur plusieurs cartes et pourtant attendre souvent leur communication.

Commençons par le volume et la fréquence. Un transfert unique au démarrage n’a pas le même effet qu’un petit échange répété dans chaque bloc et à chaque token. Un réseau doit donc être décrit par les données qui le traversent, leur rythme et les dépendances qui empêchent le calcul suivant de commencer.

Les interfaces restent distinctes. Lire la mémoire HBM locale, échanger avec un GPU voisin et envoyer des données vers un autre serveur empruntent des chemins différents. Nous ne pouvons pas additionner leurs débits pour obtenir un débit unique disponible pour n’importe quelle opération.

La direction du transfert compte aussi. Une fiche peut annoncer la somme des deux sens, le total de plusieurs ports ou l’agrégat d’un rack. Notre opération peut n’utiliser qu’un sens et une partie des ports. Nous devons ramener le chiffre à la frontière exacte avant de calculer une durée.

Nous suivrons ensuite les collectives. Ce sont des opérations qui font coopérer un groupe de participants, par exemple pour additionner leurs contributions et rendre le résultat à chacun. Elles peuvent imposer plusieurs étapes de communication. Leur coût ne se réduit pas toujours au volume visible d’un seul message final.

Le but n’est pas de choisir une marque de câble à partir d’un tableau général. Il est de lire une architecture et de préparer une mesure qui puisse expliquer l’attente. Nous commencerons par les unités et les sens, puis des spécifications documentées serviront à calculer des bornes idéales. Nous garderons ces bornes distinctes des performances d’application.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.

## 02 — Bits, octets et bidirectionnel : trois vérifications avant de diviser

800 Gbit/s correspondent à 100 Go/s bruts avant les surcoûts, car 8 bits forment un octet. Un débit bidirectionnel additionne deux sens.

Une annonce de 1,8 To/s bidirectionnels correspond à environ 0,9 To/s par sens sous répartition symétrique. Elle ne donne pas 1,8 To/s à un flux unidirectionnel.

### Narration

Un débit peut être donné en bits par seconde ou en octets par seconde. Les deux écritures se ressemblent mais changent le résultat d’un facteur huit. Nous garderons des unités décimales pour les gigaoctets et téraoctets de débit dans nos calculs, sauf mention explicite contraire.

Prenons un port annoncé à huit cents gigabits par seconde. Cela représente huit cents milliards de bits transmis en une seconde. Un octet contient huit bits. En divisant le débit par huit, nous obtenons cent gigaoctets par seconde avant les surcoûts de transmission. Cela ne garantit pas que l’application transférera cent gigaoctets utiles chaque seconde ; les protocoles et l’exécution peuvent réduire ce chiffre.

Le mot bidirectionnel demande une autre conversion. Si une interface annonce un virgule huit téraoctet par seconde en additionnant les deux sens symétriques, chaque sens représente environ zéro virgule neuf téraoctet par seconde. Un flux qui ne va que de A vers B ne peut pas utiliser en plus la capacité de retour pour ses propres octets.

Le total de plusieurs ports demande aussi une lecture du chemin. Deux ports peuvent aider des flux différents ou une opération capable de les utiliser ensemble. Leur somme ne devient pas automatiquement le débit d’une connexion unique. Les interfaces réseau, les bus et les participants doivent tous supporter cette organisation.

Avant de diviser un volume par un débit, écrivons donc ce que chaque nombre représente : unités, sens, nombre de liens et niveau d’agrégation. Si un de ces éléments manque, une durée précise en apparence peut être fausse d’un facteur important.

Nous pouvons maintenant utiliser des spécifications Blackwell Ultra et un port réseau documenté pour comparer des ordres de grandeur. Les données ne traversent pas nécessairement tous ces chemins à la suite. Le tableau sert à lire les interfaces et à calculer ce qu’impliquerait un même volume sur chacune, pas à inventer une route matérielle qui n’existe pas.

### Sources

- [NVIDIA — Inside Blackwell Ultra](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/) — Article technique 2025, spécifications relues le 3 décembre 2026. Spécifications de la famille Blackwell Ultra : HBM 8 To/s, PCIe Gen6 x16 annoncé à 256 Go/s bidirectionnels ; distinguer interfaces et débits utiles.
- [NVIDIA — GB300 NVL72](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) — Documentation consultée le 3 décembre 2026. Spécifications fournisseur : 72 GPU Blackwell Ultra, 36 CPU Grace, mémoire et connexions ; les maxima ne sont pas un benchmark applicatif.

## 03 — Comparer les bornes d’un même volume, sans annoncer un facteur de vitesse du modèle

Exemples documentés : HBM Blackwell Ultra jusqu’à 8 To/s ; NVLink 5 annoncé à 1,8 To/s bidirectionnels ; PCIe Gen6 x16 à 256 Go/s bidirectionnels ; réseau 800 Gbit/s par GPU dans GB300 NVL72.

Pour 1 Go décimal, avec 8000, 900, 128 et 100 Go/s nominaux dans le sens retenu : environ 0,125 ; 1,11 ; 7,81 et 10 ms de données seules. Ce ne sont pas des temps mesurés.

Conversion du port réseau : **800 Gbit/s ÷ 8 bits par octet = 100 Go/s décimaux**, soit **100 milliards d’octets par seconde**, avant protocole. La narration utilise cette même capacité convertie pour éviter de confondre bits et octets.

### Narration

Les spécifications Blackwell Ultra donnent jusqu’à huit téraoctets par seconde entre la mémoire HBM et le calcul.

Pour NVLink de cinquième génération, l’annonce atteint un virgule huit téraoctets par seconde dans les deux sens réunis.

Pour PCIe de sixième génération sur seize lignes, elle atteint deux cent cinquante-six gigaoctets par seconde, toujours dans les deux sens réunis.

La page GB trois cents donne le débit du port réseau en bits. Converti en octets, il correspond à cent milliards d’octets par seconde et par GPU. Le tableau garde aussi la valeur d’origine, dans l’unité utilisée par le fabricant.

Pour le calcul comparatif, nous gardons un seul sens de transfert. La HBM fournit huit mille milliards d’octets par seconde.

Pour NVLink, nous retenons neuf cents milliards d’octets par seconde. Pour PCIe, nous retenons cent vingt-huit milliards d’octets par seconde.

Pour le port réseau, nous retenons cent milliards d’octets par seconde. Ce sont des valeurs nominales, avant les autres coûts. Pour NVLink et PCIe, nous avons réparti à parts égales le débit annoncé dans les deux sens réunis.

Avec un gigaoctet décimal, le chemin HBM est le plus rapide. Sur le dessin, il reste très en dessous d’une milliseconde. NVLink est un peu au-dessus de la milliseconde, PCIe un peu en dessous de huit, et le port réseau atteint dix millisecondes. Nous avons seulement divisé le même volume par les débits retenus. Les valeurs précises figurent sur le dessin. La latence et les autres coûts ne sont pas encore inclus.

Les ordres de grandeur montrent pourquoi la localité compte. Sous ce calcul idéal, le chemin mémoire nominal offre environ neuf fois le débit d’un sens NVLink et quatre-vingts fois celui du port réseau brut. Cela ne signifie pas qu’un modèle serait exactement neuf ou quatre-vingts fois plus lent lorsqu’une partie de son travail change de placement.

Le volume réellement transféré, la réutilisation et le calcul peuvent changer entre ces situations. Les bus ne dessinent pas non plus une seule chaîne obligatoire qui ferait traverser chaque octet par toutes les interfaces du tableau. Nous utilisons les spécifications pour poser des limites, pas pour additionner des débits ou inventer un benchmark.

Pour de petits messages, un autre coût peut dominer même sur un lien très rapide : le temps nécessaire pour lancer et faire arriver l’échange. C’est la latence. Ouvrons ce terme avec un chemin fictif afin de voir quand améliorer le débit aide beaucoup et quand cela ne change presque pas le délai.

### Sources

- [NVIDIA — Inside Blackwell Ultra](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/) — Article technique 2025, spécifications relues le 3 décembre 2026. Spécifications de la famille Blackwell Ultra : HBM 8 To/s, PCIe Gen6 x16 annoncé à 256 Go/s bidirectionnels ; distinguer interfaces et débits utiles.
- [NVIDIA — GB300 NVL72](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) — Documentation consultée le 3 décembre 2026. Spécifications fournisseur : 72 GPU Blackwell Ultra, 36 CPU Grace, mémoire et connexions ; les maxima ne sont pas un benchmark applicatif.

## 04 — Un petit message peut surtout payer la latence

Chemin inventé : 5 µs de latence fixe et 50 Go/s utiles. Avec T≈latence+volume/débit, 1 KiB demande environ 5,02 µs ; 64 MiB environ 1,35 ms.

Ce modèle simplifié montre deux régimes. Il ne décrit pas toutes les files, copies ou étapes d’un réseau réel.

### Narration

La latence décrit ici une partie fixe du délai de notre échange. Nous allons l’ajouter au temps de transmission des données dans un modèle simplifié. Cela permettra de distinguer un petit message et un gros volume sur le même chemin.

Supposons cinq microsecondes de latence, soit cinq millionièmes de seconde, et cinquante gigaoctets utiles par seconde. Pour un kibioctet, soit mille vingt-quatre octets, la transmission seule représente environ zéro virgule zéro deux microseconde. Le total est donc proche de cinq virgule zéro deux microsecondes. La partie fixe domine très largement.

Prenons maintenant soixante-quatre mébioctets sur le même chemin. Ce volume correspond à un peu plus de soixante-sept millions d’octets. La transmission demande environ un virgule trente-quatre milliseconde. Avec nos cinq microsecondes fixes, le total reste proche d’un virgule trente-cinq milliseconde. Les données dominent cette fois le délai.

Doubler le débit aurait donc peu d’effet sur le petit message de cet exemple, et davantage sur le gros volume. Réduire le nombre d’échanges dépendants peut être plus utile pour le premier. Réduire les octets ou augmenter leur débit peut être plus utile pour le second. Le profil de communication donne un sens au choix technique.

Le modèle réel peut ajouter plusieurs lancements, des copies et une file. La latence peut aussi varier avec la concurrence. Nos cinq microsecondes et nos cinquante gigaoctets par seconde sont des valeurs inventées, pas une mesure d’InfiniBand, d’Ethernet ou de NVLink.

Cette distinction devient importante pour les collectives. Plusieurs participants doivent suivre un ordre d’échanges pour combiner leurs données. Même si la sortie finale est un seul tableau, le groupe peut payer plusieurs étapes. Regardons d’abord ce que l’opération doit obtenir, avant de calculer le coût d’un algorithme particulier.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.

## 05 — All-reduce : combiner les contributions et rendre le résultat à chacun

Quatre participants fournissent [1,2,3,4], [10,20,30,40], [100,200,300,400] et [1000,2000,3000,4000]. Une somme all-reduce rend [1111,2222,3333,4444] à chacun.

L’opération définit le résultat, pas un unique algorithme ou un temps universel. Le groupe de participants est souvent appelé ensemble de ranks.

### Narration

Une opération collective implique un groupe de participants. Nous utiliserons le mot rank pour identifier chacun d’eux. L’identifiant indique sa place dans l’opération ; il ne signifie pas nécessairement le numéro physique imprimé sur une carte. Tous les participants doivent suivre le contrat prévu.

Dans notre exemple, quatre ranks apportent chacun quatre valeurs. Le premier apporte un, deux, trois et quatre. Les trois suivants apportent les mêmes positions multipliées respectivement par dix, cent et mille. Les tableaux complets sont affichés, ce qui permet de suivre chaque composante sans deviner une entrée manquante.

Une somme all-reduce additionne les contributions de même rang. La première composante vaut mille cent onze. La deuxième vaut deux mille deux cent vingt-deux. La troisième vaut trois mille trois cent trente-trois. La quatrième vaut quatre mille quatre cent quarante-quatre. Chaque participant reçoit le même tableau réduit.

Ce résultat diffère d’une simple concaténation. Nous n’obtenons pas seize valeurs indépendantes : les quatre contributions ont été combinées par composante. Une autre réduction pourrait utiliser un maximum ou un minimum ; il faut donc donner l’opération en plus du nom de la collective.

La définition ne dit pas comment les octets circulent. Un arbre, un anneau ou une stratégie adaptée au matériel peuvent produire le résultat demandé. Le volume, la latence et la topologie influencent le choix. Nous examinerons un anneau idéal après avoir séparé deux opérations voisines qui composent souvent ce type de communication.

Dans le calcul réparti, un participant manquant ou un appel incohérent peut bloquer le groupe ou produire une erreur. La bibliothèque et le moteur doivent gérer ces conditions. Le réseau ne peut pas corriger le sens d’une addition mal définie ou deviner une contribution absente ; le contrat logiciel reste aussi important que la liaison physique.

### Sources

- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.

## 06 — Reduce-scatter et all-gather : séparer combinaison et distribution

Sur les mêmes tableaux, reduce-scatter somme et distribue une partie : ranks 0–3 reçoivent respectivement 1111, 2222, 3333 et 4444. Un all-gather de ces parties redonne les quatre valeurs à chacun.

All-gather assemble les parties ; il ne les additionne pas. L’ordre des ranks détermine l’ordre des parties dans cet exemple.

### Narration

Gardons les quatre tableaux de l’exemple précédent. Une opération reduce-scatter effectue la réduction, puis répartit le résultat entre les participants. Dans notre petit découpage égal, chacun garde une seule des quatre composantes réduites.

Le rank zéro reçoit mille cent onze, le rank un reçoit deux mille deux cent vingt-deux, le rank deux reçoit trois mille trois cent trente-trois et le rank trois reçoit quatre mille quatre cent quarante-quatre. Le groupe possède ensemble le résultat, mais aucun participant ne possède encore tout le tableau dans cette étape.

Un all-gather rassemble ensuite ces parties et les rend à chaque rank. Chacun obtient les quatre valeurs, dans l’ordre défini par les participants. Cette opération assemble des morceaux ; elle ne refait pas la somme de leurs valeurs. C’est la différence qu’il faut conserver lorsque l’on lit les communications d’un modèle réparti.

Dans ce cas, reduce-scatter suivi d’all-gather produit le même résultat de somme qu’all-reduce. Cela ne signifie pas que toutes les implémentations ont exactement le même trajet, les mêmes buffers ou le même coût. La décomposition permet de comprendre ce que chaque étape possède et ce qu’elle doit encore recevoir.

Le modèle ou la bibliothèque peut garder des données réparties entre certaines opérations pour éviter de les réunir inutilement. Mais l’étape suivante doit accepter cette répartition. Nous ne pouvons pas supprimer un échange simplement parce que le tableau existe quelque part dans le groupe ; il faut qu’il soit disponible là où le calcul en a besoin.

Nous sommes maintenant prêts à compter les étapes d’un anneau idéal à quatre ranks. La formule donnera un coût pour cet algorithme et ses hypothèses, pas une règle universelle de tous les all-reduce. Nous pourrons ainsi voir pourquoi un volume de sortie d’un gigaoctet ne signifie pas toujours seulement un gigaoctet envoyé par participant.

### Sources

- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.

## 07 — Un anneau idéal paie plusieurs étapes de communication

Hypothèse d’anneau : N=4, M=1 Go de tableau par rank. Reduce-scatter puis all-gather prennent 2(N−1)=6 étapes et chaque rank envoie au total 2(N−1)M/N=1,5 Go.

À 50 Go/s utiles et 5 µs par étape, modèle idéal : 30 ms + 30 µs = 30,03 ms. Ce n’est ni une mesure NCCL ni la borne de tous les algorithmes.

### Narration

Un anneau fait passer des morceaux entre voisins. Dans notre modèle idéal, quatre ranks détiennent chacun un tableau d’un gigaoctet. Nous le découpons en quatre parties égales et nous supposons le débit utile identique pour les échanges de l’anneau.

La phase reduce-scatter demande trois étapes. La phase all-gather en demande trois autres. Nous avons donc six étapes de communication. À chaque étape, un rank envoie une partie d’un quart de gigaoctet. Sur les six, il envoie au total un virgule cinq gigaoctet. Ce volume par rank est différent de la taille finale d’un gigaoctet.

Avec cinquante milliards d’octets utiles par seconde, la transmission des données dure trente millisecondes.

À cette durée s’ajoute la petite latence fixe des six étapes. Chaque étape ajoute cinq millionièmes de seconde. Les six ajoutent donc trente millionièmes, soit trente microsecondes. C’est mille fois moins que les trente millisecondes déjà consommées par les transferts. Le total du modèle simplifié vaut trente virgule zéro trois millisecondes.

Nous supposons ici une organisation idéale du pipeline d’échanges, sans autre contention ni coût de réduction significatif ajouté. Une topologie réelle, les kernels et les tailles de messages peuvent donner d’autres résultats. Une bibliothèque peut aussi choisir un autre algorithme plus adapté. Ce calcul explique une structure de coût ; il ne prédit pas la durée universelle d’une collective.

La distinction entre volume final et volume envoyé devient importante quand nous multiplions les collectives dans un modèle. Un petit surcoût répété dans de nombreux blocs peut peser sur le token suivant. Il faut donc conserver leur nombre et leurs dépendances avec le calcul, pas seulement la quantité totale de mémoire du modèle.

Les experts répartis ajoutent un autre type d’échange. Ils ne demandent pas toujours que chacun reçoive le même résultat réduit. Les représentations doivent aller vers des destinations différentes, puis leurs résultats revenir. Regardons cette différence avec all-to-all, sans lui appliquer automatiquement la formule de notre anneau.

### Sources

- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.

## 08 — All-to-all : les destinations ne reçoivent pas toutes la même chose

Chaque rank possède une partie destinée à chacun des ranks. Après l’échange, une destination reçoit les parties que tous les autres lui adressaient.

Ce schéma aide à comprendre le routage d’experts. Il ne remplace ni la sélection du modèle ni la mesure des tailles réellement envoyées.

### Narration

Dans all-to-all, les participants échangent des morceaux adressés à des destinations différentes. Nous ne cherchons plus à additionner les mêmes composantes puis à distribuer un résultat identique. Le contenu à envoyer dépend de la destination.

Prenons quatre ranks, nommés zéro à trois. Chacun possède quatre petits morceaux, un pour chaque destination. Le morceau marqué A vers deux doit arriver au rank deux ; celui marqué B vers deux doit y arriver aussi. Le dessin conserve l’origine et la destination pour que l’on voie ce qui a réellement été déplacé.

Après l’échange, chaque rank reçoit les morceaux qui lui étaient destinés depuis les quatre origines. Il ne reçoit pas nécessairement les mêmes données que son voisin. Une case sur la diagonale peut déjà être locale. Le réseau transporte les autres selon la mise en œuvre et le placement.

Ce schéma permet de comprendre une partie de l’expert parallel. Les représentations doivent rejoindre les experts sélectionnés, puis les résultats doivent revenir à l’étape qui les combine. Les tailles peuvent être déséquilibrées selon les choix du routeur. Un dessin égal par case est une simplification pour expliquer les destinations.

Les mesures doivent donc inclure la distribution des volumes, pas seulement leur somme. Un expert très demandé peut saturer sa destination ou un chemin particulier. Une bonne bande passante totale ne protège pas de tous les points chauds. L’ordonnancement, le placement et les échanges doivent être examinés ensemble.

Nous avons maintenant des opérations de communication définies. Il reste à voir si le réseau qui les transporte possède les chemins nécessaires. Un ensemble peut annoncer beaucoup de ports vers les serveurs et offrir moins de capacité entre deux groupes. Ce rapport de capacités explique une autre forme d’attente : la sursouscription.

### Sources

- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.
- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.

## 09 — La capacité entre groupes peut être plus faible que celle des ports d’entrée

Exemple inventé : quatre ports serveurs à 100 Go/s convergent vers 200 Go/s de sortie. Pour un trafic entièrement sortant et simultané, le rapport est 400/200=2:1.

La demande réelle dépend des destinations et de la concurrence. Les ports locaux ne donnent pas à chaque flux tout le débit agrégé du réseau.

### Narration

Une topologie comporte plusieurs niveaux de connexion. Les ports proches des serveurs peuvent offrir un débit élevé, puis partager une sortie vers d’autres groupes. Il faut suivre le trafic qui traverse cette frontière plutôt que compter seulement le nombre total de ports installés.

Dans notre exemple inventé, quatre serveurs ont chacun un port à cent gigaoctets par seconde dans le sens considéré. Ils peuvent donc proposer ensemble quatre cents gigaoctets par seconde. Leur sortie commune vers l’autre groupe n’offre que deux cents gigaoctets par seconde.

Si tout ce trafic doit sortir simultanément, la capacité demandée est deux fois la sortie disponible. On décrit ici une sursouscription de deux pour un. Sous un partage égal idéal, les quatre flux ne pourraient recevoir chacun que cinquante gigaoctets par seconde sur cette frontière, avant les autres coûts.

Mais le trafic n’utilise pas toujours cette sortie. Des échanges entre appareils du même groupe peuvent rester locaux. Les destinations et le placement du modèle changent donc la pression sur le lien. Nous ne devons ni attribuer le pire rapport à tous les échanges ni ignorer la limite quand le trafic la traverse réellement.

Les chemins multiples peuvent aider à répartir les flux, sans créer une capacité infinie. Une route encombrée ou un petit ensemble de destinations très sollicitées peut encore limiter une collective. Il faut relier les compteurs réseau à l’opération du modèle et à la période observée.

Ce raisonnement explique pourquoi le placement logique et physique doit être préparé ensemble. Le meilleur découpage sur le papier peut être mal servi par une frontière étroite. Nous pouvons maintenant situer les familles de connexions et les mécanismes d’accès à distance sans les confondre avec les protocoles d’agents du cours suivant.

### Sources

- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.

## 10 — Situer NVLink, UALink, Ethernet et RDMA au bon niveau

NVLink et UALink concernent notamment la coopération rapprochée d’accélérateurs. Ethernet et InfiniBand transportent des échanges entre équipements selon leurs architectures.

RDMA signifie Remote Direct Memory Access : accès direct à une mémoire distante selon les mécanismes et droits du système. Ce n’est ni une absence de contrôle ni un transfert sans protocole.

### Narration

Les noms des technologies ne désignent pas tous le même niveau. Une interconnexion proche des accélérateurs, une bibliothèque de collectives et un protocole de service d’agent peuvent apparaître dans le même schéma, mais ils ne sont pas des solutions interchangeables à une même opération.

NVLink organise une coopération rapide entre composants de l’écosystème NVIDIA. UALink signifie Ultra Accelerator Link et vise un standard de connexion scale-up entre accélérateurs et commutateurs. Une spécification ouverte ne prouve pas à elle seule qu’une installation donnée est déjà livrée, compatible et mesurée au niveau annoncé.

Ethernet et InfiniBand servent des architectures réseau entre équipements. Les capacités et le comportement dépendent des cartes, des commutateurs, des câbles et de leur configuration. Le nom de la famille ne suffit donc pas à désigner une latence, une absence de congestion ou une vitesse de modèle.

RDMA signifie Remote Direct Memory Access. Il permet d’organiser des accès à une mémoire distante avec moins de copies ou d’intervention du processeur sur certains chemins. La disponibilité d’un accès direct aux mémoires GPU dépend de la combinaison matérielle et logicielle. Il ne faut pas déduire ce chemin de la seule présence d’un port réseau rapide.

Les autorisations et les protections restent nécessaires. Accès direct ne signifie pas que tout participant peut lire n’importe quelle zone. Le système doit établir les ressources et les droits. Les pertes, la gestion de congestion et les mécanismes du transport influencent aussi le résultat du chemin utilisé.

Le cuivre et l’optique participent enfin à la distance, au débit et à la consommation du réseau. Les nouvelles intégrations optiques seront suivies dans la veille technique, sans supposer qu’elles suppriment la latence ou tous les coûts. Pour le pilote, nous retenons la configuration réellement disponible et nous mesurons ses échanges utiles.

### Sources

- [NVIDIA — NVLink and NVSwitch](https://www.nvidia.com/en-us/data-center/nvlink/) — Documentation consultée le 3 décembre 2026. Débit annoncé de la génération considérée ; pour Blackwell : 1,8 To/s bidirectionnels par GPU, soit environ 0,9 To/s par sens sous répartition symétrique.
- [UALink Consortium — FAQ](https://ualinkconsortium.org/faq/) — Documentation consultée le 3 décembre 2026. Ultra Accelerator Link : interconnexion scale-up ouverte ; la spécification publiée ne prouve pas une disponibilité ou performance de tous les systèmes.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.
- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.

## 11 — Mesurer le chemin et la collective utilisés par le modèle

Le test relève taille des messages, nombre de participants, placement, algorithme, sens et concurrence. Il sépare débit d’un transfert, durée d’une collective et temps de la requête.

Un bon résultat isolé ne garantit pas le même résultat sous le trafic du service. Les versions et les conditions de puissance font partie du relevé.

### Narration

Le premier test doit correspondre au chemin que le modèle utilisera. Mesurer un transfert entre deux cartes voisines ne valide pas automatiquement une collective entre plusieurs serveurs. Le nombre de participants et la topologie doivent être indiqués avec la taille des messages.

Relevons le volume utile, le sens et la durée. Pour une collective, relevons aussi son opération et son algorithme s’il est connu. Une bibliothèque peut annoncer plusieurs types de bande passante selon sa convention de calcul. Il faut lire cette définition avant de comparer deux nombres provenant d’outils différents.

Testons plusieurs tailles. Les petits messages révèlent la part de latence et de lancement ; les gros volumes révèlent davantage les limites de débit et de chemin. Les valeurs utiles au modèle peuvent se trouver entre les deux. Un seul gros transfert ne représente pas toutes ses communications.

Ajoutons la concurrence du service. Des prefills, des décodes et d’autres groupes peuvent partager des interfaces. Le calcul peut aussi se superposer à une partie des échanges. Nous devons savoir si la mesure a été faite seule, avec le trafic attendu ou dans une situation de saturation volontaire.

Gardons les versions, les paramètres de placement et les conditions du matériel. Un profil de puissance ou de température peut changer le débit observé. Les erreurs, reprises et variations de délai restent dans les résultats. Un chiffre maximal isolé ne décrit pas la régularité dont une application interactive a besoin.

Le résultat du test réseau devient alors une explication possible de la mesure de requête. Si une étape attend la fin d’une collective, nous savons quel échange examiner. Si le réseau est disponible mais la file grossit avant le calcul, il faut revenir au moteur. Le diagnostic reste de bout en bout, avec des mesures qui se recoupent.

### Sources

- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.

## 12 — Le réseau matériel et les protocoles d’agents se complètent

Le plan de réseau part des données et des dépendances de l’exécution. Il garde ses bornes calculées et ses performances mesurées séparées.

La 210 ouvre MCP, ACP et A2A au niveau des applications et des agents. Ces protocoles utilisent des systèmes connectés ; ils ne remplacent ni les bus ni les collectives du modèle.

### Narration

Nous pouvons maintenant compléter le plan de la 205. Les groupes d’exécution ont des communications nommées, des volumes et des chemins. Le réseau n’est plus une flèche abstraite dont la seule propriété serait rapide. Nous pouvons expliquer quelle ressource il doit fournir au calcul.

Pour chaque échange important, gardons le volume, la fréquence et la dépendance. Utilisons une borne idéale pour repérer les estimations impossibles, puis une mesure pour observer le chemin réel. La différence entre les deux peut orienter un diagnostic de protocole, de copie, de concurrence ou d’algorithme.

Conservons les niveaux d’agrégation. Un débit de mémoire local, un total bidirectionnel et la somme de ports d’un rack ne deviennent pas une seule capacité disponible à une requête. Nous avons vu comment ces confusions créent des facteurs de vitesse trompeurs même lorsque chaque chiffre de départ vient d’une vraie fiche technique.

Les collectives ajoutent leur propre programme de communication. L’all-reduce, l’all-gather et l’all-to-all ne transportent pas les mêmes choses. Leurs participants, leur ordre et leurs buffers doivent correspondre à ce que le modèle attend. Un meilleur lien ne répare pas une opération mal définie.

La veille du parcours suivra les nouveaux matériels et les intégrations optiques avec leurs sources et leur état de disponibilité. Pour construire un service aujourd’hui, le plan doit rester attaché au matériel accessible, à ses logiciels et à un pilote vérifiable. Les annonces ne remplacent pas cette étape.

La 210 change de niveau : elle relie une surface, des agents et des outils avec MCP, ACP et A2A. Elle part de la 206, pas de l’obligation d’avoir suivi tous les détails réseau. Les deux branches se complètent : les protocoles organisent le travail des applications, tandis que les machines et les échanges étudiés ici réalisent le calcul du modèle.

### Sources

- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.
- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.

## Exercices facultatifs

### Un port nominal de 400 Gbit/s représente combien de Go/s bruts avant les surcoûts ?

50

400/8 = 50 Go/s bruts.

### Un lien annonce 200 Go/s bidirectionnels avec deux sens symétriques. Quelle valeur nominale utiliser pour un seul sens ?

100 Go/s.

La somme des deux sens se partage ici en deux capacités de 100.

### Deux ranks donnent [2,3] et [10,20]. Une somme all-reduce doit rendre quoi à chacun ?

[12,23]

On additionne les composantes correspondantes et chacun reçoit le résultat.

### Trois entrées de 80 Go/s partagent une sortie de 120 Go/s ; tout sort en même temps. Quel rapport de sursouscription ?

2:1

3×80/120 = 2 ; le rapport vaut 2:1 dans ce trafic.

## Glossaire

- **Rank** : Participant identifié dans une opération collective ; pas nécessairement le numéro physique d’un GPU.
- **All-reduce** : Réduction des contributions, avec le résultat distribué à chaque participant.
- **All-gather** : Assemblage des parties de chaque rank, rendu à tous, sans les additionner.
- **Reduce-scatter** : Réduction puis partage du résultat en parties entre participants.
- **All-to-all** : Chaque participant envoie des parties vers les différentes destinations et reçoit celles qui lui sont adressées.
- **Latence** : Dans le modèle du cours : partie fixe du délai d’un échange, distincte du temps volume/débit.
- **Sursouscription** : Rapport entre capacité proposée et capacité d’une frontière partagée, sous un profil de trafic défini.
- **RDMA** : Remote Direct Memory Access : accès direct à une mémoire distante selon le matériel, le transport et les droits.
- **PCIe** : Peripheral Component Interconnect Express : famille de bus d’interconnexion ; génération, lignes et sens à préciser.
- **UALink** : Ultra Accelerator Link : standard d’interconnexion scale-up d’accélérateurs.

## Registre des sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [NVIDIA — GB300 NVL72](https://www.nvidia.com/en-us/data-center/gb300-nvl72/) — Documentation consultée le 3 décembre 2026. Spécifications fournisseur : 72 GPU Blackwell Ultra, 36 CPU Grace, mémoire et connexions ; les maxima ne sont pas un benchmark applicatif.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [NVIDIA — NCCL collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html) — Documentation consultée le 3 décembre 2026. Sens des opérations all-reduce, all-gather, reduce-scatter et all-to-all ; les petits exemples de temps sont inventés.
- [vLLM — Parallelism and scaling](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) — Documentation consultée le 3 décembre 2026. Répartition tensor, pipeline et data parallel ; choix dépendant du modèle et de la topologie.
- [NVIDIA — Inside Blackwell Ultra](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/) — Article technique 2025, spécifications relues le 3 décembre 2026. Spécifications de la famille Blackwell Ultra : HBM 8 To/s, PCIe Gen6 x16 annoncé à 256 Go/s bidirectionnels ; distinguer interfaces et débits utiles.
- [NVIDIA — NVLink and NVSwitch](https://www.nvidia.com/en-us/data-center/nvlink/) — Documentation consultée le 3 décembre 2026. Débit annoncé de la génération considérée ; pour Blackwell : 1,8 To/s bidirectionnels par GPU, soit environ 0,9 To/s par sens sous répartition symétrique.
- [UALink Consortium — FAQ](https://ualinkconsortium.org/faq/) — Documentation consultée le 3 décembre 2026. Ultra Accelerator Link : interconnexion scale-up ouverte ; la spécification publiée ne prouve pas une disponibilité ou performance de tous les systèmes.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
