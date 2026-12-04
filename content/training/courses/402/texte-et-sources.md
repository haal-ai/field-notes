# 402 — Veille : capacité des modèles et calcul récurrent

Un modèle repasse dans les mêmes layers : suivons ce que cela change dans les paramètres, le calcul, le KV cache et le service que votre équipe peut réellement obtenir.

## Objectif

Lire une architecture nouvelle sans confondre paramètres, calcul actif, précision et qualité utile.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Une promesse de modèle plus petit

Une boucle peut changer différemment trois budgets : **paramètres uniques**, **opérations exécutées**, **états conservés**. Le cours examine les conséquences sur le service, sans reprendre les bases de Transformer, prefill et decode.

### Narration

Votre équipe prépare un service interne. Quelqu’un propose un modèle moins volumineux qui repasse plusieurs fois dans les mêmes layers. La promesse attire : moins de poids à stocker, mais davantage de calcul pour traiter une demande difficile. Avant de modifier le pilote, nous voulons comprendre ce qui diminue réellement et ce qui peut au contraire augmenter.

Nous savons déjà suivre un Transformer et distinguer prefill, decode et KV cache. Nous allons nous appuyer sur ces bases, sans recommencer leur description. Notre question est plus ciblée : que se passe-t-il lorsque des étapes successives partagent leurs poids au lieu de disposer chacune de paramètres indépendants ?

Nous utiliserons un modèle de dessin, pas un modèle téléchargé. Il comporte quatre blocs différents que l’on peut parcourir plusieurs fois. Chaque bloc contient cent millions de paramètres dans notre exercice. Nous laisserons de côté les embeddings et la sortie pour comparer seulement cette partie du réseau. Les chiffres du dessin ne décrivent aucune architecture commerciale.

Trois budgets vont nous suivre. Le premier est celui des paramètres uniques, qui participent à la taille des fichiers et à la mémoire des poids. Le deuxième est celui des opérations effectuées pour produire la réponse. Le troisième est celui des états temporaires, notamment ceux que le moteur conserve pendant la génération. Ces budgets peuvent évoluer dans des sens différents.

Le fil de la leçon est simple : nous faisons d’abord circuler un état dans les blocs, puis nous comptons les poids et les passages. Nous regarderons ensuite les résultats de travaux publics comme Ouro. Enfin, nous préparerons l’essai qui permettrait de savoir si cette famille de modèles convient à notre service.

L’objectif n’est pas de promettre qu’un petit modèle remplace n’importe quel grand modèle. Nous voulons reconnaître une possibilité concrète : certaines capacités peuvent être améliorées en réutilisant le calcul et les paramètres autrement. Pour en tirer parti, il faut vérifier ensemble le résultat, la mémoire, le délai et la prise en charge par le moteur.

### Sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.
- [TALA — Breaking the KV Cache Bottleneck in Looped Transformers](https://arxiv.org/abs/2611.39694) — 29 novembre 2026. Représentation partagée des états KV apprise ; distinction entre couches physiques et passages logiques.

## 02 — Les mêmes blocs, un état qui change

Exemple fictif : quatre blocs A–D parcourus trois fois. Les poids sont partagés ; les états changent entre les passages. Cela diffère de douze blocs possédant chacun leurs propres paramètres. La recette exacte dépend de l’architecture.

### Narration

Regardez les quatre blocs du dessin : A, B, C et D. Lors d’un premier passage, l’état de travail traverse A, puis B, puis C et enfin D. Avec une boucle, l’état obtenu revient vers le début du groupe et traverse de nouveau les blocs. Les poids sont partagés, mais l’état traité au deuxième passage n’est pas simplement la copie inchangée de l’état initial.

Prenons une image limitée pour suivre ce mécanisme : une même équipe relit un dossier après avoir fait une première analyse. Les personnes restent les mêmes, mais leurs notes ont évolué. Cette image aide à distinguer la ressource réutilisée et l’information qui circule. Elle ne prouve pas qu’un réseau comprend ou réfléchit comme une équipe humaine.

Le deuxième passage ajoute donc des transformations sans ajouter une nouvelle copie indépendante des quatre ensembles de poids. Un troisième passage peut en ajouter encore. La manière exacte de réintroduire l’état initial, de signaler le numéro de boucle ou de décider d’une sortie dépend de l’architecture. Nous ne transformons pas ce dessin simplifié en description universelle de tous les modèles récurrents.

Comparons avec douze blocs indépendants. Dans ce deuxième dessin, chaque bloc peut apprendre ses propres paramètres. Dans le modèle à quatre blocs parcourus trois fois, certaines transformations réutilisent les mêmes paramètres. Les deux réseaux ont une profondeur de calcul apparente comparable dans cet exercice, mais ils ne possèdent ni les mêmes contraintes d’apprentissage ni la même capacité de stockage des connaissances.

Cette distinction explique pourquoi compter seulement les étapes du dessin ne suffit pas à compter les paramètres. Elle explique aussi pourquoi le partage des poids doit être prévu et appris. Prendre un modèle quelconque, renvoyer sa sortie dans une couche au hasard et recommencer ne garantit pas une amélioration. Le réseau doit avoir appris à utiliser cette organisation.

Nous pouvons maintenant compter deux choses séparément : les paramètres que l’on conserve et les transformations que l’on exécute. Le premier compte va diminuer dans notre comparaison. Le second ne va pas diminuer de la même façon. C’est précisément ce que nous allons calculer avant de discuter d’une éventuelle économie.

### Sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.

## 03 — Compter les poids et le travail

Blocs seuls : **4 × 100 M × 2 octets = 0,8 Go**. Douze blocs indépendants : **2,4 Go**. Avec trois boucles du groupe de quatre blocs : **12 passages**. Moins de poids ne prouve pas moins de temps. La quantification modifie encore un autre axe, le format des valeurs.

### Narration

Dans notre exercice, quatre blocs de cent millions de paramètres représentent quatre cents millions de paramètres uniques. Avec deux octets par paramètre, ces poids occupent huit cents millions d’octets, soit zéro virgule huit gigaoctet décimal. Nous comptons uniquement les blocs dessinés et uniquement les valeurs des poids.

Douze blocs indépendants de même taille représenteraient un milliard deux cents millions de paramètres. Au même format de deux octets, leurs poids occuperaient deux virgule quatre gigaoctets. Le partage a donc divisé par trois cette partie du stockage dans notre exemple. Il n’a pas supprimé les embeddings, les buffers, les états ou les autres composants que nous avons volontairement exclus.

Passons maintenant au travail exécuté. Quatre blocs parcourus trois fois font douze passages de bloc. Douze blocs indépendants parcourus une fois en font aussi douze. Si chaque passage coûtait exactement une milliseconde, les deux chemins demanderaient douze millisecondes pour cette partie du calcul. Cette égalité est une hypothèse d’exercice, pas une mesure de vitesse réelle.

Le modèle partagé peut rencontrer d’autres effets : réutilisation de poids déjà proches du calcul, coûts de lancement, gestion des états et contraintes d’ordonnancement. Ces effets peuvent améliorer ou dégrader un temps observé. Nous ne les déduisons pas du seul nombre de paramètres. Il faut regarder le moteur et mesurer l’exécution.

Ajoutons une deuxième technique : stocker chaque valeur avec moins de bits. Cette fois, c’est le format des poids qui change, pas le nombre de passages dans les blocs. Les gains potentiels du partage et de la quantification peuvent se combiner, mais ils ont des conditions différentes. Le partage modifie l’architecture ; la quantification doit notamment préserver une qualité acceptable au format choisi.

Nous pouvons déjà refuser une conclusion trop rapide : trois fois moins de poids ne signifie pas automatiquement trois fois moins d’énergie, de temps ou de coût complet. Ce que nous avons établi est plus précis et plus utile : dans le périmètre défini, le stockage des poids diminue, tandis que le calcul reste à compter séparément.

### Sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.

## 04 — Ce que les résultats publics montrent

Ouro et Closing the Loop étudient des gains dans leurs protocoles respectifs. Distinguer une capacité à manipuler les informations présentes et une capacité à mémoriser des connaissances. Un score de benchmark ne garantit pas une équivalence générale de modèles.

### Narration

Le projet Ouro fournit un exemple public de cette direction. Son article, révisé en octobre deux mille vingt-six, décrit des modèles à boucles avec des poids accessibles. Les auteurs comparent notamment des variantes d’un virgule quatre et deux virgule six milliards de paramètres à d’autres modèles sur des jeux d’évaluation. Ils rapportent des résultats proches de modèles plus grands sur certains ensembles de tâches.

Le point intéressant ne se limite pas à un classement. Les auteurs cherchent à distinguer le stockage de connaissances et la capacité à manipuler ces connaissances. Réutiliser des transformations peut aider un calcul ou un raisonnement sans donner automatiquement au petit modèle toutes les informations qu’un réseau plus grand a pu mémoriser. Cette différence est centrale pour choisir un usage.

Prenons notre service interne. Une tâche peut surtout demander de combiner quelques faits fournis dans le contexte. Une autre peut exiger une connaissance technique absente de ce contexte. Une architecture plus efficace pour manipuler les informations présentes peut aider la première tâche sans résoudre la seconde. Nous devons donc regarder le contenu des erreurs, pas seulement la proportion de réponses réussies.

Un résultat sur un benchmark ne devient pas non plus une équivalence générale entre tailles de modèles. Le choix du comparateur, des données d’entraînement, du nombre de tokens générés et du budget de calcul influence l’observation. Nous conservons ces conditions avec le score. Elles permettent de savoir quelle question l’expérience pose réellement.

Un autre travail public, Closing the Loop, explore des recettes d’apprentissage plus accessibles et des comparaisons contrôlées. Il rapporte des améliorations d’un modèle récurrent dans des conditions précisées par les auteurs. Cela renforce l’intérêt de la direction de recherche, sans transformer tous les modèles à boucles en produits interchangeables ou en gagnants assurés sur nos tâches.

Pour notre pilote, ces travaux justifient un essai ciblé. Nous choisissons des tâches où l’information utile est fournie, nous préparons des critères vérifiables et nous conservons un modèle de référence. Une fois la qualité examinée, il reste une question pratique : devons-nous exécuter le même nombre de boucles pour toutes les demandes ?

### Sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.
- [Closing the Loop — Practical Training Recipes, v2](https://arxiv.org/abs/2610.00673v2) — 23 novembre 2026. Recettes d’apprentissage, adaptation de modèles et comparaisons contrôlées.

## 05 — Adapter le nombre de boucles

Exercice : 6 tokens × 1 boucle + 3 × 2 + 1 × 4 = **16 boucles**, contre 40 avec quatre boucles systématiques. C’est **60 % de travail en boucles en moins** dans le dessin ; le temps du service dépend aussi de l’ordonnancement et des coûts fixes.

### Narration

Une demande simple et une demande difficile n’ont pas toujours besoin du même effort. Certaines architectures cherchent donc à décider combien de passages exécuter. Cette décision peut être apprise, encadrée par une limite ou réglée par une politique du moteur. Il faut vérifier ce que le modèle choisi permet réellement ; ce n’est pas une option universelle de tous les Transformers.

Suivons dix tokens dans un exercice inventé. Six tokens sortent après une boucle. Trois tokens sortent après deux boucles. Un dernier token utilise quatre boucles. Le total est de seize boucles : six, plus six, plus quatre. La moyenne est donc d’une virgule six boucle par token dans ce petit ensemble.

Si tous les tokens utilisaient systématiquement quatre boucles, nous en compterions quarante. Avec la sortie anticipée, nous en comptons seize. Nous avons supprimé vingt-quatre boucles sur quarante. Le dessin exprime ce rapport en pourcentage : sur cent boucles théoriques, nous supprimerions soixante boucles.

Ce résultat porte sur le nombre de boucles, pas sur la vitesse complète du service. L’attente, les opérations fixes et l’ordonnancement restent présents.

L’ordonnancement peut justement modifier le résultat. Des demandes d’un même batch peuvent ne pas sortir au même moment. Si le moteur doit attendre les plus longues, une partie de la capacité reste moins bien utilisée. Un moteur qui reforme le travail entre les étapes peut traiter autrement cette diversité. Le modèle et le serving doivent donc être examinés ensemble.

La décision de sortie pose aussi une question de qualité. Une sortie rapide peut être correcte, insuffisante ou trop confiante. Nous ne pouvons pas lire le nombre de boucles comme une mesure directe de vérité. Notre test doit vérifier les résultats obtenus pour les demandes simples comme pour celles qui atteignent la limite de calcul.

Nous retenons deux informations dans les journaux : le budget autorisé et le travail effectivement réalisé, lorsque le moteur les expose. Nous rapprochons ensuite ces informations du résultat utile et du délai. Cette observation évite de confondre une économie de calcul moyenne avec une garantie donnée à chaque utilisateur. Elle nous conduit aussi vers un budget moins visible : celui des états conservés pendant les boucles.

### Sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.
- [Closing the Loop — Practical Training Recipes, v2](https://arxiv.org/abs/2610.00673v2) — 23 novembre 2026. Recettes d’apprentissage, adaptation de modèles et comparaisons contrôlées.

## 06 — Le cache peut encore grandir

Exercice KV par position et passage : **2 × 4 têtes × 64 composantes × 2 octets = 1 024 octets**. Pour 1 024 positions : **1 Mio**. Avec 12 passages logiques : **12 Mio par séquence** ; avec 16 séquences : **192 Mio**. Ce budget suppose des états séparés pour les passages ; il ne décrit pas toutes les architectures.

### Narration

Les mêmes poids peuvent servir plusieurs fois, mais cela ne signifie pas que tous les états sont identiques. Dans une organisation avec une attention standard à chaque passage logique, les clés et valeurs associées aux passages peuvent rester différentes. Le KV cache peut donc croître avec la profondeur de calcul, même lorsque les paramètres sont partagés.

Prenons un calcul d’exercice. Pour chaque position et chaque passage logique, nous conservons une clé et une valeur. Chacune comporte quatre têtes de soixante-quatre composantes, stockées sur deux octets. Deux, multiplié par quatre, multiplié par soixante-quatre, multiplié par deux donne mille vingt-quatre octets par position et par passage.

Pour mille vingt-quatre positions, ce poste représente un mébioctet par passage logique. Avec douze passages logiques conservés séparément, nous obtenons douze mébioctets pour une séquence dans ce dessin. Avec seize séquences identiques, ce poste atteint cent quatre-vingt-douze mébioctets. Les valeurs sont petites parce que nous avons choisi un exemple facile à vérifier.

Le point à retenir est la forme du calcul, pas la taille de cet exemple. Nous multiplions le nombre de positions, les séquences actives et les états réellement conservés. Compter seulement les quatre blocs physiques aurait donné un résultat trois fois plus petit ici. Ce serait faux si le moteur garde bien douze ensembles logiques de clés et valeurs.

Certaines recherches cherchent justement à partager ou compresser ces états. Elles changent alors la représentation conservée ou la manière de la reconstruire. Nous devons vérifier si cette modification demande un apprentissage particulier et si elle préserve les résultats attendus. Une économie sur les poids et une économie sur le cache sont deux résultats distincts.

Le nouveau budget de notre pilote doit donc comprendre les fichiers de poids, la mémoire des poids chargés, le cache et le travail temporaire. Si une annonce ne donne que le premier poste, nous ne pouvons pas en déduire le nombre de demandes simultanées. Nous savons maintenant pourquoi le serveur d’inférence devient aussi important que la taille affichée sur la fiche du modèle.

### Sources

- [TALA — Breaking the KV Cache Bottleneck in Looped Transformers](https://arxiv.org/abs/2611.39694) — 29 novembre 2026. Représentation partagée des états KV apprise ; distinction entre couches physiques et passages logiques.

## 07 — Le modèle doit apprendre cette organisation

Exiger le **checkpoint**, sa configuration et la recette du moteur. L’apprentissage doit préparer le réseau aux passages répétés. Distinguer les transformations numériques internes et la génération de tokens de chain-of-thought.

### Narration

Revenons à la proposition de départ : ajouter une boucle à un modèle déjà disponible. Pour que cette proposition ait un sens, il faut préciser comment le réseau a appris à gérer les passages répétés. Réutiliser des poids n’est pas simplement répéter une instruction dans une application. C’est modifier le chemin numérique parcouru par les représentations.

Un apprentissage conçu pour cette architecture peut préparer les états à s’améliorer au fil des passages. Il peut aussi apprendre une règle de sortie. Les données, les objectifs et la stabilité de cet apprentissage comptent alors autant que le dessin des flèches. Deux architectures avec un nombre de paramètres proche peuvent différer par toute cette préparation.

Des travaux comme Closing the Loop étudient aussi la conversion de réseaux existants vers une organisation récurrente, avec des étapes d’apprentissage et des modifications explicites. Cela ne correspond pas à un bouton qui rendrait gratuitement n’importe quel fichier de poids plus intelligent. L’article apporte une méthode à examiner et des expériences à comparer.

Dans une entreprise qui veut seulement exploiter un modèle, cette distinction change la sélection. Nous cherchons d’abord des poids, une configuration et un chemin de chargement publiés pour l’architecture retenue. Nous vérifions ensuite que le moteur exécute les passages et les sorties comme prévu. Une commande qui démarre sans erreur ne garantit pas que toute l’architecture soit implémentée correctement.

Nous évitons également une confusion avec la chain-of-thought. Un modèle peut produire des tokens de raisonnement visibles ou cachés par le service. Une boucle interne transforme des états numériques avant ou pendant la production des tokens. Les deux approches peuvent coexister, mais les budgets de tokens facturés ne décrivent pas forcément tout le calcul interne.

Notre dossier de pilote doit donc nommer trois éléments : le checkpoint exact, la recette du moteur et les paramètres d’exécution autorisés. Nous ajoutons les limites connues de cette combinaison. Cette précision permet de reproduire un résultat et de comprendre un écart. Nous pouvons alors regarder les recherches qui cherchent à rendre cette exécution plus rapide ou moins volumineuse.

### Sources

- [Closing the Loop — Practical Training Recipes, v2](https://arxiv.org/abs/2610.00673v2) — 23 novembre 2026. Recettes d’apprentissage, adaptation de modèles et comparaisons contrôlées.

## 08 — Deux recherches qui attaquent deux coûts différents

**LoopAhead** attaque le temps de génération avec un speculative decoding adapté. **TALA** attaque la représentation des états KV et demande une architecture apprise correspondante. Ne pas multiplier les meilleurs gains d’articles évalués séparément.

### Narration

Le premier problème est le temps de génération. LoopAhead, publié fin novembre deux mille vingt-six, propose une organisation de speculative decoding adaptée aux Transformers à boucles. L’idée générale est de préparer des candidats et de faire progresser leur vérification dans les étapes restantes. Le travail cherche à mieux organiser le chemin de calcul, pas à supprimer la nécessité de vérifier les candidats.

Les auteurs annoncent des accélérations dans leurs configurations d’évaluation. Nous conservons les conditions importantes : modèles choisis, génération gloutonne, baselines et jeux de tâches. Ces chiffres ne se transfèrent pas automatiquement à une conversation longue, à un autre sampling ou à un service sous forte concurrence. Le bon prolongement est de reproduire une configuration proche de notre besoin.

Le deuxième problème est la mémoire des états. TALA, un autre travail publié à la même période, propose de partager une représentation de base liée au token et de lui ajouter des représentations compactes propres aux étapes. Les clés et valeurs sont reconstruites à partir de ces éléments. Il s’agit d’une modification de représentation avec un apprentissage adapté.

Cette différence compte pour notre équipe. Une optimisation de serving présentée comme utilisable sans nouvel apprentissage ne demande pas le même projet qu’une nouvelle architecture de cache apprise pendant l’entraînement. Dans un cas, nous pouvons peut-être tester une implémentation avec un checkpoint existant. Dans l’autre, il faut les poids et la recette qui correspondent à la représentation nouvelle.

Nous ne multiplions pas non plus les meilleurs gains des deux articles pour annoncer une économie totale. Les mesures portent sur des périmètres et des configurations qui peuvent être différents. Deux améliorations peuvent se combiner, se recouvrir ou déplacer le facteur limitant. Il faut une exécution commune pour savoir ce qu’elles apportent ensemble.

Notre tableau de veille comporte donc une colonne très pratique : que faut-il changer pour essayer ? Le moteur seulement, les poids, l’architecture, le matériel ou plusieurs éléments à la fois ? Cette colonne aide à distinguer une piste de recherche prometteuse et une option que notre équipe peut intégrer dans son pilote de la semaine.

### Sources

- [LoopAhead — Meet the Future Halfway](https://arxiv.org/abs/2611.40037) — 29 novembre 2026. Speculative decoding adapté aux modèles à boucles ; résultats conditionnés au protocole des auteurs.
- [TALA — Breaking the KV Cache Bottleneck in Looped Transformers](https://arxiv.org/abs/2611.39694) — 29 novembre 2026. Représentation partagée des états KV apprise ; distinction entre couches physiques et passages logiques.

## 09 — Préparer une comparaison qui répond à notre besoin

Tenir trois tableaux : **qualité des résultats**, **ressources**, **service sous charge**. Conserver les conditions d’exécution et les dépassements de budget. Comparer les erreurs par famille de tâches, pas seulement la moyenne des scores.

### Narration

Nous revenons au service interne. Notre équipe choisit un petit ensemble de tâches avec des réponses vérifiables : extraire des valeurs d’un document, expliquer un calcul fourni et corriger une fonction avec des tests. Certaines tâches exigent plusieurs étapes. D’autres vérifient surtout qu’une information explicite n’est pas oubliée. Nous séparons ces familles pour comprendre les réussites et les erreurs.

Nous fixons les entrées, les consignes, les outils autorisés et les critères de réussite. Nous conservons une configuration de référence. Nous essayons ensuite le modèle à boucles avec les réglages réellement pris en charge. Si nous changeons à la fois le modèle, le moteur, le sampling et le contexte, nous ne saurons pas expliquer un résultat différent.

Le premier tableau décrit le résultat utile. Le deuxième décrit les ressources : poids sur disque, mémoire au chargement, maximum de mémoire pendant le trafic et temps de calcul. Le troisième décrit le service : délai avant le premier token, temps de réponse complet, erreurs et demandes simultanées. Ces tableaux se répondent sans se remplacer.

Nous ajoutons les demandes qui dépassent leur budget. Un modèle peut réussir une tâche avec beaucoup plus de boucles ou de tokens qu’un autre. Ce résultat reste intéressant, mais son coût doit rester visible. Inversement, une exécution très rapide qui échoue sur les critères n’est pas une économie pour la tâche demandée.

Un résultat favorable conduit à élargir progressivement le pilote. Un résultat défavorable conduit à examiner la cause : connaissance absente, raisonnement insuffisant, format mal suivi ou moteur incomplet. Nous ne rejetons pas toute la famille sur une commande mal configurée. Nous ne déclarons pas non plus la famille prête parce qu’une démonstration isolée a réussi.

Cette comparaison est à la portée d’une équipe d’ingénierie sans qu’elle entraîne elle-même un modèle de fondation. Elle demande surtout une combinaison publiée et exploitable, des tâches représentatives et des mesures cohérentes. C’est à ces conditions que la recherche sur le partage des paramètres peut devenir une option concrète de service.

### Sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.
- [Closing the Loop — Practical Training Recipes, v2](https://arxiv.org/abs/2610.00673v2) — 23 novembre 2026. Recettes d’apprentissage, adaptation de modèles et comparaisons contrôlées.

## 10 — Ce que cette piste change pour la suite

Exercice différent : **6 blocs × 80 M paramètres × 2 octets = 0,96 Go** de poids pour les blocs. Deux boucles exécutent **12 passages**. Ajouter une boucle ne change pas ces poids uniques, mais augmente le travail et peut changer le cache.

### Narration

Nous pouvons maintenant répondre à la proposition initiale. Oui, une architecture peut augmenter le travail réalisé avec un ensemble de poids donné. Oui, cela peut réduire la mémoire des paramètres pour certaines capacités. Mais le calcul, les états conservés et la qualité sur les tâches visées doivent encore être examinés. Le nombre de paramètres n’est pas un devis complet d’inférence.

Pour l’équipe, l’opportunité est de disposer de davantage de choix. Un modèle compact peut devenir pertinent pour une famille de tâches auparavant confiée à un service plus coûteux ou plus volumineux. Cette possibilité dépend du checkpoint, du moteur et du trafic. Elle ne signifie pas que tous les usages auront besoin du même modèle ou du même budget de raisonnement.

L’exercice facultatif change les nombres. Imaginez six blocs physiques de quatre-vingts millions de paramètres, parcourus deux fois. Au format de deux octets, les poids de ces blocs occupent neuf cent soixante millions d’octets, soit zéro virgule quatre-vingt-seize gigaoctet décimal. Le chemin exécute douze passages de bloc. Vérifiez séparément ces deux comptes avant d’estimer une durée.

Ajoutez ensuite un passage supplémentaire pour certaines demandes. Le stockage des poids ne change pas dans ce dessin. Le travail exécuté augmente, et le budget des états peut changer selon l’architecture. Expliquez quelles mesures vous demanderiez au moteur pour savoir si ce réglage améliore réellement le service, plutôt que de conserver seulement un meilleur score de démonstration.

Nous gardons donc quatre questions pour la veille : quels paramètres sont partagés, quel travail est répété, quels états sont conservés et quelles tâches s’améliorent ? Un article devient plus facile à lire quand ces questions restent visibles. Il devient aussi plus facile de repérer ce qu’il ne mesure pas encore.

La prochaine piste du parcours pose un problème différent : faire fonctionner des modèles dont les poids dépassent la mémoire rapide disponible, notamment en déplaçant des experts. Nous ne chercherons plus seulement à réutiliser les mêmes paramètres. Nous examinerons le prix du transport des données, et pourquoi une exécution possible peut rester beaucoup trop lente pour le travail quotidien.

### Sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.
- [TALA — Breaking the KV Cache Bottleneck in Looped Transformers](https://arxiv.org/abs/2611.39694) — 29 novembre 2026. Représentation partagée des états KV apprise ; distinction entre couches physiques et passages logiques.

## Exercices facultatifs

### Cinq blocs de 60 millions de paramètres sont parcourus quatre fois. Les poids des blocs utilisent 2 octets par paramètre. Quels comptes sont corrects ?

300 millions de paramètres uniques, 0,6 Go de poids et 20 passages.

5 × 60 M = 300 M ; multiplié par 2 octets : 600 M d’octets. Les 4 boucles exécutent 20 passages.

### Sur dix tokens, quatre utilisent une boucle et six utilisent trois boucles. Combien de boucles sont exécutées ?

22.

4 × 1 + 6 × 3 = 22 ; le gain de travail ne se traduit pas automatiquement par le même gain de temps.

### Une architecture conserve 2 Mio de KV par séquence et passage logique. Elle garde 10 passages pour 8 séquences. Quel budget pour ce poste seul ?

160 Mio.

2 × 10 × 8 = 160 Mio pour ce poste. Les autres mémoires restent à compter.

### Un petit modèle à boucles réussit mieux un benchmark de raisonnement. Que tester avant de remplacer un modèle de votre service ?

Les tâches utiles, la qualité, les erreurs, le cache, les délais et le moteur pris en charge.

La décision porte sur le service obtenu dans ses conditions d’usage.

## Glossaire

- **Looped Transformer** : Architecture qui réutilise des blocs de paramètres pour plusieurs passages de calcul.
- **Passage logique** : Une exécution d’un bloc dans le chemin de calcul ; plusieurs passages peuvent partager les mêmes poids physiques.
- **Early exit** : Sortie avant le nombre maximal d’étapes selon une politique prévue par le modèle et son moteur.
- **Checkpoint** : Version enregistrée des poids et de leur configuration, à associer à une implémentation compatible.

## Registre des sources

- [Ouro — Scaling Latent Reasoning via Looped Language Models, v6](https://arxiv.org/abs/2510.25741v6) — 11 octobre 2026. Architecture à poids partagés et résultats rapportés par les auteurs ; aucune équivalence universelle entre tailles de modèles.
- [Closing the Loop — Practical Training Recipes, v2](https://arxiv.org/abs/2610.00673v2) — 23 novembre 2026. Recettes d’apprentissage, adaptation de modèles et comparaisons contrôlées.
- [LoopAhead — Meet the Future Halfway](https://arxiv.org/abs/2611.40037) — 29 novembre 2026. Speculative decoding adapté aux modèles à boucles ; résultats conditionnés au protocole des auteurs.
- [TALA — Breaking the KV Cache Bottleneck in Looped Transformers](https://arxiv.org/abs/2611.39694) — 29 novembre 2026. Représentation partagée des états KV apprise ; distinction entre couches physiques et passages logiques.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
