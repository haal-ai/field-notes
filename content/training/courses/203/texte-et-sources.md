# 203 — Faire tenir le modèle et alimenter le calcul

La mémoire doit accueillir les poids, les états des requêtes et le travail temporaire. Nous construisons un budget, puis regardons si les données arrivent assez vite au calcul.

## Objectif

Calculer un budget mémoire sous hypothèses, distinguer capacité et débit, puis diagnostiquer une limite de calcul ou de transfert.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Le modèle chargé n’est qu’une partie du service

Notre exemple fictif dispose d’un budget de 48 GiB. Il doit accueillir les poids, le KV cache, les activations, les espaces de travail et les autres allocations.

Ce budget utilisable est une hypothèse pédagogique, pas la fiche d’une carte commerciale. Nous séparons ensuite les volumes stockés du trafic nécessaire pour les utiliser.

### Narration

Le modèle se charge dans la mémoire, puis le service refuse une nouvelle demande. Autre essai : tout tient, mais la réponse avance lentement. Ces deux symptômes nous obligent à séparer la place disponible de la vitesse à laquelle les données arrivent au calcul.

Nous savons calculer une partie du cache d’une requête. Pour construire un service, il faut maintenant le faire cohabiter avec le modèle et son travail temporaire. Une machine peut réussir à charger les poids puis manquer de mémoire dès que les demandes arrivent. C’est cette différence que nous allons rendre visible.

Prenons un budget utilisable de quarante-huit gibioctets. Il s’agit d’une hypothèse de cours, pas d’une carte commerciale dont nous aurions arrondi la capacité. Nous allons placer plusieurs catégories dans cet espace et garder les mêmes unités pour les additionner. Un gibioctet représente mille vingt-quatre au cube octets.

Les poids constituent une première catégorie. Ils dépendent du modèle stocké et de son format. Le cache des requêtes constitue une deuxième catégorie, qui évolue avec les états conservés. Les activations et les espaces de travail dépendent du calcul en cours et de la manière dont le moteur l’exécute.

Il existe aussi d’autres allocations. Le runtime, les bibliothèques et certains modes d’exécution peuvent garder des buffers. Le chiffre affiché par un outil système ne nous explique pas toujours directement la part de chaque catégorie. Nous devons donc rapprocher les mesures du moteur et celles du matériel au lieu de supposer que tout est du cache.

Une fois la capacité vérifiée, une autre question apparaît : combien de données faut-il lire ou déplacer à chaque étape ? Un espace assez grand peut être trop lent à alimenter le calcul. Inversement, une mémoire très rapide mais trop petite peut imposer des transferts qui annulent une partie de son avantage.

Nous traiterons ces deux questions dans l’ordre. D’abord les octets nécessaires pour conserver le travail. Ensuite les octets à fournir par seconde et les opérations à exécuter. Cette séparation nous permettra de comprendre les gains possibles de la quantification, du regroupement de requêtes et de la réutilisation, sans en faire des promesses automatiques de débit.

### Sources

- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.

## 02 — Passer des paramètres aux octets de poids

32 milliards de paramètres à 2 octets donnent 64 Go décimaux, soit environ 59,6 GiB. À 4 bits, le volume brut devient 16 Go, soit environ 14,9 GiB.

Ce calcul suppose le même format pour tous les paramètres comptés. Il exclut les métadonnées et n’identifie pas la mémoire complète d’exécution.

### Narration

Commençons par une règle de stockage explicite. Nous choisissons un modèle fictif de trente-deux milliards de paramètres. Si chacun occupe deux octets, nous multiplions trente-deux milliards par deux. Le volume brut des poids vaut soixante-quatre milliards d’octets, soit soixante-quatre gigaoctets décimaux.

Pour comparer au budget de quarante-huit gibioctets, nous convertissons. Soixante-quatre milliards divisés par mille vingt-quatre au cube donnent environ cinquante-neuf virgule six gibioctets. Les seuls poids dépassent donc déjà notre budget. Avoir peu de requêtes ne résoudrait pas ce manque dans cette configuration de stockage.

