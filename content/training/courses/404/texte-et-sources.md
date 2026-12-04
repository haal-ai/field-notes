# 404 — Veille : attention et optimisations du serving

Un dossier long ralentit le service. Comparons les nouveaux kernels, la sélection sparse, Forecast et le réemploi KV en suivant les octets, les millisecondes et les informations que la réponse doit conserver.

## Objectif

Analyser un résultat de recherche puis ses conditions de déploiement.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Une longue entrée ralentit le service

Une longue entrée peut augmenter le prefill, le cache et l’attente sous charge. Distinguer **mieux exécuter**, **sélectionner**, **réutiliser** et **préparer/déplacer**. Le cours suit leurs effets sur un service concret.

### Narration

Notre équipe a maintenant un service qui répond correctement à de petites questions. Un utilisateur lui fournit un dossier beaucoup plus long. Le temps avant la réponse augmente, le cache occupe davantage de mémoire et le nombre de demandes simultanées diminue. Nous allons regarder quelles optimisations visent ces différents coûts et comment vérifier leur effet.

Nous connaissons le mécanisme de l’attention et le rôle du moteur d’inférence. Cette leçon ne recommence pas le calcul des queries, keys et values. Elle pose une question d’ingénierie : peut-on éviter des mouvements ou des calculs inutiles tout en conservant la qualité demandée ? La réponse dépend de ce qui change dans l’exécution.

Nous allons distinguer quatre actions. Mieux exécuter le même calcul. Choisir une partie des données à traiter. Réutiliser des états déjà calculés. Déplacer ou préparer ces états sur un autre niveau de mémoire. Ces actions peuvent se combiner, mais elles ne donnent pas les mêmes garanties et elles ne résolvent pas le même facteur limitant.

Notre exemple de transport utilisera huit blocs de quatre mégaoctets chacun. Une étape en demande deux. Le chemin entre l’hôte et le GPU fournit trente-deux gigaoctets par seconde dans l’exercice. Nous pourrons ainsi compter les octets et les millisecondes avant de parler d’une méthode réelle comme SparDA.

SparDA, dans sa révision de novembre deux mille vingt-six, explore notamment une sélection apprise qui prépare les blocs d’attention d’une étape suivante. Le projet fournit du code public. Nous nous en servirons comme cas de recherche, sans présenter ses meilleurs résultats comme un gain garanti pour tous les modèles ou tous les moteurs.

Nous terminerons par un protocole pour notre service à longues entrées. Il devra montrer ce qui s’améliore : mémoire, délai initial, débit ou qualité du travail complet. Une seule grande flèche marquée plus rapide ne suffirait pas à savoir quelle option l’équipe peut réellement adopter.

### Sources

