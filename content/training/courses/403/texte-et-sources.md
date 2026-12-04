# 403 — Veille : Colibri et l’inférence de grands modèles hors GPU

Un modèle à experts dépasse la mémoire rapide. Suivons les chargements, les caches et le temps d’attente, puis un essai local archivé, pour savoir ce qui devient possible et ce qui reste trop lent.

## Objectif

Évaluer chargement d’experts, matériel requis et délai acceptable à partir des essais disponibles.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Le fichier est plus gros que la mémoire

Un modèle trop grand peut fonctionner en gardant une partie des experts hors de la mémoire rapide. Cela déplace le problème vers le **transport**, le **cache** et l’**attente**. Exemple de départ inventé : 8 Go nécessaires et un chemin à 4 Go/s.

### Narration

Votre équipe a trouvé un modèle à experts intéressant pour un service privé. Un problème apparaît avant même le premier essai : les fichiers de poids dépassent largement la mémoire rapide disponible. Une proposition arrive alors : conserver une partie des experts sur le disque et charger ceux qui sont nécessaires au moment du calcul. Colibri explore notamment cette organisation.

Nous savons déjà calculer un budget mémoire et lire un modèle à boucles. La question change ici. Nous ne réduisons pas forcément le nombre de paramètres uniques. Nous cherchons à faire fonctionner un modèle dont tous les poids ne restent pas ensemble dans la mémoire la plus rapide. Le gain de capacité peut donc s’accompagner d’un coût de transport important.

Nous suivrons une demande jusqu’à la réponse, en regardant les experts choisis, leur présence en mémoire et les lectures nécessaires. Puis nous examinerons un essai local archivé. Ce compte rendu apporte des chiffres concrets, mais nous garderons séparés ce qui a été exécuté, ce que compte le logiciel et ce que notre propre calcul d’exercice suppose.

Le fil de la leçon tient dans une distinction : démarrer un modèle ne suffit pas à rendre un service utile. Un traitement différé peut accepter une attente qu’une conversation ne supporte pas. Un agent qui appelle le modèle plusieurs fois peut multiplier cette attente. Nous devons donc suivre le travail complet, pas seulement la possibilité de produire un token.

Notre premier dessin utilise huit gigaoctets d’experts nécessaires à une étape fictive et un chemin de lecture de quatre gigaoctets par seconde. Ces nombres sont choisis pour comprendre les limites ; ils ne décrivent ni une configuration Colibri universelle ni une mesure de votre SSD. Ils nous permettront de reconnaître les situations où une promesse de vitesse devient impossible.

À la fin, nous saurons préparer un essai limité, lire ses compteurs et décider quels usages méritent de continuer. Nous verrons aussi pourquoi une amélioration future reste possible sans que l’on puisse annoncer une date à laquelle un grand modèle déporté deviendra agréable sur n’importe quel ordinateur.

### Sources

