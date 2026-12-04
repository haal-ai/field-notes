# 106 — Reconnaître un résultat utile et ses limites

Un changement peut être rapide et rester inutilisable. Nous comparons les résultats, le travail humain, le délai et le coût pour décider quoi garder, corriger ou tester davantage.

## Objectif

Évaluer une petite tâche assistée par IA avec des critères explicites et des mesures que l’on peut expliquer.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Partir du résultat que quelqu’un peut utiliser

Notre résultat utile est une modification prête à être relue : règle respectée, comportements conservés, tests exécutés et diff disponible.

Le nombre de messages ou la longueur de la réponse ne mesure pas ce résultat.

### Narration

L’agent annonce que le travail est terminé. Le code est lisible et le message final rassurant. Pouvez-vous accepter le résultat ? Reprenons notre modification de bout en bout pour choisir les vérifications qui répondent vraiment au besoin.

Nous avons terminé une petite modification. La question change maintenant : est-ce que cette façon de travailler nous aide vraiment ? Pour y répondre, il faut d’abord nommer ce que nous voulons obtenir. Une réponse rapide ne suffit pas si quelqu’un doit ensuite tout reprendre.

Dans notre laboratoire, le résultat utile est une modification prête à être relue. La quantité négative est refusée, zéro reste accepté, les tests sont exécutés et le diff montre les fichiers changés. Ce résultat est plus précis que demander si l’agent a bien travaillé. Une autre tâche demanderait d’autres preuves.

Le résultat est distinct de l’activité. Vingt messages, trois plans et une réponse bien présentée peuvent accompagner un travail utile, mais ces nombres ne disent pas si la fonction respecte la règle. À l’inverse, une conversation courte peut suffire si les fichiers et les contrôles sont corrects.

Il faut aussi préciser qui utilisera le travail. Ici, une personne va relire le changement avant son intégration. Elle doit retrouver le besoin, le code et les résultats des tests. Pour une analyse documentaire, le destinataire aurait plutôt besoin de sources, d’une réponse aux questions posées et d’une séparation claire entre faits et hypothèses.

Cette définition nous donne une unité simple : une tâche acceptée selon les critères prévus. Elle ne signifie pas que le changement est déjà en production. Elle signifie que l’étape définie est terminée et que les preuves attendues sont présentes. Nous pourrons alors compter les tâches acceptées au lieu de compter seulement les réponses générées.

La suite va comparer plusieurs aspects de ce résultat. Certains exemples viennent des tests réellement exécutés dans la 105. Les durées et les coûts seront des situations inventées, annoncées comme telles. Ils servent à apprendre à calculer et à poser les bonnes questions, sans prétendre mesurer un fournisseur ou une équipe.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 02 — Comparer deux essais sur la même tâche

Gardons le même brief, le même état initial et les mêmes critères pour comparer deux essais. Notons ce qui change : modèle, outil, configuration ou accompagnement humain.

Si plusieurs éléments changent ensemble, le résultat concerne l’ensemble de la configuration.

### Narration

Pour comparer deux façons de travailler, il faut leur poser un problème comparable. Sinon, nous risquons d’attribuer à un outil la différence entre une tâche facile et une tâche difficile. Reprenons donc le même brief et le même code de départ.

Nous conservons les critères avant de commencer. Dans le laboratoire, cela veut dire refuser les quantités négatives, accepter zéro et garder les comportements existants. Nous ne changeons pas la règle après avoir vu les réponses pour avantager l’une des propositions. Si le besoin était mal défini, nous le corrigeons puis nous recommençons la comparaison.

Notons ce qui change entre les essais. Cela peut être le modèle, le moteur d’agent, les outils accessibles ou les consignes. Un modèle testé sans fichiers et un autre testé avec les tests, le brief et une commande d’exécution ne reçoivent pas les mêmes moyens. La comparaison porte alors sur deux configurations de travail, pas seulement sur les modèles.

L’aide humaine compte aussi. Une personne peut donner un indice, corriger un chemin ou demander une nouvelle tentative. Ces interventions peuvent être parfaitement utiles. Il faut simplement les compter et les décrire, car une proposition obtenue immédiatement n’a pas demandé le même effort qu’une proposition réparée à plusieurs reprises.