Passons à quatre bits par paramètre, toujours dans un calcul brut. Huit bits forment un octet, donc chaque paramètre occupe en moyenne un demi-octet. Trente-deux milliards multipliés par un demi donnent seize milliards d’octets. Cela représente environ quatorze virgule neuf gibioctets, avant les informations nécessaires au format réel.

Nous avons réduit les octets utilisés pour représenter les poids. Nous n’avons pas réduit automatiquement le nombre de paramètres du réseau, ni prouvé que ses sorties restent adaptées au besoin. Certains formats traitent aussi des parties du modèle avec des précisions différentes. Il faut donc inspecter ce qui est réellement stocké plutôt qu’appliquer le format annoncé à toutes les données sans vérifier.

Pour un modèle à experts, le nombre de paramètres actifs pour un token ne donne pas directement le volume de tous les poids à garder disponibles. Une partie peut être sélectionnée pour le calcul, mais les autres poids existent toujours et doivent être rangés quelque part. Les stratégies d’offload changent ensuite les transferts nécessaires.

Gardons donc quatorze virgule neuf gibioctets comme première estimation brute à quatre bits. Nous allons compléter le format un peu plus loin. Pour l’instant, ajoutons les catégories qui manquent encore à un vrai calcul de service : les états de requête et le travail temporaire des opérations.

### Sources

- [Transformers — Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview) — Documentation consultée le 3 décembre 2026. Formats, support matériel et compromis ; un nombre de bits seul ne garantit pas la vitesse ou la qualité.

## 03 — Activations et espaces de travail : ce qui apparaît pendant le calcul

Les activations dépendent des positions traitées, du batch et des formes internes. Les kernels peuvent utiliser des buffers supplémentaires, parfois conservés entre étapes.

FlashAttention illustre une organisation qui évite de matérialiser toute la matrice des scores en mémoire principale du GPU. Cela ne supprime ni les poids ni tous les états des requêtes.

### Narration

Les poids sont présents avant que notre requête ne commence. Les activations apparaissent quand le modèle transforme les vecteurs. Leurs formes dépendent notamment du nombre de positions traitées ensemble et des dimensions des opérations. Le pic peut donc changer entre un petit decode et un long prefill.

Une projection peut produire un tableau de plusieurs positions avec une largeur intermédiaire importante. Plusieurs calculs ont besoin de leurs entrées et de leurs sorties pendant un certain temps. Le moteur peut libérer ou réutiliser certains espaces, mais il doit respecter les dépendances entre opérations. Additionner seulement les poids et le cache ne décrit pas ce travail.

Les kernels peuvent aussi demander des espaces de travail. Les bibliothèques choisissent parfois un algorithme plus rapide qui utilise un buffer supplémentaire. D’autres modes d’exécution réservent des allocations pour rejouer efficacement des calculs. Le total dépend alors du moteur, de sa configuration et des formes de requête effectivement préparées.

L’organisation de l’attention est un bon exemple. La formule peut montrer une grande matrice de scores entre positions. Un algorithme comme FlashAttention organise le travail par morceaux pour éviter de conserver toute cette matrice dans la mémoire principale du GPU. Il réduit des mouvements et des intermédiaires sans transformer l’attention en simple absence de calcul.

Cette optimisation ne fait pas disparaître les paramètres du modèle ou tous les états de requête. Elle agit sur une partie du trajet des données et sur la manière de calculer. Le budget doit donc distinguer un cache durable pendant la génération, une activation temporaire et un espace réservé par le runtime.

Dans notre exemple, nous posons quatre gibioctets pour le travail et deux pour les autres allocations ou la marge. Ce ne sont pas des constantes de vLLM ou de SGLang. Ce sont des hypothèses affichées pour construire le bilan. Une exécution réelle devra mesurer les pics et remplacer ces nombres par les valeurs de sa propre configuration.

### Sources

