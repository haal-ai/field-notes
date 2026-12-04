# 401 — Veille : accélérateurs, mémoire, interconnexions et data centers

Une nouvelle architecture est proposée à votre équipe. Suivons le budget mémoire, les transferts, la compatibilité et le déploiement pour préparer un essai qui départage les options.

## Objectif

Comprendre ce qu’une nouvelle technologie change dans une architecture, au-delà d’un nom de produit.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Une proposition arrive sur le bureau

Une proposition devient comparable quand le besoin, la configuration et le protocole d’essai sont explicites. Notre service fictif utilise **160 Go de poids + 48 Go de KV cache + 32 Go de travail**. Ces valeurs d’exercice ne décrivent pas un modèle commercial.

### Narration

Votre équipe a un service qui fonctionne. Elle reçoit maintenant une proposition de nouvelle infrastructure, accompagnée de beaux graphiques : davantage de calcul, davantage de mémoire et une nouvelle génération de réseau. Faut-il considérer cette proposition ? Nous allons préparer une réponse technique, sans choisir le matériel sur le seul nom de sa génération.

Dans la formation sur les machines, nous avons suivi les données du calcul jusqu’au data center. Cette fois, nous partons d’une décision réelle d’ingénierie : vérifier qu’un nouveau système améliore le service dont nous avons besoin. Nous gardons une équipe fictive et des chiffres d’exercice, puis nous les rapprochons de références publiques datées.

Le service de l’équipe utilise un modèle dont les poids occupent cent soixante gigaoctets. Pour son trafic cible, nous réservons quarante-huit gigaoctets au KV cache et trente-deux gigaoctets aux espaces de travail du moteur. Ces nombres sont choisis pour le cours.

Ils ne décrivent ni un modèle commercial particulier ni une mesure faite chez un fournisseur.

Notre dossier commence par trois besoins. Le premier est de faire tenir le travail avec une marge de mémoire. Le deuxième est de répondre dans un délai acceptable lorsque plusieurs personnes arrivent ensemble. Le troisième est de garder le service exploitable : installer une mise à jour, diagnostiquer une erreur et remplacer un équipement. Une machine rapide sur un exemple isolé peut échouer sur le deuxième ou le troisième besoin.

Nous séparons donc trois pièces. La fiche du composant décrit ce que le fabricant annonce. La configuration décrit ce qui est réellement assemblé et livré. Le test de service décrit le résultat obtenu avec notre modèle et notre trafic. Ces trois pièces se complètent ; aucune ne remplace les deux autres.

À la fin de la leçon, nous aurons une fiche de comparaison courte et un plan de test. Chaque information retenue devra changer quelque chose dans cette fiche : le budget mémoire, un transfert de données, la forme du déploiement ou une opération à vérifier. Cela nous permettra aussi de mettre de côté une annonce intéressante qui ne résout pas notre problème actuel.

### Sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.

## 02 — Comparer la bonne référence

Vera désigne le CPU et Rubin les GPU. La référence NVL72 décrit un système de **72 GPU et 36 CPU**. Vérifier le niveau du nombre, la variante et la date. Conserver les valeurs de la fiche consultée ; ne pas combiner des spécifications de dates ou de variantes différentes.

### Narration

Ouvrons la fiche du produit. Chez NVIDIA, Vera nomme le processeur généraliste et Rubin la génération d’accélérateurs. Un système Vera Rubin NVL72 associe plusieurs composants : le nom n’est pas celui d’une seule puce. La documentation actuelle décrit un ensemble de soixante-douze GPU et trente-six CPU. Les lettres GPU et CPU gardent ici le sens donné dans les fondations.

La première vérification porte sur le niveau du nombre. Une capacité peut désigner un accélérateur, un tiroir ou toute une armoire. Additionner les capacités d’une armoire est utile pour décrire son équipement. Cela ne transforme pas automatiquement toutes ces mémoires locales en un espace que n’importe quel programme utiliserait sans échanges.