Conservons enfin la date et les versions connues. Un nom commercial peut rester identique alors que le modèle ou le service évolue. Un résultat obtenu aujourd’hui constitue un point de comparaison pour notre configuration d’aujourd’hui. Il faudra le vérifier à nouveau après un changement important, surtout si les tâches sont sensibles.

Cette discipline peut rester légère : un brief, une copie de départ et une fiche par essai suffisent pour notre exercice. Nous n’avons pas besoin de construire un grand outil de benchmark. Nous avons besoin d’éviter les comparaisons trompeuses. Il reste maintenant à choisir des cas qui représentent vraiment le travail à réaliser.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 03 — Choisir quelques cas qui apprennent quelque chose

Notre suite comporte un cas ordinaire, une entrée vide, zéro, la conservation de l’entrée et deux cas négatifs.

Ces cas couvrent des comportements nommés. Six réussites ne décrivent ni toutes les entrées possibles, ni toute l’application.

### Narration

Une comparaison dépend beaucoup des cas choisis. Si tous les exemples se ressemblent, nous pouvons obtenir un bon score sans avoir appris grand-chose sur les autres situations. Il vaut mieux quelques cas différents et expliqués qu’une longue série dont nous ignorons le sens.

Le laboratoire contient des cas de natures différentes. Le calcul ordinaire vérifie les montants. La commande vide vérifie une situation sans ligne. Zéro se trouve à la frontière de la règle. La conservation de l’entrée contrôle un effet de l’appel. Enfin, les deux quantités négatives vérifient le refus demandé, dont une situation où les montants s’annulent.

Chaque cas répond à une question. Le cas zéro demande si la correction refuse trop de valeurs. Le cas d’annulation demande si le contrôle se trouve sur chaque ligne plutôt que sur le total. Nous savons ainsi pourquoi un exemple est présent et ce qu’un échec permet de comprendre.

Dans votre travail, choisissez des cas réellement rencontrés et quelques cas importants même s’ils sont rares. Pour un résumé de document, cela pourrait être une information absente, deux sources contradictoires ou un tableau dont l’unité change. Il faudra définir la réponse attendue à partir du document, pas d’une préférence pour une formulation.

Gardez aussi des exemples pour la vérification suivante. Si nous réécrivons les consignes uniquement pour réussir les cas déjà regardés, nous pouvons apprendre à contourner ces exemples sans améliorer le comportement général. Un cas proche mais nouveau permet de vérifier si la règle a été comprise au-delà de la réponse déjà connue.

Pour ce premier niveau, nous restons sur une petite suite lisible. Nous ne prétendons pas en déduire un taux de réussite pour toutes les tâches d’ingénierie. Nous pouvons dire quels comportements elle couvre et quels écarts elle révèle. Regardons justement ce que cache un score identique entre deux propositions.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 04 — Deux scores identiques peuvent cacher deux problèmes

Les deux propositions incorrectes font 5/6. L’une refuse zéro ; l’autre laisse passer une quantité négative quand les montants s’annulent.

Le même pourcentage ne signifie pas le même comportement. Le brief exige ici de corriger les deux défauts.

### Narration

Dans la 105, deux variantes ont obtenu cinq tests réussis sur six. Si nous ne gardons que ce chiffre, elles semblent équivalentes. Pourtant, leurs erreurs ne sont pas les mêmes et leurs conséquences ne se décrivent pas de la même façon.

La première variante refuse zéro. Une ligne autorisée par le brief devient donc une erreur. La seconde variante accepte une quantité négative lorsque le montant positif d’une autre ligne l’annule. Une entrée interdite peut donc passer. Il faut nommer ces deux comportements pour comprendre le résultat.

Le pourcentage arrondi correspond à environ quatre-vingt-trois sur cent dans les deux cas. Mais nous n’acceptons pas une règle métier correcte seulement quatre-vingt-trois fois sur cent. Dans cet exercice, zéro doit rester autorisé et toute quantité négative doit être refusée. Les deux propositions restent à corriger selon les critères fixés.