- [FlashAttention — IO-aware exact attention](https://arxiv.org/abs/2205.14135) — Recherche 2022 ; référence de mécanisme, pas benchmark actuel. Organisation des calculs et réduction des lectures/écritures intermédiaires ; ne supprime pas le besoin d’état du modèle.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.

## 04 — Construire un budget complet, sans appeler le solde une capacité garantie

Budget inventé : 14,9 GiB de poids bruts + 8 GiB de cache + 4 GiB de travail + 2 GiB d’autres allocations = environ 28,9 GiB.

Sur 48 GiB utilisables, le solde est d’environ 19,1 GiB. Il reste à corriger les hypothèses, notamment le format des poids et les pics du moteur.

### Narration

Nous pouvons maintenant additionner des catégories clairement nommées. Les poids bruts à quatre bits occupent environ quatorze virgule neuf gibioctets. Le cache reprend l’exemple de la 202 : seize requêtes de quatre mille quatre-vingt-seize positions conservées, pour huit gibioctets dans notre configuration classique fictive.

Nous ajoutons quatre gibioctets de travail et deux gibioctets pour les autres allocations ou la marge. Le total atteint environ vingt-huit virgule neuf gibioctets. Sur les quarante-huit utilisables du départ, il reste donc environ dix-neuf virgule un gibioctets. L’arrondi est affiché ; le programme de calcul garde les valeurs non arrondies.

Ce solde est une estimation de place, pas un nombre garanti de nouveaux utilisateurs. Les demandes peuvent avoir des longueurs différentes, les buffers peuvent changer et le moteur peut réserver son cache par blocs. Le format réel des poids n’est pas encore entièrement compté. Chacun de ces éléments peut déplacer le total.

Pour ajouter des requêtes dans un pilote, nous relèverions les longueurs et les pics puis nous augmenterions progressivement la charge. Une marge calculée ne remplace pas l’essai sur les cas longs, les générations longues et les arrivées simultanées. Il faut aussi vérifier le comportement lorsque le moteur refuse ou met une demande en attente.

Le bilan aide pourtant à décider où chercher. Si les poids dépassent déjà la capacité, réduire le cache de quelques requêtes ne suffit pas. Si le pic apparaît seulement pendant un long prefill, il faut examiner les activations et le découpage du travail. Si le cache croît avec les requêtes actives, les limites d’admission deviennent un levier.

Avant de poursuivre vers le débit, corrigeons l’approximation la plus visible de notre bilan : quatre bits par poids ne décrivent pas toujours le fichier et les tenseurs réels. Nous allons ouvrir un format de groupe inventé pour voir combien les informations de représentation peuvent ajouter.

### Sources

- [Transformers — Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview) — Documentation consultée le 3 décembre 2026. Formats, support matériel et compromis ; un nombre de bits seul ne garantit pas la vitesse ou la qualité.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.

## 05 — Quatre bits ne veulent pas toujours dire un demi-octet au total

Format de groupe inventé : 128 poids à 4 bits, plus une échelle sur 2 octets et un décalage sur 2 octets. Les 64 octets de valeurs demandent 4 octets de métadonnées, soit 6,25 % en plus.

Pour 32 milliards de poids : 16 Go de valeurs + 1 Go de métadonnées ≈ 15,8 GiB, hors alignement et autres données.

### Narration

Une représentation quantifiée associe souvent des valeurs compactes et des informations pour les interpréter. Le format précis peut varier par tenseur et par groupe. Pour rendre l’effet calculable, nous allons inventer un petit format, sans le présenter comme celui de tous les modèles à quatre bits.

Un groupe contient cent vingt-huit poids. À quatre bits chacun, ses valeurs occupent cinq cent douze bits, soit soixante-quatre octets. Nous ajoutons une échelle sur deux octets et un décalage sur deux octets. Cela fait quatre octets de métadonnées pour ce groupe.

Le groupe complet occupe alors soixante-huit octets. Les quatre octets ajoutés représentent six virgule vingt-cinq pour cent des soixante-quatre octets de valeurs. À l’échelle de notre modèle de trente-deux milliards de poids, les métadonnées de ce format représenteraient un milliard d’octets supplémentaires. Nous aurions dix-sept gigaoctets décimaux au lieu de seize pour les seules valeurs.

Ce total correspond à environ quinze virgule huit gibioctets. D’autres informations et l’alignement peuvent encore s’ajouter. Nous n’avons pas découvert le poids exact d’un fichier commercial ; nous avons montré pourquoi la multiplication paramètres fois bits peut être une première estimation incomplète.

La quantification peut aussi changer légèrement les valeurs représentées. Avec une échelle inventée de zéro virgule cinq, une valeur un virgule neuf peut par exemple être reconstruite comme deux après arrondi au niveau autorisé le plus proche. Cette différence demande des évaluations sur le travail attendu. Une économie de place ne décide pas toute seule si le résultat reste acceptable.

Enfin, décompacter ou convertir les valeurs demande un support efficace. Un format plus petit peut être avantageux pour le trafic mémoire, mais défavorable si les kernels ou le matériel le traitent mal. Nous allons donc regarder ce que les octets conservés deviennent lorsqu’il faut les lire pour chaque étape de génération.

### Sources

- [Transformers — Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview) — Documentation consultée le 3 décembre 2026. Formats, support matériel et compromis ; un nombre de bits seul ne garantit pas la vitesse ou la qualité.

## 06 — La bande passante fixe une première borne de lecture

Hypothèse inventée : une étape doit lire 16 Go de poids depuis une mémoire offrant 1 To/s dans le sens utile. La lecture seule demande au moins 16 ms.

Cette borne ignore calcul, cache, écritures et autres coûts. Elle ne constitue pas un débit mesuré de modèle. La quantité réellement relue dépend de l’architecture et de la réutilisation.

### Narration

Notre modèle tient désormais dans le budget estimé. Il reste à alimenter les unités de calcul. La bande passante décrit la quantité de données transférable par unité de temps. Pour raisonner correctement, il faut annoncer le volume qui traverse une interface et le débit retenu pour cette même interface.

Imaginons une étape qui doit lire seize gigaoctets décimaux de poids depuis la mémoire rapide du GPU. Le débit utile idéal retenu vaut un téraoctet par seconde, soit mille gigaoctets par seconde. Seize divisés par mille donnent zéro virgule zéro seize seconde. La lecture seule demande donc au moins seize millisecondes sous ces hypothèses.

Nous avons posé que tout ce volume est relu à chaque étape. Ce n’est pas une loi pour tous les modèles et tous les batches. Des données peuvent être réutilisées dans une mémoire plus proche du calcul, certaines architectures ne sélectionnent qu’une partie des experts et le moteur peut regrouper plusieurs requêtes. Il faut mesurer le trafic réel pour appliquer la borne à un système.

Même dans notre hypothèse, seize millisecondes ne donnent pas un temps complet garanti. Le calcul, la lecture du cache, les écritures et les autres opérations restent présents. Certains travaux se superposent ; d’autres dépendent les uns des autres. Une borne idéale permet de rejeter une estimation impossible, pas de promettre le résultat correspondant.

La mémoire proche du calcul, notamment les piles HBM, offre un débit élevé grâce à un bus large et des connexions courtes. HBM signifie High Bandwidth Memory. Le principe physique a été posé dans la 101 ; nous utilisons maintenant son débit pour comprendre ce qu’une charge de calcul peut attendre d’elle.

Le premier réflexe n’est donc pas de demander combien de paramètres la carte supporte, puis de s’arrêter là. Il faut aussi demander combien d’octets seront lus pour produire le résultat utile. Regrouper plusieurs demandes peut justement permettre d’amortir une partie de ces lectures sur plusieurs sorties.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [NERSC — Roofline performance model](https://docs.nersc.gov/tools/performance/roofline/) — Documentation consultée le 3 décembre 2026. Relier travail arithmétique, trafic mémoire, bande passante et plafond de calcul ; exemples du cours inventés.

## 07 — Partager une lecture de poids entre plusieurs requêtes

Dans un batch, une même matrice de poids peut servir à plusieurs lignes de requêtes. Sous une hypothèse idéale de 16 Go lus pour 16 sorties, le trafic de poids amorti est de 1 Go par sortie.

Le calcul et les caches des requêtes restent nécessaires. Le débit global et le délai de chaque utilisateur ne progressent pas automatiquement dans la même proportion.

### Narration

Supposons que seize requêtes arrivent au même type d’opération. Leurs vecteurs sont différents, mais elles utilisent la même matrice de paramètres du modèle. En les regroupant dans une opération adaptée, le moteur peut réutiliser une partie des poids chargés pour plusieurs lignes de calcul.

Dans notre cas idéal inventé, seize gigaoctets de poids lus servent à produire une étape pour seize requêtes. Cela fait un gigaoctet de trafic de poids amorti par sortie, au lieu de seize si chaque sortie imposait une lecture indépendante complète. Ce rapport décrit une possibilité de réutilisation de cette catégorie de données.

Les seize requêtes ne deviennent pas une seule requête sans coût supplémentaire. Elles ont chacune leurs vecteurs et leurs états de contexte. Le travail arithmétique augmente avec les lignes traitées et l’attention doit utiliser les données appropriées à chaque demande. Une partie du temps économisé sur les lectures peut donc rencontrer une autre limite.

Le délai individuel et le débit global sont aussi deux mesures distinctes. Produire davantage de tokens pendant une étape peut améliorer le total du service sans accélérer le prochain token de chaque personne. Attendre trop longtemps pour constituer un batch peut même ajouter du délai avant le calcul. La 204 traitera cet arbitrage d’ordonnancement.

La forme des matrices influence le matériel. Un calcul sur davantage de lignes peut mieux utiliser certaines unités parallèles, jusqu’à une limite. Nous ne pouvons pas déduire le point optimal d’un seul facteur de réutilisation. Il faut essayer des tailles et des longueurs représentatives avec le même critère de qualité et de délai.

Nous avons maintenant deux ressources à comparer : la capacité de calcul et la capacité à fournir des données. Une méthode appelée roofline permet de les rapprocher avec une quantité simple : combien d’opérations sont effectuées par octet transféré ? Elle nous donnera une manière de discuter une limite sans nous perdre dans tous les détails d’une puce.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.

## 08 — Comparer plafond de calcul et plafond de données

Exemple inventé : 10¹² opérations flottantes et 100 Go transférés. Intensité = 10 opérations par octet. Avec 100 TFLOP/s de calcul et 1 To/s de mémoire, les bornes sont 10 ms pour le calcul et 100 ms pour les données.

Même avec un chevauchement parfait, la tâche ne peut pas finir avant la plus grande de ces deux bornes. Le temps réel peut être plus long.

### Narration

Le modèle roofline compare le travail arithmétique au trafic mémoire. Son intérêt est de montrer pourquoi un grand nombre d’opérations par seconde annoncé pour une puce ne suffit pas à prévoir le temps d’une tâche. Le calcul doit recevoir ses données assez vite pour approcher ce plafond.

Prenons une tâche fictive d’un millier de milliards d’opérations flottantes, avec cent gigaoctets décimaux transférés sur l’interface étudiée. En divisant le travail par les octets, nous obtenons dix opérations par octet. Ce rapport s’appelle l’intensité arithmétique. Il dépend du calcul et du niveau de mémoire que nous mesurons.

Notre machine fictive offre cent téraopérations flottantes par seconde. Sa mémoire fournit mille gigaoctets de données par seconde. Le travail arithmétique seul demanderait au moins dix millisecondes. Les cent gigaoctets de données demanderaient au moins cent millisecondes. Dans cet exemple, les données imposent donc la borne la plus longue.

Avec un chevauchement parfait du calcul et des transferts, la borne reste un dixième de seconde, soit cent millisecondes. C’est le temps minimal imposé par ces deux ressources dans notre exemple. Sans ce chevauchement, ou avec d’autres coûts, le délai sera plus long. Nous ne devons donc ni additionner systématiquement toutes les bornes comme des étapes successives, ni supposer qu’elles se recouvrent toujours entièrement.

Le même raisonnement peut être représenté en débit. Dix opérations par octet multipliées par un téraoctet par seconde donnent un plafond de dix téraopérations par seconde dû aux données, inférieur aux cent du calcul. Réduire les lectures ou réutiliser davantage les valeurs peut alors être plus utile qu’augmenter seulement la puissance arithmétique annoncée.

Ce modèle reste une simplification. Il faut choisir le bon niveau de mémoire, compter le trafic effectif et vérifier les formats de calcul. Il aide à formuler un diagnostic, puis une mesure confirme où l’exécution attend réellement. La même méthode va maintenant montrer pourquoi déplacer des données hors de la mémoire rapide peut coûter cher.

### Sources

- [NERSC — Roofline performance model](https://docs.nersc.gov/tools/performance/roofline/) — Documentation consultée le 3 décembre 2026. Relier travail arithmétique, trafic mémoire, bande passante et plafond de calcul ; exemples du cours inventés.

## 09 — L’offload échange de la place contre des transferts

Déplacer des poids ou du cache vers la RAM ou le stockage libère de la mémoire GPU, mais ajoute un chemin à parcourir lorsqu’ils sont requis.

Hypothèse inventée : relire 5 Go à 25 Go/s demande 200 ms, contre 5 ms à 1 To/s. C’est un rapport de 40 sur ces seules bornes de transfert, pas sur l’application entière.

### Narration

Quand la mémoire rapide manque, une partie des données peut rester en mémoire du processeur ou sur un stockage. On parle souvent d’offload. Le mot ne désigne pas un seul mécanisme : déplacer des poids, du KV cache ou des résultats intermédiaires ne produit pas les mêmes accès pendant l’inférence.

Supposons que notre étape ait besoin de cinq gigaoctets qui ne sont pas dans la mémoire du GPU. Le chemin de retour utile offre vingt-cinq gigaoctets par seconde dans cet exemple. Cinq divisés par vingt-cinq donnent zéro virgule deux seconde, soit deux cents millisecondes de transfert idéal.

Pour le même volume lu à un téraoctet par seconde, la borne serait de cinq millisecondes. Les deux cents millisecondes sont quarante fois plus grandes. Nous comparons les mêmes cinq gigaoctets et des débits dans le même sens. Ce facteur ne décrit que ces lectures idéales, pas le ralentissement exact d’un modèle ou d’une machine réelle.

Si ces cinq gigaoctets doivent revenir à chaque token, le coût se répète. S’ils sont chargés une fois puis réutilisés longtemps, l’impact par résultat peut être beaucoup plus faible. Le placement, la prédiction du prochain besoin et le chevauchement avec du calcul deviennent donc essentiels pour juger la stratégie.

Les architectures à experts ajoutent un cas intéressant : toutes les parties du modèle ne participent pas forcément à chaque token. Un système peut essayer de faire venir les experts requis. Il faut cependant que leur sélection, le trafic et les délais soient compatibles avec l’usage. Pouvoir charger les données ne suffit pas à garantir une réponse quotidienne agréable.

L’offload permet donc d’explorer des modèles ou des contextes qui ne tiendraient pas autrement. Pour décider s’il convient à un service, nous mesurons les données réellement transférées, leur fréquence et le temps jusqu’au résultat utile. Ce raisonnement vaut aussi au démarrage, lorsque le modèle doit parcourir le trajet du stockage vers la mémoire d’exécution.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.

## 10 — Le démarrage est un autre trajet de données

Charger 50 Go à 5 Go/s demande au moins 10 s de données seules. À 1 Gbit/s, le débit brut est 0,125 Go/s et la borne devient 400 s, soit 6 min 40 s.

Allocation, conversion de format, préparation des kernels et contrôles s’ajoutent. Ce démarrage ne doit pas être confondu avec le temps de chaque requête servie à chaud.

### Narration

Un service déjà chargé et un service qui démarre ne présentent pas la même attente. Avant de traiter la première demande, il peut falloir lire les poids, les transférer, préparer leur représentation et initialiser l’exécution. Nous isolons cette étape pour ne pas l’attribuer au decode.

Prenons un ensemble fictif de cinquante gigaoctets à charger. Sur un chemin de stockage utile à cinq gigaoctets par seconde, la lecture seule demande au moins dix secondes. Cette borne suppose un débit constant sur tout le volume. Elle n’inclut pas encore les opérations qui organisent ces données pour le calcul.

Si le même ensemble traverse un réseau à un gigabit par seconde, il faut convertir les bits en octets. Un gigabit par seconde représente un huitième de gigaoctet par seconde, soit zéro virgule cent vingt-cinq. Cinquante divisés par cette valeur donnent quatre cents secondes, c’est-à-dire six minutes quarante secondes de données seules.

Les débits effectifs peuvent être inférieurs au brut annoncé. Les fichiers peuvent aussi être parallélisés, déjà disponibles sur un disque local ou relus depuis un cache. Le trajet réel et son état chaud ou froid doivent donc accompagner la mesure. Nous ne déduisons pas un temps garanti de démarrage d’un simple logo de stockage.

Le moteur peut ensuite allouer la mémoire, convertir certains formats, préparer les kernels et créer des espaces de travail. Une première requête peut encore déclencher une préparation particulière. Il faut relever ce coût séparément si le service doit démarrer rapidement après une interruption ou augmenter sa capacité à la demande.

Cette distinction change le test opérationnel. Nous mesurons un démarrage complet, une première requête, puis le service chaud sous charge. Une configuration peut être excellente une fois prête et trop lente à rétablir pour notre besoin. Pour terminer, regardons comment les symptômes de manque de mémoire ou de débit orientent les mesures à prendre.

### Sources

- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.

## 11 — Associer le symptôme à la bonne mesure

Échec au chargement : examiner poids et allocations initiales. Échec sur de longues entrées : examiner cache, prefill et pics temporaires. Débit faible avec place disponible : examiner calcul, trafic et ordonnancement.

Les mesures du moteur et du matériel se complètent. Un seul pourcentage d’utilisation ne désigne pas la cause.

### Narration

Les catégories que nous avons construites doivent maintenant servir à diagnostiquer. Dire la carte est trop petite ou le modèle est trop lent ne suffit pas. Le moment où le problème apparaît permet de choisir une mesure plus précise avant de changer la configuration.

Si le chargement échoue avant toute requête, regardez le format des poids et les allocations initiales. Vérifiez aussi l’unité de capacité et les autres processus présents. Réduire une limite de génération qui n’a pas encore été utilisée ne corrige pas forcément cette première occupation.

Si l’échec apparaît sur un long prefill ou avec plusieurs demandes actives, examinez les longueurs, le cache et le pic de travail. Les logs du moteur peuvent montrer les allocations ou les demandes en attente. Un petit essai réussi ne couvre pas automatiquement les formes plus longues qui produisent un autre pic.

Si la mémoire a encore de la place mais que le service répond lentement, mesurez les étapes de la requête. Le calcul peut attendre des données, un transfert peut dominer, ou le scheduler peut laisser les demandes en file. Un pourcentage élevé d’activité GPU indique une occupation. Pour connaître le temps réellement utile aux opérations que nous voulons accélérer, il faut une mesure plus précise.

Les outils matériels décrivent un périmètre. Une occupation de mémoire de processus ne sépare pas toujours les poids, le cache et les buffers. Une puissance électrique n’est pas un nombre de tokens réussis. Nous rapprochons ces observations du trafic et des résultats du moteur pour éviter de donner à un chiffre une signification qu’il n’a pas.

Le pilote peut rester simple : conserver les versions, changer une variable, refaire les mêmes cas et examiner les pics comme les échecs. Cette méthode nous permettra de régler le service de la 204 sur un besoin plutôt que d’activer des options parce qu’elles semblent modernes. Préparons enfin la liste des éléments à transmettre au dimensionnement suivant.

### Sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.

## 12 — Préparer les données pour le moteur de service

La fiche de dimensionnement garde : modèle et formats, capacité utilisable, catégories mémoire, longueurs, concurrence et chemins de transfert.

La 204 ajoutera l’admission, le batching et les files. La 205 reliera les besoins à une topologie de machines, sans transformer ces principes en classement commercial.

### Narration

Nous pouvons maintenant préparer une fiche utile pour le service d’inférence. Elle commence par le modèle, ses formats et la version du moteur. Elle ne se limite pas à un nombre de paramètres, car nous avons vu que ce nombre ne décrit ni le cache ni le travail temporaire.

Ajoutez la capacité utilisable dans une unité explicite. Distinguez l’estimation des poids, les métadonnées connues, le cache sous les longueurs retenues et les pics de travail observés. Quand une catégorie n’est pas mesurée, notez l’hypothèse et le test qui permettra de la remplacer. Un solde précis en apparence ne doit pas masquer une grande part inconnue.

Ajoutez ensuite le trajet des données. Où sont les poids au démarrage ? Quelles données restent dans la mémoire rapide ? Quelles données reviennent de la mémoire du processeur ou du stockage pendant les requêtes ? Le volume, la fréquence et le débit du chemin donnent une première borne à confronter à la mesure.

Pour le trafic, gardez les longueurs d’entrée, les longueurs de sortie et les arrivées simultanées. Un service de courts messages et un service d’analyse de gros dépôts ne chargent pas le même état au même moment. La capacité ne peut donc pas être décrite par un nombre d’utilisateurs sans préciser ce qu’ils demandent.

Nous avons aussi appris à distinguer un calcul de stockage, une borne idéale de transfert et un résultat mesuré. Les trois sont utiles, mais ils ne portent pas les mêmes conclusions. Les exercices vous donnent des valeurs différentes pour refaire ces distinctions et choisir la mesure manquante.

La 204 prend ces données pour organiser les demandes : lesquelles admettre, lesquelles faire attendre et comment les regrouper sans rendre le service pénible. Nous passerons donc du budget d’une machine au fonctionnement d’un moteur partagé. Puis la 205 montrera comment plusieurs accélérateurs et leur réseau se répartissent le travail quand une seule machine ne suffit plus.

### Sources

- [Transformers — Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview) — Documentation consultée le 3 décembre 2026. Formats, support matériel et compromis ; un nombre de bits seul ne garantit pas la vitesse ou la qualité.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.

## Exercices facultatifs

### Un modèle fictif a 10 milliards de poids tous à 8 bits, sans métadonnées. Quel volume brut ?

10 Go.

10 milliards × 1 octet = 10 Go décimaux, hors autres données.

### Un transfert de 12 Go utilise au mieux 24 Go/s. Quelle borne idéale des données seules ?

0,5 seconde.

12 ÷ 24 = 0,5 seconde ; les autres coûts peuvent rallonger le délai.

### Sur un budget utilisable de 40 GiB : poids 18, cache 10, travail 6, autres 2. Quel solde estimé ?

4 GiB, sans garantie de trafic supplémentaire.

40 − 18 − 10 − 6 − 2 = 4 GiB ; il faut encore vérifier les pics et le trafic.

### Une tâche demande au moins 8 ms de calcul et 30 ms de données. Même avec recouvrement parfait, peut-elle finir en 8 ms ?

Non ; la borne de données reste de 30 ms.

Le meilleur recouvrement ne fait pas disparaître la plus longue des deux bornes.

## Glossaire

- **Activation** : Valeur intermédiaire produite pendant le calcul sur les données de la requête.
- **Espace de travail** : Buffer supplémentaire utilisé par une implémentation ou une bibliothèque pendant les opérations.
- **Bande passante** : Volume transféré par unité de temps sur une interface définie.
- **Intensité arithmétique** : Nombre d’opérations effectuées par octet transféré sur le niveau de mémoire étudié.
- **Roofline** : Modèle de performance qui rapproche le plafond de calcul du plafond dû au débit des données.
- **Offload** : Placement d’une partie des données hors de la mémoire de calcul la plus proche, avec un coût pour les ramener.
- **HBM** : High Bandwidth Memory : mémoire à haut débit placée près de l’accélérateur.
- **TFLOP/s** : Tera floating point operations per second : mille milliards d’opérations flottantes par seconde ; format et conditions à préciser.

## Registre des sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Documentation consultée le 3 décembre 2026. Caches dynamiques, statiques, offload et quantification selon leur support effectif.
- [vLLM — Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/) — Documentation consultée le 3 décembre 2026. Chunked prefill et arbitrages du scheduler ; réglages liés à la version et au modèle.
- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [Transformers — Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview) — Documentation consultée le 3 décembre 2026. Formats, support matériel et compromis ; un nombre de bits seul ne garantit pas la vitesse ou la qualité.
- [NERSC — Roofline performance model](https://docs.nersc.gov/tools/performance/roofline/) — Documentation consultée le 3 décembre 2026. Relier travail arithmétique, trafic mémoire, bande passante et plafond de calcul ; exemples du cours inventés.
- [NVIDIA — CUDA Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) — Documentation consultée le 3 décembre 2026. Coûts de transferts, réutilisation et localité ; distinguer bande passante théorique et débit effectif.
- [FlashAttention — IO-aware exact attention](https://arxiv.org/abs/2205.14135) — Recherche 2022 ; référence de mécanisme, pas benchmark actuel. Organisation des calculs et réduction des lectures/écritures intermédiaires ; ne supprime pas le besoin d’état du modèle.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