La deuxième vérification porte sur la variante. Une famille peut contenir plusieurs configurations, avec des quantités de mémoire ou des connexions différentes. Le devis doit donc nommer la référence exacte, le nombre de composants et la version du logiciel. Une photo du système ou le titre de la famille ne permet pas de retrouver ces détails.

La troisième vérification porte sur la date. Une fiche produit vivante peut évoluer entre une annonce et une livraison. Nous conservons le lien, la date de consultation et les valeurs utilisées. Si deux documents donnent des nombres différents, nous ne fabriquons pas une machine imaginaire en prenant la meilleure valeur de chacun. Nous demandons quelle configuration sera effectivement fournie.

Regardez notre fiche de travail. Elle distingue une caractéristique publiée, une option du devis et une mesure à réaliser. Le nombre de GPU est une caractéristique de configuration. Le débit réellement atteint avec notre moteur appartient aux mesures. Le support d’une précision donnée peut dépendre à la fois du matériel et de l’implémentation du modèle.

Cette séparation évite une erreur fréquente : transformer une promesse de performance en résultat disponible pour l’équipe. Nous pouvons utiliser une annonce pour décider de tester. Pour dimensionner un service, il faut connaître la configuration et observer son fonctionnement. Nous avons maintenant une référence assez précise pour ouvrir le premier budget : celui de la mémoire.

### Sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.
- [NVIDIA — DGX Vera Rubin NVL72](https://www.nvidia.com/en-us/data-center/dgx-vera-rubin-nvl72/) — Documentation primaire consultée le 4 décembre 2026. Spécifications de la configuration publiée. Les agrégats ne sont pas une mesure applicative.

## 03 — Faire tenir notre service

Budget inventé : **160 + 48 + 32 = 240 Go**. Sur 288 Go annoncés : **48 Go** avant les autres réservations. Si le KV cache atteint 96 Go : **160 + 96 + 32 = 288 Go**, sans marge. Mesurer la mémoire utile après initialisation.

### Narration

Reprenons les trois postes de l’exercice. Cent soixante gigaoctets pour les poids, quarante-huit pour le KV cache et trente-deux pour les espaces de travail donnent deux cent quarante gigaoctets. Sur un accélérateur disposant de deux cent quatre-vingt-huit gigaoctets, il reste quarante-huit gigaoctets avant d’autres réservations éventuelles. Le dessin garde ces postes séparés pour que l’addition soit vérifiable.

Cette différence est une marge de départ, pas une promesse de capacité utile. Le runtime peut réserver de la mémoire. Des buffers de communication, des graphes d’exécution ou une autre configuration du moteur peuvent modifier le budget. Nous relevons donc la mémoire réellement disponible après initialisation, puis la mémoire maximale observée pendant le test.

Maintenant, allongeons le contexte ou augmentons le nombre de demandes simultanées. Les poids ne changent pas nécessairement, mais le KV cache peut grandir. Si son budget passe de quarante-huit à quatre-vingt-seize gigaoctets, notre total atteint deux cent quatre-vingt-huit gigaoctets avant les réservations supplémentaires. Une configuration qui semblait confortable est devenue trop juste.

Nous avons plusieurs actions possibles : limiter le contexte accepté, réduire la concurrence, utiliser un format de cache pris en charge ou répartir le travail sur davantage de matériel. Chacune a une conséquence. Limiter le contexte change le service proposé. Réduire la concurrence augmente potentiellement l’attente. Répartir le modèle ajoute des échanges. Nous garderons ces conséquences visibles au lieu de parler simplement d’une capacité suffisante.

Attention aussi aux unités. Un gigaoctet décimal contient un milliard d’octets. Un gibioctet en contient un peu plus, puisque sa définition repose sur une puissance de deux. Une fiche donnant des gibioctets ne se compare pas directement à une autre donnant des gigaoctets. Notre calcul d’exercice utilise les unités décimales de bout en bout.

La conclusion de cette étape tient en une question : quel trafic entre encore dans la mémoire, avec les marges nécessaires à l’exécution ? Nous savons maintenant pourquoi davantage de mémoire peut être plus utile qu’un meilleur pic de calcul. Mais une donnée qui tient en mémoire doit encore être fournie assez vite au calcul.

### Sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.

## 04 — Séparer les chemins de données

Ne pas confondre HBM, interconnexion entre accélérateurs et réseau entre systèmes. **800 Gb/s ÷ 8 = 100 Go/s** ; deux interfaces identiques donnent au plus 200 Go/s dans un sens. Un transfert de 200 Go exige au moins **1 s à 200 Go/s**, ou **2 s à 100 Go/s**. Ces bornes n’incluent ni calcul ni attente.

### Narration

Traçons trois chemins différents. Le premier va de la HBM vers les unités de calcul. Le deuxième relie des accélérateurs qui coopèrent étroitement. Le troisième traverse le réseau de calcul entre des serveurs ou des armoires. Une valeur de bande passante n’a de sens que si nous savons à quel chemin elle appartient.

La documentation de l’architecture Rubin décrit notamment des interfaces réseau à huit cents milliards de bits par seconde. La fiche emploie le mot gigabits. Après conversion en octets, une interface représente cent milliards d’octets par seconde, avant les surcoûts du protocole.

Deux interfaces de cette capacité donnent, en addition théorique, deux cents milliards d’octets par seconde dans un sens. C’est une capacité de liaison ; le débit utile du programme reste à mesurer.

Prenons un transfert fictif de deux cents gigaoctets. Sur un chemin capable de fournir effectivement deux cents gigaoctets par seconde, le seul transport demande au moins une seconde. Si le débit utile est de cent gigaoctets par seconde, cette borne devient deux secondes. Nous n’avons ajouté ni le temps de préparation, ni le calcul, ni l’attente du destinataire.

Ce calcul n’est pas une prévision de temps de réponse. Il sert à détecter une proposition impossible : si une étape exige réellement le transfert de ce volume sur ce chemin, elle ne peut pas finir en quelques millisecondes. Nous demandons alors si les données peuvent rester près du calcul ou si le programme peut en échanger moins.

Vérifions également le sens annoncé. Une bande passante bidirectionnelle peut additionner émission et réception. Nous ne la comparons pas directement à un débit donné pour un seul sens. De même, un total d’armoire peut additionner de nombreux liens utilisés en parallèle. Il ne décrit pas le débit disponible pour un transfert unique.

Nous inscrivons donc sur chaque flèche le volume, le sens et l’unité. Cette discipline rend les dessins plus utiles que trois grands nombres placés côte à côte. Elle prépare la question suivante : le programme peut-il garder son travail à l’intérieur d’un groupe rapide, ou doit-il franchir souvent un chemin plus lent ?

### Sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.

## 05 — Choisir la taille du groupe de calcul

Un grand domaine de communication permet certaines répartitions ; il n’impose pas de répartir chaque modèle sur tous les accélérateurs. Comparer **répartition d’une copie** et **copies indépendantes** après avoir fixé le même modèle, la précision et la qualité attendue.

### Narration

Dans la formation précédente, plusieurs accélérateurs coopéraient pour un même modèle. Ici, nous examinons les conséquences d’un groupe plus intégré. La documentation NVIDIA distingue le réseau rapide à l’intérieur du domaine NVLink et le réseau qui relie les systèmes. Agrandir le premier domaine peut aider certaines répartitions du travail, à condition que le moteur sache les utiliser.

Notre modèle fictif tient sur un accélérateur dans une première configuration. Nous n’avons donc aucune obligation technique de le répartir sur toute une armoire. Plusieurs copies indépendantes peuvent parfois mieux répondre à une demande de débit. À l’inverse, un contexte plus long ou un modèle plus grand peut imposer une répartition. Le choix dépend du service ; le nombre de composants disponibles ne décide pas à sa place.

Comparons deux organisations inventées. Dans la première, quatre accélérateurs portent ensemble une copie du modèle. Dans la seconde, chaque accélérateur porte sa propre copie plus petite ou quantifiée, si sa qualité a été validée. La première organisation peut résoudre un problème de capacité. La seconde peut traiter des demandes indépendantes. Les deux ne proposent pas nécessairement le même modèle ni le même niveau de résultat.

Pour comparer correctement, nous fixons donc le modèle, la précision et la qualité attendue avant de comparer les organisations. Nous relevons le temps avant le premier token, le rythme de sortie, le débit total et le nombre de demandes qui dépassent leur délai. Un gain de débit obtenu en laissant certaines personnes attendre beaucoup plus longtemps doit rester visible.

Nous observons ensuite les échanges. Un accélérateur très occupé peut attendre des résultats d’un autre. Un réseau peu chargé en moyenne peut connaître des pointes au moment des opérations collectives. Une moyenne sur plusieurs minutes peut cacher ces attentes. Nous rapprochons les traces du moteur, les compteurs réseau et les moments où les demandes ralentissent.

La taille du groupe devient ainsi un choix d’organisation du calcul, avec un domaine de communication et des limites d’exploitation. Elle ne se réduit pas à une addition de mémoire. Notre fiche peut maintenant comparer d’autres familles de matériel sans supposer qu’elles doivent reproduire exactement la même forme d’armoire.

### Sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.
- [vLLM — Benchmarking](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Documentation primaire consultée le 4 décembre 2026. Point d’entrée reproductible pour le test de service ; les résultats du cours sont des calculs inventés, pas des sorties de ce benchmark.

## 06 — Regarder les autres familles

Capacités publiées : **AMD MI455X : 432 Go de HBM4** ; **Trainium3 : 144 Go de HBM3e** ; **TPU7x : 192 Gio**. Ces valeurs ne classent pas les produits. Vérifier les frameworks, le moteur, le format de poids et le déploiement réellement accessibles.

Pour comparer les unités : **192 Gio = 192 × 2³⁰ octets = 206 158 430 208 octets**, soit environ **206,16 Go décimaux**. La narration arrondit explicitement cette conversion à **206 milliards d’octets**. Les noms complets TPU7x et Ironwood restent dans la fiche et le schéma.

### Narration

Trois exemples publics montrent pourquoi il faut comparer des systèmes complets. Chez AMD, la configuration Instinct présentée sur la figure annonce quatre cent trente-deux milliards d’octets de mémoire HBM de quatrième génération. Chez Amazon, l’accélérateur Trainium de troisième génération annonce cent quarante-quatre milliards d’octets de mémoire HBM, ici dans sa version trois e.

Google documente cette capacité avec une unité binaire. Pour comparer avec AMD et Amazon, nous la convertissons en octets. Nous obtenons environ deux cent six milliards d’octets pour l’accélérateur Ironwood. La valeur exacte en unité binaire reste affichée sur le schéma. Ce sont des capacités publiées par les constructeurs. Nous ne les avons pas mesurées nous-mêmes.

Arrêtons-nous sur ce qu’ils ne disent pas. Une capacité mémoire supérieure ne garantit pas qu’un même moteur soit disponible avec les mêmes optimisations. Un accélérateur accessible dans un cloud n’est pas forcément proposé sous forme de serveur achetable pour votre salle. Une fonction présente dans un framework peut ne pas couvrir le modèle ou le format de quantification retenu.

Nous construisons donc une matrice de compatibilité. Ses lignes sont notre modèle, son format de poids, son cache, le moteur d’inférence et les opérations nécessaires. Ses colonnes sont les environnements candidats. Une case indique une prise en charge documentée, une recette à tester ou un obstacle identifié. Nous demandons une démonstration reproductible lorsqu’une case reste incertaine.

Le cas Google illustre une vérification concrète. La documentation TPU7x cite JAX et PyTorch et indique que TensorFlow n’est pas pris en charge sur cette version. Cela ne condamne pas la plateforme. Cela signifie qu’une équipe dépendante d’un autre chemin logiciel doit vérifier son adaptation avant de conclure à partir de la seule fiche matérielle.

Le cas AWS rappelle une autre limite : il faut identifier la configuration précise du groupe d’accélérateurs, pas seulement le nom Trainium. Le même travail peut rencontrer des organisations de connexion différentes. Le cas AMD demande lui aussi de relier la fiche du composant à la version de ROCm, la pile logicielle d’AMD, et au moteur effectivement installé.

Nous obtenons un premier tri utile. Une proposition qui ne peut pas exécuter notre pile n’entre pas encore dans la comparaison de performance. Une proposition compatible mérite un essai sur les mêmes données et avec les mêmes critères. C’est ainsi que la veille technique devient un choix ouvert et testable, plutôt qu’une préférence de marque.

### Sources

- [AMD — Instinct MI400 Series](https://www.amd.com/en/products/accelerators/instinct/mi400.html) — Documentation primaire consultée le 4 décembre 2026. MI455X : capacité HBM4 publiée. Pas de conclusion générale de performance.
- [AWS — EC2 Trn3 UltraServers](https://aws.amazon.com/ec2/instance-types/trn3/) — Documentation primaire consultée le 4 décembre 2026. Trainium3 : capacité HBM3e et organisation proposée dans AWS.
- [Google Cloud — TPU7x](https://docs.cloud.google.com/tpu/docs/tpu7x) — Documentation primaire consultée le 4 décembre 2026. Unités GiB, frameworks pris en charge et réservations du runtime.

## 07 — Comprendre ce que change la photonique

Le **co-packaged optics** rapproche les fonctions optiques et le switch ASIC. Le bénéfice concerne un périmètre précis du réseau. Calcul inventé : un sous-ensemble passant de 10 à 5 unités sur un total initial de 100 conduit à **95 unités au total**, soit −5 %, même si ce sous-ensemble gagne 50 %.

### Narration

Une nouvelle annonce parle maintenant de silicon photonics et de co-packaged optics. Pour savoir si elle nous concerne, suivons encore le chemin des données. Dans un réseau optique, un signal électrique doit être converti en lumière, puis reconverti à l’autre extrémité. Le placement et l’alimentation de ces composants comptent lorsque les débits et le nombre de ports augmentent.

Le principe du co-packaged optics consiste à rapprocher les fonctions optiques du composant de commutation, dans un assemblage conçu ensemble. Il vise notamment à réduire les trajets électriques difficiles à maintenir à très haut débit. Cela concerne une partie du réseau ; cela ne remplace pas automatiquement la HBM ni toutes les connexions de la machine.

NVIDIA décrit cette direction dans son offre Spectrum-X Ethernet Photonics. Nous retenons ici le mécanisme et le périmètre. Une amélioration annoncée par port ne devient pas la même amélioration pour tout le data center. Le calcul, la mémoire, les autres réseaux et le refroidissement continuent à consommer. Nous devons connaître la part réellement concernée.

Prenons un exemple volontairement simple. Si un sous-ensemble représente dix unités de puissance sur un total de cent, diviser sa puissance par deux fait passer le total de cent à quatre-vingt-quinze. Le sous-ensemble a bien gagné cinquante pour cent. L’installation entière a gagné cinq pour cent dans cet exemple. Ce raisonnement évite de transférer une promesse locale à tout le système.

Nous demandons aussi comment l’équipement se maintient. Quel élément peut être remplacé ? Comment une panne optique est-elle détectée ? Quels câbles et quels connecteurs sont nécessaires ? Une nouvelle intégration peut améliorer certaines caractéristiques tout en changeant les procédures de réparation. Le plan d’exploitation doit suivre ces changements.

La bonne conclusion n’est donc ni d’ignorer cette technologie, ni de la considérer comme une solution universelle. Nous la relions à un chemin précis, à un gain mesuré sur ce chemin et à un mode de maintenance. Nous pouvons maintenant examiner une autre condition de déploiement qui peut arrêter le projet bien avant le premier test de modèle : l’alimentation du site.

### Sources

- [NVIDIA — Spectrum-X Ethernet Photonics](https://developer.nvidia.com/blog/scaling-ai-factories-with-co-packaged-optics-for-better-power-efficiency/) — Documentation primaire consultée le 4 décembre 2026. Principe et périmètre du co-packaged optics. Aucun gain global du site repris comme mesure.

## 08 — Vérifier que le site peut accueillir le système

La référence NVIDIA indique jusqu’à **227 kW de TDP** par armoire. Dimensionnement inventé de 16 armoires : **16 × 227 = 3 632 kW = 3,632 MW** pour ces armoires. C’est une puissance de dimensionnement, ni une énergie, ni une consommation moyenne mesurée. Valider le site et le mode dégradé.

### Narration

La documentation de référence Vera Rubin NVL72 indique une puissance thermique de conception pouvant atteindre deux cent vingt-sept kilowatts pour l’armoire. Ce nombre sert ici à préparer le déploiement. Il ne décrit pas une consommation mesurée en continu pour tous les usages, et il ne doit pas être lu comme une quantité d’énergie.

Si nous retenons seize armoires de cette puissance maximale, l’addition donne trois mille six cent trente-deux kilowatts, soit trois virgule six cent trente-deux mégawatts pour ces armoires. Ce calcul ne comprend pas automatiquement tous les autres équipements du site. Nous avons simplement multiplié une hypothèse de dimensionnement par un nombre d’armoires.

L’équipe qui exploite le bâtiment doit alors confirmer la distribution électrique, la protection des circuits, les possibilités de maintenance et le refroidissement. Disposer d’assez de puissance au niveau du campus ne prouve pas qu’elle arrive au bon endroit, avec les bonnes contraintes de disponibilité. La puissance, la place et les tuyaux doivent correspondre à la configuration livrée.

Pour le refroidissement liquide, nous vérifions les températures et les débits acceptés, la séparation des circuits, la surveillance des fuites et la manière de retirer un tiroir. Nous ne déduisons pas une consommation d’eau du seul mot liquide. Cette leçon s’arrête à la capacité d’accueil technique ; l’analyse des ressources et des impacts dispose de ses propres mesures et de ses propres périmètres.

Un autre point est facile à oublier : le fonctionnement dégradé. Si un circuit de refroidissement ou une alimentation devient indisponible, le système peut-il réduire sa charge, rester partiellement disponible ou doit-il s’arrêter ? Nous demandons le comportement documenté et nous préparons un test adapté. Le chiffre maximal d’une fiche ne répond pas à cette question.

Nous venons de relier la nouvelle génération de matériel au site qui devra l’exploiter. Cette étape peut éliminer une option pourtant excellente sur le papier. Elle peut aussi conduire à commencer par une capacité louée ou une plus petite configuration pour apprendre. Il reste à vérifier que le logiciel et les procédures permettent d’utiliser le matériel après sa livraison.

### Sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.

## 09 — Tester le fonctionnement dégradé

Au débit s’ajoutent le **démarrage à froid**, les relances, les erreurs, les mises à jour et le retour arrière. Enregistrer les versions. Utiliser un environnement d’essai et des données sans enjeu métier ; ne pas provoquer de dommage matériel.

### Narration

Imaginons que le système réussisse notre premier test de débit. Nous n’avons pas encore démontré qu’il constitue un service exploitable. Un accélérateur peut disparaître, un processus peut redémarrer et une mise à jour peut changer le comportement d’un kernel. Notre test suivant porte sur ces transitions, dans un environnement isolé et avec des données d’essai.

Nous commençons par une panne logique limitée : arrêter un processus de service de test, sans endommager le matériel. Nous observons quelles demandes échouent, ce qui est relancé et le temps nécessaire pour retrouver la capacité attendue. Si une requête est répétée automatiquement, nous vérifions aussi qu’elle ne produit pas deux fois une action métier.

Nous passons ensuite au chargement du modèle. Le délai de redémarrage comprend plusieurs étapes : retrouver les fichiers, charger les poids, initialiser les communications et préparer l’exécution. Une mesure prise après tous ces travaux ne décrit pas le démarrage à froid. Nous conservons les deux situations pour ne pas promettre un redémarrage aussi rapide qu’une demande déjà chaude.

La mise à jour est un troisième essai. Nous enregistrons les versions du pilote, du runtime, du moteur et du modèle. Nous exécutons le même jeu de tâches avant et après le changement. Les résultats doivent rester acceptables, et le retour à la configuration précédente doit être possible. Une accélération ne compense pas une régression sur les réponses attendues.

Ces contrôles s’appliquent aux GPU comme aux autres accélérateurs. Un service cloud peut prendre en charge une partie de l’infrastructure, mais l’équipe conserve des responsabilités sur ses modèles, ses versions et ses critères. Nous précisons qui observe, qui corrige et qui peut revenir en arrière. Cela évite de découvrir cette répartition au milieu d’un incident.

Nous avons maintenant couvert la capacité, les transferts, la compatibilité et le fonctionnement dégradé. Aucune de ces étapes ne demande de déclarer une marque meilleure dans tous les cas. Elles rendent une proposition comparable et vérifiable. Réunissons ces résultats dans le protocole qui permettra à l’équipe de décider avec des preuves utiles.

### Sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.
- [vLLM — Benchmarking](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Documentation primaire consultée le 4 décembre 2026. Point d’entrée reproductible pour le test de service ; les résultats du cours sont des calculs inventés, pas des sorties de ce benchmark.

## 10 — Terminer avec un essai qui départage les options

Le protocole fixe d’abord les conditions. Il teste la qualité, les délais sous plusieurs charges, la mémoire et l’exploitation. Une conclusion utile nomme une prochaine action. Cas de transfert : **180 + 64 + 32 = 276 Go** ; sur 288 Go, la marge avant réservations est de **12 Go**.

### Narration

Notre protocole tient sur une page, avec des pièces jointes pour les résultats. En tête figurent la référence exacte du matériel, le modèle, la précision des poids, le format du cache et les versions logicielles. Nous ajoutons les limites du service : taille maximale d’entrée, nombre de demandes simultanées et délai acceptable. Sans ces conditions, deux chiffres de débit ne décrivent pas forcément le même travail.

Le premier passage vérifie la qualité sur les tâches de l’équipe. Le deuxième mesure le service avec peu de demandes. Le troisième augmente progressivement la concurrence. Nous relevons le temps avant le premier token, les temps de réponse complets, les erreurs, les demandes refusées et l’utilisation mémoire. Nous gardons la distribution des délais, pas seulement une moyenne flatteuse.

Un passage supplémentaire varie le contexte. Un autre teste un redémarrage et une mise à jour. Nous conservons les journaux nécessaires à l’explication des écarts. Si un candidat ralentit surtout lorsque les entrées s’allongent, nous pouvons rechercher un effet du cache ou du prefill. S’il ralentit surtout lorsque le modèle est réparti, les échanges deviennent une piste à examiner.

Le verdict peut être simple et nuancé. Une option satisfait le trafic courant. Une autre satisfait un contexte plus grand, mais demande une adaptation du moteur. Une troisième reste incompatible avec la version de modèle dont nous avons besoin. Ces conclusions donnent une prochaine action : retenir un candidat pour un pilote, corriger une configuration ou attendre une prise en charge documentée.

Pour l’exercice facultatif, changez les nombres du budget mémoire : cent quatre-vingts gigaoctets de poids, soixante-quatre pour le cache et trente-deux pour les espaces de travail. Le total est de deux cent soixante-seize gigaoctets. Avec deux cent quatre-vingt-huit gigaoctets annoncés, il ne reste que douze gigaoctets avant les réservations. Expliquez pourquoi ce résultat appelle une mesure et une marge, plutôt qu’une promesse de service.

Nous pouvons maintenant suivre les nouvelles générations sans recommencer toute l’explication des infrastructures. Pour chaque annonce, cherchons ce qu’elle change dans notre problème : faire tenir les données, les déplacer, les calculer et exploiter le service. Les formations de marché reprendront les acteurs et leurs offres. Ici, nous avons construit la façon technique de vérifier ce qu’une nouvelle architecture peut réellement apporter à notre équipe.

### Sources

- [vLLM — Benchmarking](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Documentation primaire consultée le 4 décembre 2026. Point d’entrée reproductible pour le test de service ; les résultats du cours sont des calculs inventés, pas des sorties de ce benchmark.

## Exercices facultatifs

### 288 Go sont annoncés. Le modèle prend 180 Go, le cache 64 Go et le travail 32 Go. Le runtime réserve encore 24 Go. Que conclure ?

Les besoins atteignent 300 Go : cette configuration dépasse la capacité de 12 Go.

180 + 64 + 32 + 24 = 300 Go. Il faut changer le budget ou la configuration, puis vérifier le service.

### Un exemple annonce 800 Gb/s en additionnant émission et réception : 400 Gb/s dans chaque sens. Quelle borne pour recevoir 150 Go ?

Au moins 3 secondes, hors autres coûts.

400 Gb/s ÷ 8 = 50 Go/s en réception ; 150 ÷ 50 = 3 secondes au minimum.

### Une installation consomme 200 unités. Un sous-ensemble en consomme 20 et passe à 10. Quel gain total dans cet exemple ?

5 %.

Le total passe de 200 à 190 : 10 / 200 = 5 %.

### Une annonce et une fiche de livraison donnent deux bandes passantes différentes. Que conserver pour le pilote ?

La référence livrée, sa fiche datée et le débit mesuré, en gardant la différence avec l’annonce.

La configuration et la mesure restent identifiables. L’écart documentaire est conservé plutôt que masqué.

## Glossaire

- **Co-packaged optics** : Intégration des fonctions optiques et du composant de commutation dans un assemblage rapproché.
- **TDP** : Thermal Design Power : valeur de dimensionnement thermique. Ce n’est ni une énergie ni une consommation moyenne mesurée.
- **Référence de configuration** : Variante précise du matériel, quantités et versions auxquelles les caractéristiques s’appliquent.
- **Démarrage à froid** : Démarrage incluant les chargements et préparations absents d’une requête sur un moteur déjà prêt.

## Registre des sources

- [NVIDIA — Vera Rubin NVL72, architecture matérielle](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware) — Documentation primaire consultée le 4 décembre 2026. Configuration, mémoire par GPU, séparation des réseaux et TDP maximal publié ; pas une mesure du service.
- [NVIDIA — DGX Vera Rubin NVL72](https://www.nvidia.com/en-us/data-center/dgx-vera-rubin-nvl72/) — Documentation primaire consultée le 4 décembre 2026. Spécifications de la configuration publiée. Les agrégats ne sont pas une mesure applicative.
- [AMD — Instinct MI400 Series](https://www.amd.com/en/products/accelerators/instinct/mi400.html) — Documentation primaire consultée le 4 décembre 2026. MI455X : capacité HBM4 publiée. Pas de conclusion générale de performance.
- [AWS — EC2 Trn3 UltraServers](https://aws.amazon.com/ec2/instance-types/trn3/) — Documentation primaire consultée le 4 décembre 2026. Trainium3 : capacité HBM3e et organisation proposée dans AWS.
- [Google Cloud — TPU7x](https://docs.cloud.google.com/tpu/docs/tpu7x) — Documentation primaire consultée le 4 décembre 2026. Unités GiB, frameworks pris en charge et réservations du runtime.
- [NVIDIA — Spectrum-X Ethernet Photonics](https://developer.nvidia.com/blog/scaling-ai-factories-with-co-packaged-optics-for-better-power-efficiency/) — Documentation primaire consultée le 4 décembre 2026. Principe et périmètre du co-packaged optics. Aucun gain global du site repris comme mesure.
- [vLLM — Benchmarking](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Documentation primaire consultée le 4 décembre 2026. Point d’entrée reproductible pour le test de service ; les résultats du cours sont des calculs inventés, pas des sorties de ce benchmark.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