Dans un vrai projet, certaines erreurs peuvent avoir une conséquence beaucoup plus grave que d’autres. Cette importance dépend du besoin et de l’usage. Nous ne devons donc pas inventer un poids universel pour tous les tests. La personne responsable du comportement doit dire quelles erreurs empêchent l’acceptation et pourquoi.

Un tableau de résultats utile conserve le nom des cas. Il permet de comparer où les solutions réussissent et où elles échouent. Un score global peut ensuite résumer l’ensemble, à condition de ne pas faire disparaître les défauts qui comptent. Il sert à ouvrir l’analyse, pas à éviter de regarder les erreurs.

Nous savons maintenant pourquoi le nombre de réussites ne suffit pas. Encore faut-il pouvoir faire confiance aux contrôles. Un agent peut annoncer que ses tests prouvent sa correction, alors que le test répète simplement son hypothèse. La prochaine étape consiste à examiner d’où vient le résultat attendu et ce que nous avons réellement vérifié.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 05 — Vérifier autrement que par la réponse de l’agent

Le brief fixe la règle ; le test traduit cette règle en contrôle ; l’exécution donne un résultat sur une version du code.

Le journal et le diff complètent la réponse de l’agent. Un test non exécuté reste un contrôle proposé.

### Narration

Un compte rendu convaincant n’est pas encore une preuve d’exécution. Pour savoir ce qui a été fait, nous devons retrouver les éléments extérieurs à la simple affirmation de l’agent : les fichiers, la commande, le résultat et les critères que nous avions fixés.

Le résultat attendu vient du besoin. Dans le laboratoire, zéro doit être accepté parce que le brief le demande. Si nous écrivions un test qui attend une erreur pour zéro, le code incorrect pourrait réussir ce test. Une exécution verte ne corrigerait pas cette erreur de spécification. Il faut donc relire aussi les attentes du test.

L’exécution apporte ensuite un fait plus limité et plus solide. Elle montre ce que cette commande a obtenu sur ces fichiers. Dans notre état corrigé, les six tests réussissent. Le journal donne les noms et le résultat. Cette information se recoupe avec la condition visible dans le diff, qui contrôle la quantité de chaque ligne.

Quand un test n’a pas été exécuté, écrivons simplement non exécuté. Il peut être bien conçu, mais nous ne savons pas encore s’il se lance ni quel résultat il produit. Ne mélangeons pas un échec du comportement et une absence de vérification. Les actions à faire ensuite ne sont pas les mêmes.

Une relecture humaine reste utile pour les points que les tests ne couvrent pas facilement. Par exemple, le changement répond-il au bon besoin et reste-t-il dans le périmètre ? Pour un document, les citations soutiennent-elles réellement les affirmations ? Un autre modèle peut aider à cette relecture, mais son avis ne remplace pas automatiquement les éléments vérifiables.

Nous disposons donc de plusieurs contrôles qui se complètent : attentes issues du besoin, exécution et lecture du changement. Maintenant que la qualité du résultat est définie, nous pouvons mesurer le temps. Il faut y inclure ce que fait la personne, et pas seulement ce que fait la machine.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 06 — Compter le travail humain et le délai complet

Exemple inventé, étapes successives : A = 4 + 2 + 3 + 2 = 11 minutes écoulées, dont 9 minutes de travail humain. B = 4 + 1 + 2 + 6 = 13 minutes, dont 12 humaines.

L’attente de génération est plus courte pour B, mais la correction prend davantage de temps.

### Narration

Prenons deux essais fictifs pour apprendre à compter. Les nombres ne viennent ni d’un fournisseur ni d’une mesure de notre laboratoire. Toutes les étapes sont successives et une seule personne intervient. Nous séparons son travail actif du temps où elle attend la réponse.

L’essai A demande quatre minutes de préparation, deux minutes d’attente, trois minutes de relecture et deux minutes de correction. Le délai complet est donc de onze minutes. Le travail humain actif représente quatre plus trois plus deux, soit neuf minutes. Les deux minutes d’attente ne sont pas comptées comme du travail actif.