- [Colibri — dépôt public](https://github.com/JustVugg/colibri) — Documentation consultée le 4 décembre 2026. Hiérarchie des experts et moteurs pris en charge ; ne pas assimiler toutes les machines et versions.

## 02 — Les experts sont choisis pendant le calcul

Dans le dessin, le routeur choisit **A et C parmi quatre experts**. C’est une illustration, pas une architecture commerciale. Distinguer les **paramètres totaux**, les **paramètres activés**, le **placement** des poids et une **modification du routage**.

### Narration

Un modèle Mixture of Experts, souvent abrégé MoE, n’exécute pas tous ses experts de la même façon à chaque étape. Un mécanisme de routage choisit des experts pour traiter une représentation. Ce choix se répète au fil des layers et des tokens, selon l’architecture. Il ne faut pas l’imaginer comme le choix d’un seul spécialiste pour toute une conversation.

Sur notre dessin, un layer possède quatre experts possibles. Le routeur en choisit deux pour la représentation courante. Nous donnons les lettres A et C aux experts choisis, uniquement pour suivre le trajet. Leurs calculs contribuent au résultat de l’étape selon les règles du modèle. Le layer suivant peut avoir ses propres experts et ses propres choix.

Deux comptes deviennent importants. Le nombre total de paramètres décrit notamment les poids qu’il faut conserver quelque part. Le nombre de paramètres activés décrit une partie du travail effectué pour une étape. Un modèle peut donc avoir beaucoup de poids au total tout en n’en utilisant qu’une partie pour un token donné. Les paramètres non activés à cette étape ne disparaissent pas des fichiers.

Cette propriété ouvre la possibilité de déplacer les experts selon les besoins. Si A et C sont déjà proches du calcul, l’étape peut les utiliser rapidement. Si C est seulement sur le disque, il faut le rendre disponible avant d’exécuter son calcul. Le routeur est le même dans le dessin ; c’est le placement des poids qui change.

Nous devons distinguer ce placement et une modification du routage. Garder les mêmes experts mais les charger plus tard vise à préserver le calcul du modèle, avec les limites numériques du backend. Choisir volontairement moins d’experts ou d’autres experts peut changer ce calcul. Une baisse du volume lu ne prouve alors plus à elle seule une exécution équivalente.

Nous avons maintenant les éléments du trajet : une représentation, un choix d’experts, leur emplacement et un calcul qui les attend. Ouvrons les niveaux de stockage pour comprendre quels déplacements peuvent se produire entre deux tokens, et pourquoi ils ne coûtent pas tous la même chose.

### Sources

- [Colibri — dépôt public](https://github.com/JustVugg/colibri) — Documentation consultée le 4 décembre 2026. Hiérarchie des experts et moteurs pris en charge ; ne pas assimiler toutes les machines et versions.
- [Colibri — réglages et politiques de ressources](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/tuning.md) — Documentation consultée le 4 décembre 2026. Placement, cache, prefetch et options explicitement avec perte. Les chiffres de performances du dépôt ne sont pas repris comme mesures locales.

## 03 — Trois emplacements, plusieurs chemins

GPU discret : poids chauds en mémoire GPU, autres poids en RAM ou sur stockage. Mémoire unifiée : certains chemins changent, mais le stockage reste distinct et la bande passante limitée. Relever les autres consommateurs de mémoire.

### Narration

Dans une machine avec un GPU discret, les experts les plus utilisés peuvent rester dans sa mémoire. D’autres peuvent rester dans la RAM du serveur. Les moins présents en mémoire doivent être lus depuis le stockage. La documentation de Colibri présente cette hiérarchie avec des experts chauds, tièdes et froids. Ces mots parlent de leur placement et de leur fréquence d’usage, pas d’une température physique.

Suivons l’expert C de notre dessin. S’il est déjà dans la mémoire du GPU, son utilisation n’exige pas le même transfert que s’il reste en RAM. S’il est sur le SSD, un autre chemin entre d’abord en jeu. Le budget doit identifier chaque chemin réellement traversé, avec son débit et les possibilités de recouvrement.

Sur une machine à mémoire unifiée, le CPU et le GPU peuvent accéder à des ressources physiques partagées selon les mécanismes de la plateforme. Cela change le trajet et peut éviter certaines copies propres à une carte discrète. Cela ne transforme pas le stockage en mémoire rapide et ne donne pas une bande passante infinie à tous les accès.

Le nombre affiché dans les réglages doit également rester compatible avec les autres usages de la machine. Le système d’exploitation, les buffers et les autres programmes occupent de la mémoire. Une limite choisie trop près du total peut provoquer une pression mémoire ou du swap, et ajouter encore des accès au stockage. Nous relevons donc l’état de la machine pendant l’essai.

Le placement est enfin dynamique. Un expert rarement utilisé peut devenir fréquent sur un autre type de demande. Une organisation efficace pour du code peut se comporter autrement sur un document ou une langue différente. Nous ne pouvons pas déduire le comportement de tout le service d’une seule conversation qui réutilise toujours le même chemin.

Notre graphique garde donc les trois emplacements et les flèches entre eux. Pour chaque expert demandé, nous voulons savoir où il se trouvait et ce qu’il a fallu transférer. Cette observation prépare un calcul très simple qui donne déjà une limite à la vitesse espérée.

### Sources

- [Colibri — dépôt public](https://github.com/JustVugg/colibri) — Documentation consultée le 4 décembre 2026. Hiérarchie des experts et moteurs pris en charge ; ne pas assimiler toutes les machines et versions.
- [Colibri — backend Metal expérimental](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/metal.md) — Documentation consultée le 4 décembre 2026. Chemins prefill/decode, mémoire unifiée et différences d’accumulation ; pas de garantie générale bit à bit.

## 04 — Calculer une borne de transport

Borne inventée : **8 Go ÷ 4 Go/s = 2 s/token**, au mieux 0,5 token/s pour ce chemin. Si 6 Go sont déjà disponibles et 2 Go doivent être lus : **0,5 s/token** pour cette lecture. Le volume doit vraiment traverser le chemin retenu.

### Narration

Reprenons les nombres inventés du début. Si chaque token exige de lire huit gigaoctets sur un chemin limité à quatre gigaoctets par seconde, le transport demande au moins deux secondes par token. Cette borne suppose que les huit gigaoctets doivent réellement traverser ce chemin pour chaque token et que le débit utile ne dépasse pas la valeur retenue.

Deux secondes par token correspondent au mieux à un demi-token par seconde pour ce chemin. Nous n’avons ajouté ni les calculs, ni les autres accès, ni la préparation de la réponse. Le temps réel peut être plus long. Nous avons seulement identifié une promesse qui serait incompatible avec ces hypothèses de volume et de débit.

Cette borne ne dit pas que tous les systèmes Colibri fonctionnent à cette vitesse. Un cache peut éviter des lectures, le volume d’experts peut être différent et la machine peut disposer d’autres débits. C’est pourquoi nous écrivons les hypothèses à côté du calcul. Nous pouvons ensuite remplacer les nombres de dessin par des valeurs correctement mesurées.

Imaginons maintenant que six des huit gigaoctets nécessaires soient déjà dans la mémoire utilisable pour notre calcul. Il ne reste que deux gigaoctets à lire depuis le stockage. Sur le même chemin à quatre gigaoctets par seconde, la borne de cette lecture devient une demi-seconde par token. Le cache a changé le volume qui traverse le chemin ; il n’a pas rendu le SSD quatre fois plus rapide.

Il faut encore vérifier que ces six gigaoctets résidents sont bien les bons et que leur accès ne crée pas un autre facteur limitant. Un modèle compte de nombreux layers et des choix qui peuvent varier. Un taux de présence observé sur quelques tokens ne garantit pas la même situation sur toute une tâche ou pour plusieurs utilisateurs.

Nous pouvons maintenant lire un chiffre de vitesse avec une question utile : quelle quantité de données l’exécution a-t-elle réellement déplacée, et par quel chemin ? Cette question nous évitera de confondre le volume de lecture demandé par le logiciel et les octets lus sur le SSD. Ces deux nombres peuvent être différents.

### Sources

- [Colibri — dépôt public](https://github.com/JustVugg/colibri) — Documentation consultée le 4 décembre 2026. Hiérarchie des experts et moteurs pris en charge ; ne pas assimiler toutes les machines et versions.

## 05 — Distinguer les caches et leurs compteurs

Un compteur de lectures du moteur ne mesure pas directement les octets physiques lus sur SSD. Distinguer cache d’experts, cache système et KV cache. Une mesure d’énergie ou d’usure demande des observations supplémentaires.

### Narration

Le mot cache recouvre ici plusieurs objets. Un cache d’experts garde des poids pour éviter de les relire. Le cache du système de fichiers peut servir une lecture depuis la RAM alors que le programme l’a demandée sur un fichier. Le KV cache, lui, conserve des états de contexte. Les trois peuvent influencer l’exécution, mais ils ne stockent pas les mêmes données.

Prenons une lecture de fichier satisfaite par le cache du système. Le moteur peut compter un volume de poids demandé, tandis que le disque n’a pas fourni ce même volume à cet instant. Si nous transformons directement le compteur logiciel en volume physique lu sur le SSD, nous risquons de surestimer les entrées-sorties matérielles.

L’inverse mérite aussi d’être observé : une machine sous pression mémoire peut perdre des pages utiles et devoir les relire. Les autres applications peuvent modifier la situation entre deux essais. C’est pourquoi nous distinguons un démarrage à froid, un essai réchauffé et un trafic plus varié. Chaque situation doit être nommée dans le résultat.

Nous relevons les compteurs disponibles sans leur inventer une signification. Les octets demandés au moteur, les octets lus par le système et le débit du périphérique peuvent décrire des niveaux différents. Une mesure d’usure du SSD ou d’énergie demanderait encore d’autres données. Un compteur de lecture ne fournit pas ces mesures à lui seul.

Pour le service, nous conservons aussi la mémoire maximale et les défauts de page ou indicateurs équivalents lorsque l’environnement les expose. Nous cherchons une relation entre l’attente, les choix d’experts et les déplacements. Un total d’octets en fin de tâche peut cacher de longues pointes d’attente au milieu de la génération.

Cette lecture des compteurs n’est pas un obstacle à l’expérimentation. Elle permet au contraire d’améliorer une configuration sans attribuer un gain au mauvais mécanisme. Nous pouvons maintenant examiner une optimisation qui agit sur le moment où les lectures ont lieu : les préparer avant que le calcul ne les réclame.

### Sources

- [Colibri — réglages et politiques de ressources](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/tuning.md) — Documentation consultée le 4 décembre 2026. Placement, cache, prefetch et options explicitement avec perte. Les chiffres de performances du dépôt ne sont pas repris comme mesures locales.
- [HAAL — Un gros modèle sur un Mac de 48 Gio](../../../colibri-glm-on-a-mac/index.html) — Date d’exécution non renseignée ; archive déjà examinée le 1er décembre 2026. Essai précis déjà décrit dans cette bibliothèque ; date exacte du run inconnue, aucune nouvelle exécution.

## 06 — Préparer une lecture avant son utilisation

Exercice : calcul 400 ms et transfert 500 ms. Sans recouvrement : **900 ms**. Avec recouvrement idéal autorisé : au moins **500 ms**. Le prefetch ne supprime pas le volume ni le coût d’une mauvaise prédiction.

### Narration

Le prefetch consiste à commencer un transfert avant le moment où ses données deviennent indispensables. Si un expert peut être préparé pendant qu’une autre étape calcule, une partie de l’attente peut disparaître du chemin critique. Mais le bénéfice dépend de ce qui peut être prévu assez tôt et de la capacité disponible pour garder les données préparées.

Prenons deux durées inventées : quatre cents millisecondes de calcul utile et cinq cents millisecondes de transfert nécessaire. Si les deux se suivent sans recouvrement, elles occupent neuf cents millisecondes. Si elles peuvent réellement se dérouler ensemble et commencer au même moment, cette partie du chemin demande au moins cinq cents millisecondes. Le plus long des deux travaux fixe alors la borne.

Le mot réellement compte. Un transfert qui dépend d’un résultat encore inconnu ne peut pas commencer simplement parce que le dessin a deux lignes parallèles. Une prédiction peut préparer les mauvais experts. Le moteur doit alors charger les bons, utiliser de la mémoire temporaire et parfois lire des données qui ne serviront pas. Nous devons compter les erreurs de préparation et leurs conséquences.

Le recouvrement ne supprime pas non plus la quantité totale de données. Si le SSD est déjà saturé, préparer plus tôt peut déplacer l’attente plutôt que l’éliminer. Si plusieurs demandes préparent chacune beaucoup d’experts, elles peuvent se gêner sur la mémoire ou le même chemin de lecture. L’essai doit inclure la concurrence prévue.

Les choix de placement, de réutilisation et de prefetch forment donc un ensemble. Un cache garde les données utiles. Une politique de placement choisit ce qui reste proche. Une préparation tente de fournir le reste à temps. Nous cherchons le résultat commun de ces mécanismes sur notre trafic, plutôt qu’une addition des meilleurs gains mesurés séparément.

Cette approche explique pourquoi les progrès restent possibles : un moteur peut mieux organiser un travail existant. Elle explique aussi pourquoi nous ne pouvons pas en déduire un calendrier universel. Le volume à déplacer, le comportement du modèle et la machine restent déterminants. Regardons maintenant les différences entre chemins d’exécution concrets.

### Sources

- [Colibri — réglages et politiques de ressources](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/tuning.md) — Documentation consultée le 4 décembre 2026. Placement, cache, prefetch et options explicitement avec perte. Les chiffres de performances du dépôt ne sont pas repris comme mesures locales.

## 07 — Le backend change l’exécution

Noter le backend, les opérations réellement accélérées et les options. Mesurer séparément le prefill et le decode. Une égalité bit à bit, une tolérance numérique sur un kernel et une qualité de tâche sont trois critères différents.

### Narration

Une même commande générale peut cacher des chemins CPU et GPU différents. Le code disponible, les opérations prises en charge et les formats de poids déterminent ce qui part effectivement sur le GPU. Nous vérifions donc le backend compilé et activé, ainsi que les étapes qui continuent à s’exécuter ailleurs.

La documentation Metal de Colibri présente un backend expérimental pour Apple Silicon. Elle distingue notamment des opérations de decode et de prefill. Pour notre équipe, cela signifie qu’une mention de support Metal ne doit pas être lue comme une garantie que toute l’inférence, pour tous les modèles et tous les contextes, utilise exactement le même chemin accéléré.

Le prefill peut demander de grandes opérations sur l’entrée. Le decode suit ensuite un autre rythme. Une amélioration d’un seul de ces chemins peut changer le délai initial sans changer autant le rythme de sortie, ou l’inverse. Nous gardons donc les mesures séparées avant de regarder le temps complet d’une tâche.

Les calculs en virgule flottante ajoutent une autre différence. Changer l’ordre d’accumulation peut modifier légèrement un résultat numérique. Lorsque plusieurs tokens ont des scores très proches, cela peut suffire à changer le token choisi. La documentation Metal décrit ce type de limite. Nous ne promettons donc pas une identité générale bit à bit entre tous les chemins.

Cela ne veut pas dire que toute différence numérique rend le modèle inutilisable. Nous devons distinguer une égalité exacte, une tolérance numérique sur une opération et la qualité du résultat de bout en bout. Les tests de kernels, les comparaisons de sorties et les tâches utiles répondent à des questions différentes.

Notre fiche d’essai note donc la version du moteur, le backend, le checkpoint, le format des poids et les options activées. Cette précision rend les résultats comparables. Elle nous permet aussi de lire correctement l’essai local archivé que nous allons ouvrir : un résultat sur une combinaison précise, et pas une propriété de toutes les machines locales.

### Sources

- [Colibri — backend Metal expérimental](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/metal.md) — Documentation consultée le 4 décembre 2026. Chemins prefill/decode, mémoire unifiée et différences d’accumulation ; pas de garantie générale bit à bit.

## 08 — Ouvrir le compte rendu du Mac

Archive, sans nouvelle exécution : Mac M5 Pro **48 Gio**, Colibri **2.2.0**, build Metal ; poids **194,73 Go**. Run court **48 tokens / 40,4 s ≈ 1,19 token/s**. Compteur logiciel **≈ 4,29 Go/token** ; ce n’est pas une lecture physique mesurée. Tâche article + figure : **4 292,4 s ≈ 71,5 min**, environ 276 mots visibles.

### Narration

L’archive locale décrit Colibri en version deux point deux point zéro, avec un build Metal, sur un Mac M cinq Pro disposant de quarante-huit gibioctets de mémoire unifiée.

Les fragments de poids du modèle GLM cinq point trois Flash totalisent environ cent quatre-vingt-quinze gigaoctets sur disque. Le volume exact figure dans le compte rendu. La date exacte de l’essai n’est pas renseignée dans le compte rendu.

Ces tailles montrent pourquoi le placement est nécessaire dans cette configuration. Les quarante-huit gibioctets représentent environ cinquante et un virgule cinq gigaoctets décimaux pour toute la mémoire physique, avant les besoins du système et des programmes. Les fichiers de poids dépassent largement ce volume. La possibilité d’exécuter le modèle ne signifie donc pas que tous ses poids sont chargés ensemble dans cette mémoire.

Un essai court indique quarante-huit tokens générés en quarante virgule quatre secondes, soit environ un virgule dix-neuf token par seconde. Le rapport donne aussi un chargement de quatorze virgule cinq secondes et un prétraitement de huit virgule deux secondes pour dix tokens d’entrée. Nous conservons ces indications avec leurs libellés, sans supposer que tous leurs intervalles peuvent être additionnés.

Le compteur logiciel d’experts lus atteint environ deux cent six milliards d’octets pour ce run court. Divisé par quarante-huit tokens, il représente environ quatre virgule vingt-neuf gigaoctets demandés par token. Ce n’est pas une mesure directe de lectures physiques du SSD : une partie peut être servie par le cache du système.

Une autre tâche, rédiger un article français avec une figure, s’est terminée en environ soixante et onze minutes et demie. L’article visible restait court, autour de deux cent soixante-seize mots. L’exécution a donc abouti, mais son délai ne justifie pas une promesse de travail interactif fluide sur cette configuration.

Nous gardons ensemble ces deux conclusions. La faisabilité est réelle dans l’archive. La réactivité attendue pour un usage courant n’est pas démontrée par cet essai. Nous ne transformons pas non plus ce cas en verdict sur tous les modèles locaux, tous les matériels ou toutes les versions futures du moteur.

### Sources

- [Colibri v2.2.0 — GLM-5.3-Flash](https://github.com/JustVugg/colibri/blob/v2.2.0/docs/glm53-flash.md) — Version 2.2.0, consultée le 4 décembre 2026. Recette correspondant à la famille examinée ; les mesures du Mac proviennent de l’archive distincte.
- [HAAL — Un gros modèle sur un Mac de 48 Gio](../../../colibri-glm-on-a-mac/index.html) — Date d’exécution non renseignée ; archive déjà examinée le 1er décembre 2026. Essai précis déjà décrit dans cette bibliothèque ; date exacte du run inconnue, aucune nouvelle exécution.

## 09 — Réduire les lectures sans changer la question

Un placement différent vise les mêmes calculs. Des options modifiant les experts ou leur sélection peuvent être **avec perte**. Comparer à nouveau la qualité et conserver les options exactes, au lieu de présenter tout gain comme strictement équivalent.

### Narration

L’équipe veut maintenant accélérer le même essai. Avant de modifier un réglage, nous demandons ce qu’il change. Augmenter la mémoire accordée au cache d’experts vise le placement. Modifier le nombre d’experts retenus ou la règle de sélection peut modifier le calcul du modèle. Le résultat plus rapide ne répond alors plus nécessairement à la même comparaison.

La documentation de réglage de Colibri signale explicitement des options avec perte. Nous conservons cet avertissement dans la fiche d’essai. Il n’interdit pas toute expérimentation ; il demande de mesurer à nouveau la qualité et de ne pas présenter le gain de vitesse comme une exécution strictement équivalente sans autre vérification.

La quantification pose une question proche mais distincte. Un format de poids plus compact peut réduire le stockage et les transferts. Il faut connaître la recette, les parties réellement quantifiées et les opérations prises en charge. La taille d’un ensemble de fichiers doit être mesurée ; une étiquette générale comme quatre bits ne décrit pas toujours tous les octets du conteneur.

Nous changeons une chose à la fois lorsque nous voulons expliquer le gain. Première étape : même modèle et même calcul, mais placement différent. Deuxième étape éventuelle : autre format ou routage modifié, avec une nouvelle comparaison de qualité. Si nous modifions tout à la fois, nous pouvons choisir un résultat pratique, mais nous perdons la capacité d’attribuer l’amélioration à un mécanisme précis.

Pour chaque variante, nous conservons les entrées, la sortie, le temps complet, les mesures de mémoire et les compteurs disponibles. Nous vérifions aussi les erreurs, les répétitions et le respect du format demandé. Une réponse rapide mais incomplète peut demander plus de reprises et annuler l’intérêt de la première accélération.

Nous pouvons alors dire quelque chose de concret : telle configuration termine telle tâche avec tel délai et tel niveau de résultat. Cette formulation vaut mieux qu’une promesse générale de grand modèle sur petit ordinateur. Elle prépare la dernière décision : quel usage mérite réellement cette organisation aujourd’hui ?

### Sources

- [Colibri — réglages et politiques de ressources](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/tuning.md) — Documentation consultée le 4 décembre 2026. Placement, cache, prefetch et options explicitement avec perte. Les chiffres de performances du dépôt ne sont pas repris comme mesures locales.
- [Colibri — backend Metal expérimental](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/metal.md) — Documentation consultée le 4 décembre 2026. Chemins prefill/decode, mémoire unifiée et différences d’accumulation ; pas de garantie générale bit à bit.

## 10 — Choisir un usage et une limite d’essai

Exercice : 6 Go nécessaires, 4 Go présents, lecture à 2 Go/s → **au moins 1 seconde** pour les 2 Go froids. Choisir d’abord l’usage, le délai acceptable et les limites du pilote. Aucun horizon universel de fluidité ne découle de cet essai.

### Narration

Nous séparons trois usages possibles. Une exploration individuelle peut accepter une attente importante pour comprendre un modèle. Un traitement différé peut accepter plusieurs minutes si le résultat attendu apporte une vraie valeur. Une interaction quotidienne ou une boucle d’agent impose généralement d’autres délais. Le même résultat technique ne justifie donc pas les trois usages à la fois.

Pour le pilote, nous choisissons une tâche, un délai maximal et une limite de ressources avant de lancer un très grand téléchargement. Nous vérifions l’espace disque, les besoins de mémoire et la possibilité d’arrêter proprement. Nous conservons une petite configuration de référence qui sait déjà réaliser une partie du travail utile. Le but est de comparer un service, pas seulement de démarrer le plus grand fichier possible.

L’exercice facultatif change les nombres. Une étape doit obtenir six gigaoctets d’experts. Quatre sont déjà disponibles en mémoire et deux doivent être lus sur un chemin qui fournit deux gigaoctets par seconde. La lecture impose au moins une seconde pour cette étape. Si le calcul demande aussi trois dixièmes de seconde, le temps total dépendra de ce qui peut vraiment se recouvrir.

Expliquez ensuite quels compteurs permettraient de vérifier cette hypothèse. Il faut notamment savoir si les deux gigaoctets proviennent réellement du périphérique ou d’un cache mémoire. Un chiffre de volume demandé ne suffit pas. Vérifiez enfin si une option a changé les experts choisis, car cela changerait aussi la comparaison de qualité.

Notre conclusion est une opportunité encadrée par les usages. Déplacer les experts ouvre des exécutions qui ne tiendraient pas entièrement dans la mémoire rapide disponible. Le transport des données peut cependant rester trop coûteux pour une réponse quotidienne agréable. Des progrès sont possibles, mais cet essai ne fournit ni calendrier certain ni garantie générale de réactivité future.

La formation suivante examinera une autre manière de réduire les échanges : choisir et préparer des états d’attention plutôt que déplacer des poids d’experts. Nous garderons la même discipline : nommer l’objet déplacé, calculer une borne, vérifier la qualité et regarder le travail complet. C’est ainsi que les recherches deviennent comparables pour une équipe qui doit réellement exploiter un service.

### Sources

- [HAAL — Un gros modèle sur un Mac de 48 Gio](../../../colibri-glm-on-a-mac/index.html) — Date d’exécution non renseignée ; archive déjà examinée le 1er décembre 2026. Essai précis déjà décrit dans cette bibliothèque ; date exacte du run inconnue, aucune nouvelle exécution.
- [Colibri — réglages et politiques de ressources](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/tuning.md) — Documentation consultée le 4 décembre 2026. Placement, cache, prefetch et options explicitement avec perte. Les chiffres de performances du dépôt ne sont pas repris comme mesures locales.

## Exercices facultatifs

### Une étape doit lire réellement 3 Go sur un chemin limité à 1,5 Go/s. Quelle borne pour ce transport ?

2 secondes, avant d’autres coûts.

3 ÷ 1,5 = 2 secondes pour ce chemin seul, sous les hypothèses données.

### Le moteur compte 200 Go de lectures d’experts. Que sait-on de l’usure physique du SSD ?

Rien de précis à partir de ce compteur seul ; le cache système peut servir certaines lectures.

Il faut identifier le niveau du compteur et mesurer le périphérique pour cette question.

### Une option choisit moins d’experts et accélère la réponse. Quelle conclusion est correcte ?

Le calcul a pu changer ; il faut mesurer la qualité et conserver le réglage.

Une accélération avec un autre calcul doit être présentée comme telle.

### Une archive montre qu’un article a été produit en 71,5 minutes sur une machine. Que démontre-t-elle ?

La faisabilité sur cette combinaison, sans démontrer un service interactif fluide.

La portée est le cas archivé. Le niveau de service, les autres machines et l’énergie demandent des mesures distinctes.

## Glossaire

- **MoE** : Mixture of Experts : architecture qui route certaines représentations vers une partie de ses experts.
- **Expert chaud / tiède / froid** : Désignation de placement et de réutilisation des poids : mémoire GPU, RAM, stockage selon la plateforme.
- **Prefetch** : Préparation d’un transfert avant le moment où ses données deviennent indispensables.
- **Backend** : Chemin d’implémentation qui exécute les opérations sur une plateforme donnée.

## Registre des sources

- [Colibri — dépôt public](https://github.com/JustVugg/colibri) — Documentation consultée le 4 décembre 2026. Hiérarchie des experts et moteurs pris en charge ; ne pas assimiler toutes les machines et versions.
- [Colibri — backend Metal expérimental](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/metal.md) — Documentation consultée le 4 décembre 2026. Chemins prefill/decode, mémoire unifiée et différences d’accumulation ; pas de garantie générale bit à bit.
- [Colibri — réglages et politiques de ressources](https://raw.githubusercontent.com/JustVugg/colibri/main/docs/tuning.md) — Documentation consultée le 4 décembre 2026. Placement, cache, prefetch et options explicitement avec perte. Les chiffres de performances du dépôt ne sont pas repris comme mesures locales.
- [Colibri v2.2.0 — GLM-5.3-Flash](https://github.com/JustVugg/colibri/blob/v2.2.0/docs/glm53-flash.md) — Version 2.2.0, consultée le 4 décembre 2026. Recette correspondant à la famille examinée ; les mesures du Mac proviennent de l’archive distincte.
- [HAAL — Un gros modèle sur un Mac de 48 Gio](../../../colibri-glm-on-a-mac/index.html) — Date d’exécution non renseignée ; archive déjà examinée le 1er décembre 2026. Essai précis déjà décrit dans cette bibliothèque ; date exacte du run inconnue, aucune nouvelle exécution.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