- [SparDA — Sparse Decoupled Attention, v2](https://arxiv.org/abs/2606.04511v2) — 24 novembre 2026. Forecast, adaptation apprise et résultats conditionnés à leurs baselines ; pas un benchmark local.

## 02 — Mieux exécuter n’est pas choisir moins

FlashAttention vise une attention exacte mieux organisée. La sparse attention sélectionne une partie des positions ou blocs. Les vérifications numériques et les tests de conservation des informations ne répondent pas à la même question.

### Narration

Commençons par deux changements qui se ressemblent dans une annonce mais diffèrent dans le calcul. Une implémentation peut organiser les opérations et les transferts pour éviter de grands résultats intermédiaires. Une autre peut choisir de ne pas traiter certaines positions. Les deux peuvent réduire des coûts, mais seule la deuxième change explicitement l’ensemble des données utilisées par l’attention.

La famille FlashAttention illustre la première direction : organiser une attention exacte de façon plus efficace en tenant compte des mouvements de données. Le mot exacte désigne ici le calcul visé, avec les limites habituelles des représentations numériques. Il ne faut pas le transformer en promesse d’identité bit à bit de toutes les sorties entre tous les matériels.

L’attention sparse illustre une autre direction : sélectionner des positions ou des blocs pour limiter le travail. La qualité dépend alors de ce que la sélection conserve et de ce qu’elle laisse de côté. Une information peu fréquente mais décisive dans un document peut être un bon cas de test. Une moyenne globale peut cacher cette difficulté.

Notre tableau de comparaison indique donc l’objet modifié. Si l’on change seulement l’organisation d’un calcul, nous recherchons notamment des vérifications numériques et des résultats équivalents selon le cadre prévu. Si l’on change la sélection des informations, nous ajoutons des tests qui vérifient que les éléments nécessaires à la réponse restent accessibles.

Cette distinction évite de comparer deux gains sous une étiquette unique. Un kernel plus efficace peut accélérer une configuration existante. Une nouvelle attention peut demander une architecture, des poids ou une adaptation spécifiques. Le délai nécessaire pour l’intégrer et les contrôles de qualité ne seront pas les mêmes pour l’équipe.

Nous gardons donc deux colonnes dès le départ : ce qui est économisé et ce qui doit rester vrai. Elles nous accompagneront lorsque nous déplacerons le cache ou ajouterons une sélection prédictive. Avant cela, examinons le coût des données que notre exemple doit effectivement transporter.

### Sources

- [Dao-AILab — FlashAttention](https://github.com/Dao-AILab/flash-attention) — Documentation consultée le 4 décembre 2026. Famille d’implémentations d’attention exacte ; ne pas confondre avec une sélection sparse ni promettre une égalité bit à bit générale.

## 03 — Compter les blocs utiles

Exercice décimal : **8 × 4 Mo = 32 Mo** ; à 32 Go/s : **1 ms** de transport au minimum. Deux blocs : **8 Mo → 0,25 ms**. Si la sélection ajoute 0,4 ms séquentiels : **0,65 ms**, hors autres opérations. Aucun de ces nombres n’est un résultat SparDA.

### Narration

Notre exemple contient huit blocs de quatre millions d’octets, soit trente-deux millions d’octets au total. Le chemin de transport peut fournir trente-deux milliards d’octets en une seconde. Avec ces unités décimales, le transport seul demande au moins une milliseconde.

Le calcul du dessin divise un volume par un débit utile supposé.

Si une sélection valable ne demande que deux blocs, le volume devient huit millions d’octets. Sur le même chemin, la borne de transport devient un quart de milliseconde. Le volume a été divisé par quatre. Ce résultat ne dit pas encore si le temps complet d’une étape sera divisé par quatre : il reste le coût de sélection, le calcul et les autres opérations.

Imaginons que la sélection coûte elle-même quatre dixièmes de milliseconde. La lecture choisie prend un quart de milliseconde dans notre borne. Si ces travaux se suivent, ils occupent déjà soixante-cinq centièmes de milliseconde avant les autres coûts. Nous devons donc mesurer le coût ajouté pour obtenir le volume réduit.

Le nombre de blocs sélectionnés doit aussi rester cohérent avec le résultat attendu. Garder deux blocs au hasard ne prouve rien. Il faut une règle de sélection, puis une observation de la qualité sur les tâches visées. Le bon nombre dépend du contexte, de l’architecture et de la tolérance aux erreurs du service.

Enfin, un bloc demandé peut déjà être dans la mémoire utile. Nous séparons alors les octets consultés par l’attention et les octets transférés depuis un autre niveau. Les deux volumes ne sont pas forcément identiques. Un cache de blocs peut réduire les transferts sans réduire le nombre de positions effectivement utilisées dans le calcul.

Notre fiche comporte donc trois nombres : blocs retenus, octets à transférer et coût de la sélection. Cette séparation rend le test plus lisible. Elle nous prépare à une optimisation de timing : commencer à préparer les bons blocs pendant que le calcul courant continue.

### Sources

- [NVlabs — SparDA, code public](https://github.com/NVlabs/SparDA) — Dépôt consulté le 4 décembre 2026. Implémentation et conditions pour reproduire les configurations publiques.

## 04 — Préparer l’étape suivante

Exercice : calcul courant 0,2 ms et transfert 0,25 ms. Séquentiel : **0,45 ms**. Recouvrement idéal autorisé : au moins **0,25 ms**. Le moment de départ et la qualité du choix restent déterminants.

### Narration

Nous avons vu avec les experts que le prefetch tente de déplacer une lecture hors du chemin d’attente. Appliquons maintenant cette idée aux blocs de KV. Le problème est de savoir quels blocs seront nécessaires avant que l’étape suivante ne les réclame. Si ce choix arrive trop tard, le calcul s’arrête encore pour attendre leur transfert.

Dans notre nouvel exemple, le calcul courant dure deux dixièmes de milliseconde. Préparer les blocs nécessaires à l’étape suivante demande un quart de milliseconde sur le chemin supposé. Sans recouvrement, ces travaux demanderaient quarante-cinq centièmes de milliseconde. Avec un départ simultané réellement possible, leur durée commune reste au moins un quart de milliseconde.

Si la préparation ne commence qu’un dixième de milliseconde après le calcul courant, une partie de la fenêtre a déjà disparu. Nous ne récupérons pas le même gain. Le calendrier du choix et du transfert compte autant que le nombre d’octets. C’est pourquoi un diagramme avec deux lignes parallèles doit montrer leur moment de départ.

Il faut également savoir ce que signifie un mauvais choix. Dans un simple prefetch, on peut parfois attendre une donnée manquante et conserver le même calcul. Dans une méthode qui utilise la prédiction pour sélectionner les données de l’attention, le choix peut aussi modifier le résultat. Nous ne confondons pas la présence des blocs à temps et la qualité de leur sélection.

La mémoire disponible impose encore une limite. Garder tous les blocs préparés pour plusieurs demandes peut occuper l’espace que l’on voulait libérer. Un mécanisme utile pour une demande isolée peut moins bien se comporter lorsque plusieurs utilisateurs préparent des contextes différents. Nous testerons donc la concurrence et les défauts de préparation.

Nous avons maintenant un cadre pour regarder SparDA : une sélection, une préparation anticipée et une exécution qui doivent être coordonnées. Ouvrons ce que la méthode ajoute, puis séparons cet apport des résultats mesurés dans les configurations des auteurs.

### Sources

- [SparDA — Sparse Decoupled Attention, v2](https://arxiv.org/abs/2606.04511v2) — 24 novembre 2026. Forecast, adaptation apprise et résultats conditionnés à leurs baselines ; pas un benchmark local.

## 05 — Ce que Forecast apporte dans SparDA

**Forecast** prépare une sélection pour le layer suivant, séparément de la query d’attention courante. Dans les modèles 8B évalués, les projections Forecast sont apprises avec le backbone gelé. Une combinaison modèle, adaptation et implémentation est requise.

### Narration

SparDA ajoute une projection appelée Forecast, distincte des projections Query, Key et Value. Son rôle est de prévoir les blocs utiles pour le layer suivant, pendant que l’attention du layer courant continue. Le dessin sépare donc la sélection anticipée et le calcul d’attention qui utilise la query courante.

Dans les expériences publiées sur des modèles de huit milliards de paramètres, les auteurs entraînent les projections Forecast en gardant le backbone gelé. Cette préparation fait partie de la méthode. Il ne suffit donc pas d’ajouter une option de transport à n’importe quel checkpoint pour affirmer que l’on exécute la même architecture.

Revenons à notre équipe. La première question est de trouver une combinaison publiée de poids, de configuration et d’implémentation qui correspond à l’expérience que nous voulons reproduire. La deuxième est de vérifier que notre matériel et nos versions satisfont ses conditions. Le code disponible rend l’essai envisageable, mais ne remplace pas ces vérifications.

Le changement soulève ensuite deux questions distinctes. Les blocs retenus permettent-ils de conserver les informations nécessaires aux tâches ? Et leur préparation réduit-elle réellement les attentes sur notre machine ? Nous pouvons obtenir un bon résultat sur l’une et un résultat insuffisant sur l’autre. Nos journaux et nos critères doivent permettre de voir les deux.

Nous ne décrivons pas Forecast comme un oracle qui connaît toujours les bonnes données. Nous observons une méthode apprise, avec ses résultats et ses limites d’évaluation. Une tâche construite pour retrouver une information rare à différentes positions du contexte peut aider à examiner les sélections. Une charge avec plusieurs demandes aide à examiner le chemin de transport.

Ce découpage donne une manière concrète de préparer le pilote : une partie qualité, une partie mémoire et une partie timing. Nous pouvons maintenant lire les chiffres de l’article sans les détacher de leur baseline, de leur taille de batch et de leur modèle.

### Sources

- [SparDA — Sparse Decoupled Attention, v2](https://arxiv.org/abs/2606.04511v2) — 24 novembre 2026. Forecast, adaptation apprise et résultats conditionnés à leurs baselines ; pas un benchmark local.
- [NVlabs — SparDA, code public](https://github.com/NVlabs/SparDA) — Dépôt consulté le 4 décembre 2026. Implémentation et conditions pour reproduire les configurations publiques.

## 06 — Lire le gain avec son comparateur

SparDA rapporte **jusqu’à 1,7×** de decode face à sparse avec offload, et **jusqu’à 5,3×** de débit face à une baseline sans offload, notamment grâce à des batchs plus grands. Ces facteurs n’ont pas le même comparateur et ne se multiplient pas.

### Narration

L’article rapporte jusqu’à un virgule sept fois d’accélération du decode face à une baseline sparse avec offload dans ses expériences. Il rapporte aussi un gain de débit pouvant atteindre cinq virgule trois fois face à une autre baseline, sans offload, en permettant des batchs plus grands. Ces deux nombres ne répondent pas à la même comparaison.

Dans le premier cas, nous regardons une amélioration d’exécution face à un chemin qui déplace déjà le cache. Dans le deuxième, la capacité mémoire supplémentaire permet aussi d’accueillir davantage de travail simultané. Le débit total peut donc augmenter sans que chaque utilisateur voie sa réponse complète accélérer du même facteur.

Un résultat de débit doit être lu avec le nombre de demandes, les longueurs d’entrée et de sortie et les limites de mémoire. Si une configuration traite davantage de requêtes à la fois, nous relevons aussi les délais individuels. Une file qui produit beaucoup de tokens peut rester désagréable pour une personne qui attend son premier résultat.

La baseline doit correspondre à une option réellement pertinente. Comparer à une configuration mal réglée ou incapable d’utiliser toute la mémoire ne suffit pas pour décider du service. Nous conservons la meilleure configuration de référence que notre équipe sait raisonnablement exploiter, avec ses versions et ses réglages documentés.

Nous demandons enfin la qualité obtenue dans les mêmes conditions. Un meilleur débit avec moins d’informations utiles dans les réponses ne constitue pas le même service. Les critères de qualité peuvent être des réponses vérifiables, des tests ou une lecture humaine ciblée selon la tâche. Nous les fixons avant d’examiner les courbes de vitesse.

La conclusion de cette lecture n’est pas une promesse de gain pour notre projet. Elle indique une piste qui mérite un essai et les conditions à conserver pour interpréter le résultat. Regardons maintenant une autre optimisation de mémoire, qui réutilise un contexte déjà traité plutôt que de changer la sélection de l’attention.

### Sources

- [SparDA — Sparse Decoupled Attention, v2](https://arxiv.org/abs/2606.04511v2) — 24 novembre 2026. Forecast, adaptation apprise et résultats conditionnés à leurs baselines ; pas un benchmark local.

## 07 — Restaurer un contexte déjà calculé

Réutiliser un KV compatible évite du recalcul. Exemple inventé : **800 ms de recalcul contre 300 ms de restauration = 500 ms évitées** pour ce chemin. Vérifier la clé, l’invalidation, l’absence du cache et les versions.

### Narration

Un agent peut envoyer plusieurs fois le même long préfixe : consignes, définitions d’outils et fichiers inchangés. Recalculer ce préfixe consomme du travail. Un cache peut conserver les états correspondants, puis les réutiliser lorsque les conditions de réemploi sont satisfaites. Nous changeons ici le travail à refaire, pas les poids du modèle ni nécessairement la sélection de ses positions.

L’intérêt dépend du temps de restauration. Prenons un autre calcul inventé : recalculer le préfixe demanderait huit cents millisecondes. Rechercher puis restaurer ses états en demanderait trois cents. Si ces nombres représentent bien le chemin complet, le réemploi évite cinq cents millisecondes pour cette partie de la demande. Si la restauration en demandait mille, cette décision pourrait devenir défavorable.

Le système doit également reconnaître les états compatibles. Le même texte visible ne suffit pas toujours : le modèle, la tokenisation, les positions et certains réglages peuvent compter. Une version modifiée d’un fichier ne doit pas recevoir silencieusement les états d’une ancienne version. Nous voulons une clé de réemploi et une règle d’invalidation vérifiables.

Des couches comme Dynamo organisent notamment des composants de serving et de gestion du cache autour de moteurs existants. Cela ne remplace pas automatiquement le moteur d’inférence. La configuration choisie doit préciser les connecteurs, les emplacements du cache et les chemins pris en charge dans les versions utilisées.

Cette réutilisation peut libérer du calcul, mais elle ajoute des dépendances de mémoire, de réseau ou de stockage. Nous testons aussi le cas où le cache est absent, plein ou indisponible. Le service doit avoir un comportement prévu : recalculer, attendre ou refuser selon ses objectifs, plutôt que compter uniquement sur les meilleurs hits.

Nous pouvons maintenant relier ce mécanisme à une offre d’intégration concrète. Elle illustre la manière dont un acteur du stockage cherche à fournir une partie de ce service, mais ses mesures doivent conserver leur statut de résultats fournisseur.

### Sources

- [NVIDIA — Dynamo, documentation versionnée 1.7.0](https://docs.nvidia.com/dynamo/v1.7.0/) — Version de documentation 1.7.0 consultée le 4 décembre 2026, sans affirmation de dernière version installée. Coordination du serving, moteurs et cache ; les connecteurs et versions restent à fixer pour un essai.

## 08 — Situer un résultat d’intégration

Scality rapporte **166 ms au premier token**, contexte **14 000 tokens**, avec **8 GPU et 5 serveurs de stockage** dans son laboratoire. Résultat fournisseur à conserver avec ses conditions ; ce n’est ni le temps de la réponse complète ni notre benchmark.

### Narration

Scality décrit une intégration de cache KV partagé dans son offre d’inférence. Le mécanisme vise notamment les contextes réutilisés par des sessions d’agents. L’offre s’appuie sur des briques de serving existantes et une couche de stockage. Elle répond donc à un problème différent de celui de Colibri, qui déplace des poids d’experts, ou de Forecast, qui anticipe une sélection de blocs.

Dans son laboratoire publié, Scality rapporte un délai au premier token de cent soixante-six millisecondes pour un contexte de quatorze mille tokens. Le dossier décrit une infrastructure de huit GPU et cinq serveurs de stockage. Nous attribuons ces valeurs au fournisseur ; nous ne les présentons pas comme une mesure de notre propre pilote ni comme un résultat pour tout trafic.

Le délai au premier token ne décrit pas la réponse complète. Le calcul des tokens suivants, les outils appelés et la longueur de sortie continuent à compter. Pour notre équipe, la mesure intéressante sera le délai du travail utile : par exemple obtenir une synthèse correcte, citer les bons supports et terminer les opérations demandées.

Nous voulons aussi connaître le taux de réemploi du cache. Un test avec le même préfixe déjà présent ne représente pas un ensemble d’utilisateurs apportant des dossiers nouveaux. Nous préparons donc au moins trois situations : données déjà présentes, données absentes et mélange représentatif. Le résultat moyen doit être accompagné de ces conditions.

La même discipline vaut pour les ressources. Quel volume d’états est stocké ? Combien de demandes partagent effectivement un préfixe compatible ? Quel débit traverse le réseau ? Quels composants sont nécessaires pour maintenir ce résultat lorsque le trafic augmente ? Ces questions transforment un exemple de laboratoire en point de départ d’évaluation.

L’offre commerciale montre qu’une intégration devient disponible ; elle ne ferme pas la comparaison. Nous pouvons demander un essai avec les mêmes entrées et les mêmes critères à plusieurs configurations. Nous savons maintenant quelles mesures réunir pour éviter de comparer une démonstration de cache chaud et un service complet à froid.

### Sources

- [Scality — Shared KV cache for AI inference](https://www.solved.scality.com/shared-kv-cache-ai-inference/) — Article du 8 octobre 2026, consulté le 4 décembre. 166 ms TTFT, contexte 14K et laboratoire annoncé avec 8 GPU et 5 serveurs de stockage : résultat fournisseur, pas garantie de service complet.

## 09 — Comparer les optimisations sur le service complet

Comparer une référence exploitable et une modification identifiée. Relever **qualité**, **ressources** et **service**. Varier contexte, concurrence, présence du cache et transitions difficiles.

**Cas complémentaire — Un cache chaud ne répond pas à toutes les questions**

Prenons un cas fictif pour préparer cette comparaison. Le service traite trois sortes de demandes : un même dossier souvent repris, des dossiers différents de taille moyenne et quelques dossiers très longs. Une optimisation de réutilisation peut surtout aider le premier groupe. Une attention sparse peut changer le troisième. Mélanger les trois dans une seule moyenne risque de cacher le mécanisme que nous cherchons à vérifier.

### Narration

Nous revenons à notre dossier long. Nous conservons un jeu de tâches, une configuration de référence et un résultat attendu. Nous essayons d’abord une seule modification clairement identifiée : autre kernel d’attention, sélection sparse adaptée, nouvelle politique de cache ou restauration externe. Si plusieurs changements sont nécessaires ensemble, nous les décrivons comme un ensemble plutôt que d’attribuer tout le gain à un seul nom.

Le tableau qualité vérifie la présence des faits utiles, les erreurs et le respect du format. Le tableau ressources relève la mémoire des poids, les états, les buffers et les transferts disponibles. Le tableau service conserve les délais, les erreurs, le débit et les demandes refusées. Ces trois vues empêchent un seul chiffre de masquer le reste.

Nous faisons varier les longueurs et la concurrence. Une entrée courte peut ne pas révéler le facteur limitant que la recherche vise. Une entrée longue unique peut ne pas révéler la saturation sous plusieurs utilisateurs. Le trafic d’essai doit donc correspondre au service à proposer, avec des limites écrites que l’équipe peut expliquer.

Nous conservons également les cas difficiles : information rare, préfixe modifié, cache absent, grande sortie ou demande annulée. Une optimisation peut réussir le cas répété de démonstration et échouer sur une transition. Les essais servent à voir ces limites avant de les découvrir dans un usage métier.

Un résultat favorable peut conduire à un pilote plus large. Un écart peut conduire à modifier la configuration, le contexte accepté ou le choix de méthode. Nous évitons de modifier les critères de réussite simplement pour faire gagner la dernière optimisation testée. Le besoin du service reste la référence commune.

Prenons un cas fictif pour préparer cette comparaison. Le service traite trois sortes de demandes : un même dossier souvent repris, des dossiers différents de taille moyenne et quelques dossiers très longs. Une optimisation de réutilisation peut surtout aider le premier groupe. Une attention sparse peut changer le troisième. Mélanger les trois dans une seule moyenne risque de cacher le mécanisme que nous cherchons à vérifier.

L’équipe garde donc le nombre de demandes de chaque groupe et le résultat accepté. Elle observe aussi la mémoire disponible après les traitements. Un service peut terminer très vite une répétition parce que son contexte reste en mémoire, puis refuser une nouvelle requête faute de place. Le gain sur une répétition et la capacité globale doivent être présentés ensemble.

Le protocole conserve deux passages distincts. Le premier part d’un état documenté sans réutilisation préalable. Le second représente les reprises de travail attendues. On ne choisit pas après coup le passage le plus favorable à chaque candidat. Si le service conserve un état entre deux mesures, cet état fait partie des conditions du résultat.

Enfin, la qualité est relue sur les documents longs qui motivent l’optimisation. Une réponse plus rapide mais privée d’une information indispensable ne résout pas notre problème. L’équipe recherche les cas où le résultat reste utile, puis mesure la charge qu’elle peut réellement servir. C’est cette combinaison qui donne une prochaine étape exploitable.

Il reste une dernière question pratique : quelles de ces pistes une équipe peut-elle essayer rapidement, et lesquelles demandent un projet de recherche ou une adaptation de modèle ? Notre classement final portera sur cette possibilité d’action, avec le niveau de preuve qui l’accompagne.

### Sources

- [NVIDIA — Dynamo, documentation versionnée 1.7.0](https://docs.nvidia.com/dynamo/v1.7.0/) — Version de documentation 1.7.0 consultée le 4 décembre 2026, sans affirmation de dernière version installée. Coordination du serving, moteurs et cache ; les connecteurs et versions restent à fixer pour un essai.
- [NVlabs — SparDA, code public](https://github.com/NVlabs/SparDA) — Dépôt consulté le 4 décembre 2026. Implémentation et conditions pour reproduire les configurations publiques.

## 10 — Choisir ce que l’équipe peut essayer

Classer les pistes selon la prochaine action : option compatible à essayer, checkpoint/adaptation à préparer, recherche à intégrer. Exercices différents : **30 Mo / 15 Go/s = 2 ms**, **6 Mo / 15 Go/s = 0,4 ms** ; restauration **20 + 180 = 200 ms** contre recalcul 400 ms.

### Narration

Notre première catégorie contient les optimisations déjà prises en charge par la combinaison de modèle et de moteur utilisée. Elles peuvent faire l’objet d’un essai limité avec une configuration reproductible. La deuxième contient celles qui demandent un autre checkpoint ou une adaptation apprise. La troisième contient les résultats de recherche dont l’intégration reste à réaliser pour notre environnement.

Ce classement ne mesure pas l’intérêt scientifique. Il aide à organiser le travail. Une piste prometteuse peut attendre pendant qu’une option plus simple résout le facteur limitant actuel. Une nouvelle attention peut devenir pertinente plus tard si les contextes ou la concurrence changent. La veille garde alors une question précise à suivre, plutôt qu’une liste de noms.

L’exercice facultatif change les blocs. Dix blocs contiennent chacun trois millions d’octets. La sélection conserve deux de ces blocs. Le chemin offre un débit utile de quinze milliards d’octets par seconde.

La borne de transport passe alors de deux millisecondes à zéro virgule quatre milliseconde. Ajoutez un coût de sélection de zéro virgule trois milliseconde, puis expliquez ce qu’il reste à mesurer avant de promettre un gain total.

Un deuxième cas utilise un cache externe. La recherche prend vingt millisecondes, la restauration cent quatre-vingts et le recalcul quatre cents. Le réemploi demande deux cents millisecondes pour ce chemin, soit deux cents de moins que le recalcul. Si les états sont incompatibles ou absents, ce gain ne s’applique plus. Proposez un trafic d’essai qui observe aussi ces situations.

Nous avons ainsi relié les nouvelles méthodes aux mêmes questions d’ingénierie : quel objet change, quel travail est évité, quel transport est déplacé et quelle qualité est conservée ? Les méthodes peuvent se compléter, mais leurs meilleurs gains séparés ne s’additionnent pas d’eux-mêmes. Une exécution commune doit établir le résultat.

Avec les modèles à boucles, le déplacement d’experts et les nouvelles attentions, nous disposons maintenant de trois directions de recherche distinctes. Les formations de marché examineront les acteurs qui rendent ces capacités accessibles. Notre équipe sait désormais demander les chiffres et les conditions qui permettent de passer d’une annonce à un essai utile.

### Sources

- [SparDA — Sparse Decoupled Attention, v2](https://arxiv.org/abs/2606.04511v2) — 24 novembre 2026. Forecast, adaptation apprise et résultats conditionnés à leurs baselines ; pas un benchmark local.
- [NVIDIA — Dynamo, documentation versionnée 1.7.0](https://docs.nvidia.com/dynamo/v1.7.0/) — Version de documentation 1.7.0 consultée le 4 décembre 2026, sans affirmation de dernière version installée. Coordination du serving, moteurs et cache ; les connecteurs et versions restent à fixer pour un essai.

## Exercices facultatifs

### 12 blocs de 2 Mo seraient transférés. Une sélection en retient 3. À 12 Go/s utiles, quelles bornes décimales pour les transferts seuls ?

2 ms pour 24 Mo, puis 0,5 ms pour 6 Mo.

Volume ÷ débit : 24/12000 s = 2 ms ; 6/12000 s = 0,5 ms.

### Une méthode annonce 1,7× face à A et 5,3× face à B avec un batch plus grand. Peut-on promettre 9,01× sur une demande ?

Non : les baselines, batchs et métriques diffèrent.

Le débit total et le délai individuel doivent être mesurés dans les conditions du service.

### La recherche d’un cache prend 30 ms, sa restauration 220 ms et le recalcul 600 ms. Quel gain sur ce chemin en cas de hit compatible ?

350 ms.

600 − (30 + 220) = 350 ms pour ce chemin ; un miss ou une incompatibilité change la situation.

### Quelle proposition distingue correctement les changements ?

Kernel exact, sélection sparse et réemploi KV modifient des objets différents.

Il faut nommer ce qui change et fixer les garanties attendues pour chaque cas.

## Glossaire

- **Sparse attention** : Attention qui sélectionne une partie des positions ou blocs selon une règle définie.
- **Forecast** : Projection de SparDA apprise pour anticiper une sélection utile au layer suivant.
- **Baseline** : Configuration de référence précise à laquelle un résultat est comparé.
- **Hit compatible** : Réemploi d’un état retrouvé et valide pour la demande, le modèle et la configuration concernés.

## Registre des sources

- [SparDA — Sparse Decoupled Attention, v2](https://arxiv.org/abs/2606.04511v2) — 24 novembre 2026. Forecast, adaptation apprise et résultats conditionnés à leurs baselines ; pas un benchmark local.
- [NVlabs — SparDA, code public](https://github.com/NVlabs/SparDA) — Dépôt consulté le 4 décembre 2026. Implémentation et conditions pour reproduire les configurations publiques.
- [Dao-AILab — FlashAttention](https://github.com/Dao-AILab/flash-attention) — Documentation consultée le 4 décembre 2026. Famille d’implémentations d’attention exacte ; ne pas confondre avec une sélection sparse ni promettre une égalité bit à bit générale.
- [NVIDIA — Dynamo, documentation versionnée 1.7.0](https://docs.nvidia.com/dynamo/v1.7.0/) — Version de documentation 1.7.0 consultée le 4 décembre 2026, sans affirmation de dernière version installée. Coordination du serving, moteurs et cache ; les connecteurs et versions restent à fixer pour un essai.
- [Scality — Shared KV cache for AI inference](https://www.solved.scality.com/shared-kv-cache-ai-inference/) — Article du 8 octobre 2026, consulté le 4 décembre. 166 ms TTFT, contexte 14K et laboratoire annoncé avec 8 GPU et 5 serveurs de stockage : résultat fournisseur, pas garantie de service complet.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