L’essai B demande les mêmes quatre minutes de préparation, une minute d’attente, deux minutes de relecture et six minutes de correction. Le délai complet est de treize minutes. Le travail actif représente douze minutes. La machine a répondu plus vite, mais l’ensemble a demandé davantage de temps et de travail humain.

Cet exemple montre pourquoi le temps de génération seul peut tromper. Une réponse presque immédiate mais difficile à corriger peut être moins utile qu’une réponse un peu plus lente et directement exploitable. Il faut comparer les tâches acceptées au même niveau de qualité, sinon nous comparons aussi des résultats différents.

Dans une vraie journée, certaines attentes peuvent se superposer à une autre tâche. Il faut alors noter ce que l’on mesure : délai jusqu’au résultat, temps humain actif ou durée totale de présence. Nous n’additionnons pas deux travaux simultanés comme s’ils s’étaient produits l’un après l’autre. Notre exemple reste volontairement successif pour rendre le calcul lisible.

Vous pouvez relever ces quatre durées sans outil compliqué. Une fiche avec préparation, attente, revue et reprise suffit pour un premier essai. Après plusieurs tâches, elle montrera où l’aide apporte le plus et où elle déplace simplement le travail. Regardons maintenant pourquoi plusieurs durées ne se résument pas toujours bien par une moyenne.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 07 — Regarder les durées que la moyenne cache

Exemple inventé de sept durées : 4, 5, 5, 6, 6, 7 et 30 secondes. Moyenne : 9 s ; médiane : 6 s ; maximum observé : 30 s.

Sept mesures servent ici à comprendre le calcul, pas à annoncer une performance générale ou un percentile fiable.

### Narration

Supposons maintenant que nous mesurions sept durées de réponse. Nous fixons le même début et la même fin pour chaque mesure : l’envoi de la demande et la réception de la réponse complète. Nous ne mélangeons donc pas le premier morceau de texte avec la fin du travail.

Les sept durées inventées sont quatre, cinq, cinq, six, six, sept et trente secondes. Leur somme fait soixante-trois secondes. En divisant par sept, nous obtenons une moyenne de neuf secondes. C’est un calcul correct, mais il ne décrit pas toutes les réponses de cette petite série.

La médiane est six secondes. Les valeurs sont déjà classées et six se trouve à la quatrième position, au milieu des sept. La moitié des positions se trouve avant et l’autre après. La valeur de trente secondes tire la moyenne vers le haut, sans changer de la même manière cette valeur centrale.

Le maximum observé est trente secondes. Il ne prouve pas qu’aucune réponse future ne sera plus lente. Il montre qu’un utilisateur de cette série a attendu bien davantage que les autres. Si notre tâche exige une réponse très rapide, il faut comprendre cette attente, même si la moyenne semble acceptable.

Avec seulement sept valeurs, nous restons prudents sur la généralisation. Nous ne présentons pas ce petit exercice comme une mesure fiable des temps rares d’un service. Nous gardons les durées et leurs conditions pour pouvoir compléter la série. L’objectif est de voir ce qui se cache derrière un seul nombre, pas de donner un classement de moteurs.

Pour votre essai, commencez donc par afficher les durées individuelles ou quelques groupes de durées, puis une moyenne si elle aide. Gardez aussi les erreurs et les délais dépassés. Une mesure qui ne compte que les réponses rapides et réussies pourrait rendre invisible ce que l’utilisateur a réellement subi.

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 08 — Compter les reprises, pas seulement le dernier succès

Exemple inventé : trois tâches acceptées après respectivement 1, 2 et 3 essais. Cela fait 3 tâches acceptées pour 6 essais réalisés.

Le dernier essai de chaque tâche ne décrit pas tout le travail nécessaire pour arriver au résultat.

### Narration

Un agent peut réussir après plusieurs tentatives. C’est souvent utile : nous pouvons donner une précision, relancer un test ou demander de corriger un défaut. Pour évaluer l’effort, il faut garder ces reprises au lieu de montrer seulement la dernière réponse qui a réussi.

Imaginons trois petites tâches acceptées. La première réussit au premier essai. La deuxième demande deux essais. La troisième en demande trois. Nous avons donc trois tâches acceptées après six essais au total. Ces nombres décrivent le parcours complet, à condition de définir ce que nous appelons un essai.

Dans cette fiche, un essai commence avec une demande et se termine quand la proposition est évaluée. Un appel de modèle à l’intérieur de l’agent n’est pas automatiquement un nouvel essai. L’agent peut faire plusieurs appels et plusieurs actions pour produire une proposition. Il faut conserver cette distinction lorsque nous comparons les coûts.

Si nous retenons seulement la dernière réponse de chaque tâche, nous verrons trois réussites sur trois. Si nous demandons combien de tâches ont réussi dès la première proposition, le résultat est une sur trois. Ces deux chiffres répondent à deux questions différentes. Aucun ne devrait être présenté sans expliquer ce qui est compté.

Regardez aussi les tâches abandonnées ou impossibles à vérifier. Elles font partie de l’expérience de travail. Une commande introuvable, un accès refusé ou un test non lancé demande un diagnostic distinct d’une mauvaise réponse au besoin. Cela aide à choisir entre changer la configuration, préciser la demande ou essayer une autre solution.

Nous pouvons maintenant relier effort et résultat. Une solution qui demande plus de reprises consomme potentiellement plus de temps humain et plus de calcul. Mais une reprise peut aussi permettre une tâche qui serait restée impossible autrement. Pour juger l’intérêt économique, il faut rapporter les dépenses à ce qui a réellement été accepté, avec un périmètre clair.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 09 — Rapporter le coût au résultat accepté

Exemple inventé : 12 € de calcul pour 4 tâches acceptées = 3 € par tâche acceptée. Une autre série à 9 € pour 3 tâches acceptées donne également 3 €.

Ce coût de calcul exclut le travail humain, l’abonnement et l’infrastructure. Un coût complet doit les traiter séparément.

### Narration

Le prix d’un appel ou d’un token ne suffit pas à comparer deux façons de terminer une tâche. Un tarif bas peut s’accompagner de nombreuses reprises, tandis qu’un appel plus cher peut produire un résultat acceptable plus directement. Nous devons donc regarder le coût de l’ensemble des essais nécessaires.

Prenons une série fictive qui consomme douze euros de calcul. Quatre tâches sont acceptées au niveau de qualité prévu. Le coût de calcul par tâche acceptée est douze divisé par quatre, soit trois euros. Les appels qui ont conduit à des propositions refusées restent inclus dans les douze euros.

Une deuxième série fictive consomme neuf euros pour trois tâches acceptées. Elle donne aussi trois euros par tâche acceptée. Son total dépensé est plus faible, mais ce seul chiffre ne montre pas une meilleure efficacité. Elle a produit moins de résultats acceptés. Pour comparer davantage, il faudrait regarder les mêmes types de tâches et leurs conditions.

Le périmètre de coût doit rester visible. Nos euros représentent seulement le calcul facturé dans l’exemple. Ils n’incluent ni le temps de la personne ni un éventuel abonnement, ni le matériel, ni l’exploitation d’un service interne. Nous ne devons donc pas les appeler coût complet. Chaque autre poste doit être ajouté avec une méthode expliquée.

Si aucune tâche n’est acceptée, nous ne pouvons pas diviser la dépense par zéro. Nous écrivons le montant dépensé et l’absence de résultat accepté. Cacher cette série parce qu’elle n’a pas de ratio présentable donnerait une image trop favorable de l’essai. Elle peut aussi apprendre pourquoi la configuration ne convient pas encore.

Cette approche permet de décider où poursuivre les tests sans prétendre calculer ici toute la rentabilité d’une entreprise. La carte prévoit des formations de marché et de stratégie pour aller plus loin. Au niveau de notre tâche, il reste encore un délai souvent oublié : le temps passé à attendre dans le processus de l’équipe.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 10 — Le gain peut se perdre dans l’attente de l’équipe

Exemple inventé : 11 minutes de travail successif, puis 2 jours d’attente de revue. Réduire les 11 minutes à 6 minutes ne supprime pas les 2 jours.

Pour améliorer le délai de livraison, il faut observer aussi la revue, les reprises et les décisions qui suivent.

### Narration

Jusqu’ici, nous avons mesuré une tâche réalisée par une personne avec un agent. Dans une équipe, le résultat doit souvent passer par une revue, des contrôles ou une décision de livraison. Le délai de l’ensemble peut donc rester long même si la rédaction du code devient très rapide.

Imaginons onze minutes de travail successif, puis deux jours calendaires d’attente avant la revue. Un meilleur outil réduit la première partie à six minutes. Nous gagnons cinq minutes à cette étape, mais les deux jours d’attente restent présents. Nous n’avons pas réduit le délai de livraison dans la même proportion que le temps de production du changement.

Cette attente peut avoir une raison utile. Une revue protège le code et partage la compréhension du changement. Le but n’est pas de supprimer les contrôles pour pouvoir afficher un meilleur temps. Il est de savoir où le travail attend et quels éléments permettraient une décision plus rapide avec le niveau de confiance nécessaire.

Un compte rendu clair peut aider. Si le besoin, le diff et les tests sont faciles à retrouver, la personne qui relit perd moins de temps à reconstruire ce qui a été fait. Mais si elle est indisponible pendant deux jours, améliorer le résumé ne suffit pas. Il faut alors regarder l’organisation de la revue ou la taille des changements.

Mesurons séparément le temps de réalisation et le temps de passage dans le processus. Une équipe peut aussi utiliser le temps gagné pour ajouter des tests ou examiner une option qu’elle aurait autrefois laissée de côté. Le résultat est alors potentiellement plus complet ; ce n’est pas automatiquement une réduction du nombre d’heures travaillées.

Nous pouvons maintenant poser une question plus utile que combien de code a été généré : qu’est-ce qui a été livré, à quel niveau de qualité, avec quel effort et quel délai ? Il reste à transformer ces observations en une décision pratique, sans attendre une mesure parfaite et sans annoncer un gain que nos exemples ne montrent pas.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 11 — Décider : utiliser, corriger ou tester davantage

Une proposition dont un critère obligatoire échoue doit être corrigée. Une proposition non testée reste à vérifier. Un résultat accepté sur quelques cas peut justifier un pilote limité.

La décision précise le périmètre et la prochaine vérification. Elle ne transforme pas un petit essai en garantie générale.

### Narration

Une évaluation doit aider à faire le pas suivant. Si elle produit seulement un tableau difficile à interpréter, nous avons mesuré sans faciliter la décision. Revenons à trois situations concrètes de notre laboratoire et aux actions qu’elles appellent.

Une proposition refuse zéro. Nous savons que ce comportement contredit le brief. La décision est de corriger ce point avant l’acceptation. Nous n’avons pas besoin d’une centaine d’autres mesures pour comprendre cet écart. Nous avons besoin de la bonne condition et d’une nouvelle exécution des cas concernés.

Une autre proposition paraît correcte, mais ses tests ne se sont pas lancés. Le résultat est encore à vérifier. La prochaine action consiste à résoudre le problème d’exécution ou à demander à une personne équipée de lancer les commandes. Dire que cette proposition échoue au besoin irait plus loin que ce que nous savons ; l’accepter irait trop loin aussi.

La version corrigée réussit les six tests fournis et son diff correspond au changement demandé. Elle peut passer à la revue prévue. Si nous voulons généraliser la méthode à d’autres tâches, nous pouvons lancer un pilote limité avec des cas choisis, une durée et des responsables. Ce pilote devra mesurer les nouveaux usages au lieu de supposer qu’ils ressemblent tous à notre petite fonction.

Les critères de décision doivent être compréhensibles par l’équipe. Par exemple : aucun écart sur les comportements obligatoires, un compte rendu vérifiable et un effort de reprise relevé. Les seuils de temps et de coût dépendent ensuite du contexte. Nous n’allons pas imposer un chiffre universel à des travaux très différents.

La bonne conclusion dit donc ce qui est utilisable maintenant, dans quelles limites et ce que nous voulons apprendre ensuite. Cette formulation permet d’avancer même avec peu de données, tout en gardant visibles les points encore inconnus. Préparons enfin une fiche courte pour transmettre ces informations et poursuivre le parcours.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 12 — Garder une fiche et choisir la suite du parcours

La fiche garde la tâche, les critères, la configuration, les résultats, les temps, les coûts et la décision. Elle peut être remplie en Markdown.

Les cours suivants approfondissent les mécanismes et la pratique. Les analyses de marché et de risque sont séparées et datées.

### Narration

Nous terminons le socle avec une manière simple de conserver les résultats. Vous pouvez remplir une fiche en Markdown, dans le projet ou dans un Artefact de Kiro Crew. Elle sert à retrouver les faits lors d’une prochaine comparaison et à transmettre le travail à une autre personne.

Commencez par la tâche et les critères. Ajoutez la version de départ, la configuration connue et la date. Notez ensuite ce qui a été accepté, ce qui a échoué et ce qui n’a pas encore été vérifié. Les liens vers le diff et les journaux évitent de devoir croire un résumé sans pouvoir revenir aux éléments d’origine.

Ajoutez les mesures utiles à votre question. Pour le temps, distinguez le travail actif, l’attente et les reprises. Pour le coût, dites quels postes sont inclus. Si une valeur manque, laissez-la inconnue et indiquez comment l’obtenir. Un nombre inventé pour compléter une case rendrait la comparaison moins fiable qu’une case explicitement vide.

Terminez par une décision et la prochaine action. Par exemple : la correction est prête à relire ; le pilote suivant portera sur trois tâches différentes ; les coûts seront relevés sur tous les essais. Il s’agit d’un plan concret d’apprentissage et de livraison, pas d’un classement définitif de tous les agents.

Pour poursuivre, choisissez la branche qui répond à votre besoin. La 201 approfondira les mécanismes du modèle. La 206 détaillera la boucle de l’agent et les outils. Les modules spécialisés développeront les pratiques de développement et les vérifications. La carte indique leurs prérequis, leur disponibilité et ce qui reste à produire, afin de ne pas confondre le programme et les cours déjà prêts.

Les dossiers de marché, de recherche et de stratégie restent des branches distinctes. Ils utilisent les notions du socle pour examiner des offres, des résultats ou des risques datés. Vous pourrez donc y aller avec les mêmes questions de fond : quel résultat cherche-t-on, que montre l’exemple, et quelle décision peut-on vraiment en tirer ?

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## Exercices facultatifs

### Quatre tâches sont acceptées après 1, 1, 2 et 4 essais. Combien d’essais faut-il inclure dans la dépense de calcul ?

8 : tous les essais nécessaires.

1 + 1 + 2 + 4 = 8 ; toutes les tentatives consommatrices font partie de la dépense.

### Préparer 3 min, attendre 1 min, relire 2 min, corriger 4 min ; étapes successives. Quel temps humain actif ?

9 minutes.

3 + 2 + 4 = 9 min actives ; le délai total est de 10 min.

### 15 € de calcul sur tous les essais et 5 tâches acceptées. Quel coût de calcul par tâche acceptée ?

3 €.

15 ÷ 5 = 3 € ; le travail humain reste à compter séparément.

### La rédaction passe de 20 à 8 minutes ; l’attente de revue reste de 2 jours. Quelle conclusion est justifiée ?

La rédaction gagne 12 minutes ; l’attente de revue reste à traiter.

Le gain à une étape existe sans supprimer l’attente du processus.

## Glossaire

- **Critère d’acceptation** : Condition définie avant l’évaluation pour décider si le résultat convient.
- **Moyenne** : Somme des valeurs divisée par leur nombre.
- **Médiane** : Valeur centrale d’une série ordonnée ; ici la quatrième sur sept.
- **Temps actif** : Durée pendant laquelle la personne travaille effectivement sur la tâche.
- **Délai complet** : Durée entre le début et la fin retenus pour le travail, attente comprise.
- **Essai** : Dans cette fiche : une demande suivie d’une proposition et de son évaluation ; plusieurs appels de modèle sont possibles.
- **Périmètre de coût** : Liste des dépenses incluses dans un chiffre et de celles traitées séparément.

## Registre des sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
