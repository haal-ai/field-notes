# 301 — SDD : de l’intention aux critères d’acceptation

Un petit rapport de versions sert de fil conducteur : préciser le besoin, décider des règles, les relier aux tests puis garder spec et code cohérents.

## Objectif

Conduire une modification avec une spec courte, des critères observables et des preuves de vérification, dans Kiro Crew ou avec un autre agent compatible.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Une demande simple cache plusieurs décisions

Cas original : produire un rapport de versions à partir d’une liste JSON. Quatre entrées représentent R1 publié, R2 en brouillon, une nouvelle occurrence de R1, puis R3 publié.

La demande « garder les versions récentes » ne dit pas comment traiter un doublon, un retrait ou une erreur. La spec va rendre ces choix visibles.

### Narration

Une équipe vous demande un rapport propre avec les versions récentes. L’agent peut écrire le programme, mais il ne peut pas décider à votre place ce que récent et propre veulent dire. Nous allons transformer cette demande en règles, puis relier ces règles à des tests. C’est le rôle du Spec Driven Development, ou SDD.

Les fondations nous ont appris à demander une modification et à vérifier son résultat. Avec le niveau trente, nous allons organiser un travail qui dure plusieurs étapes. Le premier sujet est le SDD, pour Spec Driven Development : une façon de piloter le développement à partir d’une spécification conservée avec le projet. Nous garderons le mot spec dans la suite.

Notre cas sera un rapport de versions. Une équipe reçoit une liste de publications et veut un petit document lisible. Elle demande de garder les versions récentes, de retirer les brouillons et de produire un rapport propre. La demande paraît suffisante tant que personne n’essaie de décider ce que récent et propre veulent dire.

Le fichier de départ contient quatre entrées. La première décrit une publication nommée erre un, dans sa version initiale. La deuxième, erre deux, reste en brouillon. Une troisième entrée décrit à nouveau erre un, cette fois dans sa version suivante. La quatrième décrit erre trois, publié dans sa deuxième version majeure. Les références documentaires sont données dans le fichier, sans recherche sur Internet.

L’agent pourrait conserver les quatre lignes, supprimer seulement le brouillon, ou considérer que la deuxième occurrence remplace la première. Il pourrait aussi trier les versions comme des nombres, ce qui deviendrait incorrect avec certaines conventions. Plusieurs programmes cohérents répondraient donc à la phrase initiale tout en donnant des rapports différents.

Le travail commence ici par une question utile : quelle décision l’équipe prendra-t-elle avec ce rapport ? Nous choisissons de montrer l’état final connu de chaque publication dans ce fichier. Nous ne voulons ni un historique exhaustif ni une estimation de la version la plus récente sur le marché. Ce choix réduit le problème et rend la vérification possible.

La spec va conserver ce que nous décidons, les exemples qui l’illustrent et les cas encore ouverts. Elle peut tenir en quelques pages Markdown. Son intérêt vient de la précision des décisions, pas du nombre de titres. Un document long qui laisse le doublon indéfini ne nous aiderait pas davantage qu’un message de chat.

Dans Kiro Crew, nous pouvons ouvrir un projet, garder ces fichiers dans son dossier et demander au moteur choisi de les lire avant le travail. Les fonctions de spec intégrées dépendent du harness disponible. Le chemin du cours reste réalisable avec des fichiers ordinaires et le modèle de votre choix. Le laboratoire fournit le cas, une implémentation préparée et ses tests ; il ne prétend pas mesurer la performance d’un agent.

### Sources

- [JetBrains / DeepLearning.AI — Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/alpha/short-courses/spec-driven-development-with-coding-agents) — Cours public 2026 ; plan officiel et dépôt consultés le 3 décembre 2026. Constitution, feature specs, cycle plan–implement–verify et reprise de projets existants ; inspiration de structure, notre cas est original.
- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.

## 02 — Écrire les règles dans l’ordre où elles s’appliquent

Décisions de l’exercice : valider toutes les entrées ; conserver la dernière occurrence de chaque identifiant ; ne retenir ensuite que les publications ; trier les identifiants ; garder la référence source fournie.

« Dernière » désigne l’ordre du fichier, pas une date ou une comparaison sémantique de versions.

### Narration

Ouvrons maintenant les décisions que la phrase initiale laissait cachées. Une entrée possède un identifiant, une version, une référence source et un état. Ces quatre champs doivent être des textes non vides. Les états acceptés dans notre petit contrat sont publié et brouillon. Une autre valeur sera une erreur à traiter, pas une publication à deviner.

Nous fixons ensuite la règle du doublon. Pour un même identifiant, la dernière occurrence dans la liste remplace les précédentes. Le mot dernière désigne l’ordre du fichier. Nous ne comparons ni des dates absentes ni la signification des numéros de version. Cette convention est un choix de l’exercice ; un vrai produit pourrait en choisir une autre.

L’ordre des opérations porte une partie du besoin. Nous validons d’abord toutes les entrées. Nous construisons ensuite l’état final de chaque identifiant. Puis nous ne gardons que les états publiés. Si la dernière occurrence est un brouillon, la publication disparaît du rapport. En filtrant les brouillons avant de traiter les doublons, nous laisserions à tort visible une ancienne publication.

Suivons cette règle sur les quatre lignes de départ. Le premier erre un est remplacé par sa version un point un. Erre deux reste un brouillon. Erre trois reste publié. Nous obtenons donc deux lignes dans le rapport : erre un dans sa version suivante, avec la référence de sa dernière entrée, et erre trois dans sa deuxième version majeure.

Nous décidons aussi du rangement. Le rapport trie les identifiants par ordre textuel. Ce choix suffit à produire le même ordre lorsque les entrées indépendantes changent de place. Il ne faut pas le présenter comme un ordre chronologique. Les identifiants et les versions sont des textes dont le rôle doit rester clair.

Enfin, le rapport reprend la source fournie pour chaque ligne retenue. Il ne transforme pas cette référence en preuve que le document a été lu ni que son contenu est juste. Pour notre programme, il s’agit d’un champ conservé. Une vérification documentaire sera un autre travail, développé dans la formation trois cent trois.

Le tri textuel mérite un exemple supplémentaire. Un identifiant erre dix peut apparaître avant erre deux lorsque nous comparons les caractères. Ce résultat respecte notre règle, même s’il surprend une personne qui attend un ordre numérique. Si cet ordre ne convient pas, il faut définir un champ de tri ou une règle de conversion. Nous ne laissons pas le modèle choisir au gré d’une réponse.

Ces décisions sont courtes mais elles changent réellement le code attendu. Elles donnent aussi des questions concrètes au relecteur : le retrait est-il respecté, la bonne occurrence est-elle conservée et l’ordre annoncé est-il celui du résultat ? Nous allons transformer ces questions en critères que l’on peut observer et tester.

### Sources

- [Kiro — Feature Specs](https://kiro.dev/docs/specs/feature-specs/) — Documentation consultée le 3 décembre 2026. Choix requirements-first et design-first selon le point de départ ; pas une obligation de produit pour utiliser Markdown.
- [DeepLearning.AI — official course materials](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files) — Documentation consultée le 3 décembre 2026. Documents et exercices du cours JetBrains ; pas une preuve d’exécution de notre propre laboratoire.

## 03 — Un critère doit permettre de reconnaître un résultat acceptable

Un critère relie une situation donnée à un comportement attendu. Exemple : si la dernière occurrence d’un identifiant est un brouillon, cet identifiant est absent du rapport.

La spec doit aussi dire ce qui se passe sur un fichier vide, une entrée invalide et un ancien rapport déjà présent.

### Narration

Un critère d’acceptation est une phrase qui permet de décider si un résultat convient dans une situation définie. Nous évitons ici les formules comme rapport intelligent ou code propre, car elles ne disent pas quelle observation ferait accepter le travail. Nous écrivons ce qui entre, ce que le programme doit faire et ce que nous regarderons.

Pour le doublon, le critère devient : lorsqu’un identifiant apparaît plusieurs fois, le rapport utilise sa dernière occurrence selon l’ordre d’entrée. Nous ajoutons un exemple avec deux versions différentes. Le test doit examiner la version et la référence conservées. Vérifier seulement qu’une ligne existe ne distinguerait pas la première occurrence de la dernière.

Pour le retrait, nous donnons une autre situation : une entrée publiée est suivie d’un brouillon du même identifiant. Le rapport final doit exclure cet identifiant. Ce cas est important parce qu’une implémentation séduisante, qui commence par enlever tous les brouillons, peut réussir notre premier exemple et échouer précisément ici.

Pour l’entrée vide, nous choisissons un document avec le titre et une phrase indiquant qu’aucune version publiée n’est disponible. Le programme ne doit ni planter ni inventer une publication. L’absence de résultat devient ainsi un comportement défini, que la surface pourra présenter correctement à la personne.

Pour une entrée invalide, nous choisissons de rejeter l’ensemble du fichier. La raison doit rester exploitable par l’appelant. Si un ancien rapport existe, il doit rester inchangé. Ce dernier critère porte sur un effet durable, pas seulement sur une exception de fonction. Il demande donc de vérifier le fichier après l’erreur.

Nous précisons enfin les limites de l’exercice. Les références sont de petits identifiants documentaires contrôlés. Le rapport ne télécharge rien, ne publie rien et ne promet pas d’assainir tous les textes Markdown possibles. Ces fonctions supplémentaires nécessiteraient leurs propres exigences et leurs propres tests. Une limite écrite aide à éviter que l’agent élargisse silencieusement le chantier.

Un critère doit également éviter de mélanger plusieurs décisions dans une formule impossible à diagnostiquer. Nous séparons la sélection du contenu et sa sauvegarde. Un mauvais identifiant désigne une erreur de sélection ; un ancien fichier effacé sur erreur désigne une autre responsabilité. Cette séparation ne multiplie pas les documents : elle rend les résultats de contrôle plus faciles à comprendre.

À ce stade, le relecteur peut contester une décision métier avant que le code la rende coûteuse à changer. Si rejeter tout le fichier est trop strict pour l’équipe, c’est maintenant qu’il faut définir le traitement partiel, ses messages et ses conséquences. La spec n’empêche pas les changements ; elle donne un endroit où les discuter et les rendre cohérents.

### Sources

- [Kiro — Specs](https://kiro.dev/docs/specs/) — Documentation consultée le 3 décembre 2026. Repères actuels requirements, design et tasks ; distinguer fonctions du harness et surface Crew.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Kiro — Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/) — Documentation consultée le 3 décembre 2026. Comportement observé, comportement attendu et comportement à préserver lors d’une correction.

## 04 — Relier les exigences au design et aux tâches

Le design sépare sélection des entrées, rendu du texte et sauvegarde. Les tâches portent un résultat vérifiable, pas seulement un nom de composant.

Les fichiers requirements, design et tasks sont des repères utiles. Le mécanisme reste une chaîne de décisions et de preuves, même avec d’autres noms de fichiers.

### Narration

La spec dit maintenant ce que le rapport doit faire. Le design explique comment nous comptons l’obtenir, avec un niveau de détail proportionné au changement. Pour notre petit outil, trois responsabilités suffisent : sélectionner les publications, produire le texte et sauvegarder le résultat. Cette séparation rend les erreurs plus faciles à localiser.

La sélection reçoit une liste et retourne les entrées retenues dans l’ordre choisi. Elle vérifie les champs et applique la règle des doublons. Elle ne s’occupe ni de l’écran ni du disque. Nous pouvons donc tester ses décisions avec de petits objets, sans démarrer une application complète à chaque essai.

Le rendu reçoit ces données et produit un texte déterministe. Nous fixons un titre, une ligne par publication et la phrase du cas vide. Le fait de donner le même texte pour les mêmes données facilite les comparaisons. Si le produit devait ajouter une date courante, nous la passerions explicitement au lieu de laisser l’horloge rendre chaque test différent.

La sauvegarde commence seulement lorsque validation et rendu ont réussi. L’exercice écrit dans un fichier temporaire voisin, puis remplace la cible. Cela réduit le risque de laisser un rapport tronqué pendant une écriture normale. Nous gardons une limite claire : ce petit code n’est pas à lui seul un protocole complet de transaction durable contre toutes les pannes de système.

Les tâches suivent ces responsabilités. Une première livre la sélection et ses cas. Une deuxième livre le rendu et ses sorties attendues. Une troisième livre la sauvegarde et vérifie que l’ancien fichier survit à une entrée invalide. Une tâche nommée « tout développer » reste trop vague. L’équipe doit savoir quel résultat attendre et comment le vérifier.

Dans les outils Kiro qui proposent le workflow de spec, les documents de besoins, de design et de tâches ont des rôles distincts. Dans Kiro Crew, nous pouvons aussi utiliser ces mêmes fichiers avec un harness qui les lit comme contexte. Nous devons vérifier les fonctions réellement proposées par notre moteur, au lieu de déduire qu’un bouton existe partout parce qu’un autre produit Kiro le montre.

Nous décidons aussi que la sélection laisse les objets d’entrée inchangés. Cette propriété aide un autre appelant à réutiliser les données sans découvrir qu’un premier rapport les a modifiées. Le test conserve une copie des entrées, appelle la fonction puis compare leur état. Il vérifie une conséquence du contrat, sans imposer que le code utilise exactement nos noms de variables.

Les documents gagnent à se relier. Chaque tâche indique les critères qu’elle couvre et les contrôles attendus. Le design conserve les raisons du choix de dernière occurrence. Les besoins gardent le comportement vu par l’utilisateur. Cette organisation évite de recopier la même phrase à trois endroits tout en gardant un trajet simple de la demande à sa preuve.

### Sources

- [Kiro — Specs](https://kiro.dev/docs/specs/) — Documentation consultée le 3 décembre 2026. Repères actuels requirements, design et tasks ; distinguer fonctions du harness et surface Crew.
- [Kiro — Feature Specs](https://kiro.dev/docs/specs/feature-specs/) — Documentation consultée le 3 décembre 2026. Choix requirements-first et design-first selon le point de départ ; pas une obligation de produit pour utiliser Markdown.

## 05 — Conduire une itération dans Kiro Crew

L’itération donne à l’agent la spec, les fichiers utiles et un périmètre de modification. Elle attend un diff et les résultats des contrôles.

Le laboratoire fournit des variantes préparées et réellement exécutées. Elles illustrent la revue sans être attribuées à un modèle particulier.

### Narration

Nous pouvons préparer le tour de travail dans Kiro Crew. Ouvrons le projet du laboratoire et choisissons le moteur d’agent disponible. Le brief pointe vers les besoins, le design, les tâches et les tests existants. Il précise les fichiers modifiables et le résultat attendu pour cette première itération. Les détails d’interface peuvent varier ; ces éléments doivent rester identifiables.

La première demande peut rester petite : implémenter la sélection, puis lancer les tests qui la concernent. Nous demandons de conserver les erreurs observées et d’expliquer les éventuels changements de spec. L’agent ne doit pas avoir à deviner s’il peut réécrire tous les documents ou publier un rapport ailleurs pour achever une tâche locale.

Pendant le travail, une question sur le besoin mérite une décision. Si l’agent demande de comparer des dates alors qu’aucune date n’existe, nous revenons à la règle de dernière occurrence. Si cette règle ne répond plus au besoin réel, nous corrigeons la spec avant de considérer le nouveau comportement comme acquis. La conversation sert à avancer ; le fichier conserve la décision qui devra survivre à la session.

À la fin de l’itération, nous examinons le diff. Nous cherchons l’endroit qui valide les entrées, celui qui remplace une occurrence et celui qui filtre les états finaux. Cette lecture rapproche le code des critères. Un long message final décrivant ces opérations ne remplace pas leur présence effective dans la modification.

Nous examinons ensuite les retours des tests, avec leur commande et la version de fichiers concernée. Un test ajouté mais jamais lancé reste un test préparé. Un test lancé sur une ancienne version ne valide pas automatiquement le diff affiché. La preuve utile associe le changement et l’exécution qui l’a contrôlé.

Le cours fournit une implémentation et des variantes écrites pour rendre ces différences visibles. Leurs tests sont réellement exécutés dans le laboratoire. Ces variantes servent à apprendre à vérifier un résultat. Vous pouvez, en exercice facultatif, confier la même spec à votre agent et comparer son résultat aux critères plutôt qu’à la forme exacte de notre code.

Cette manière de procéder garde la liberté de changer de modèle. Le contrat porte sur les entrées, les décisions et les résultats. Un autre agent peut proposer un autre découpage correct. Nous n’exigeons pas qu’il recopie notre fonction ; nous exigeons qu’il respecte la règle, conserve les effets attendus et fournisse des preuves que l’équipe puisse relire.

### Sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 06 — Une erreur révèle parfois une spec incomplète

Variante fautive : supprimer les brouillons avant de résoudre les doublons. Elle semble fonctionner sur le fichier principal.

Un cas publié puis brouillon expose l’écart. Avant de corriger, vérifier si le comportement attendu était décidé, écrit et couvert par un contrôle.

### Narration

Regardons une variante qui paraît raisonnable au premier coup d’œil. Elle commence par enlever les brouillons, puis conserve la dernière occurrence des identifiants restants. Avec notre fichier principal, elle obtient les deux publications attendues. Une démonstration limitée à ce fichier pourrait donc laisser croire que la règle est respectée.

Changeons une seule situation. Erre un apparaît d’abord publié, puis apparaît à nouveau comme brouillon. Selon notre contrat, la seconde occurrence décrit l’état final et doit faire disparaître erre un du rapport. La variante fautive supprime cette dernière entrée avant de pouvoir lui donner cet effet. Elle conserve alors l’ancienne publication.

L’écart n’est pas une question de style Python. Il vient de l’ordre des décisions métier. Corriger seulement le titre du rapport, le nom d’une fonction ou le message de fin ne changera rien. Il faut construire l’état final par identifiant avant de filtrer les publications. Le test de retrait donne un moyen direct de vérifier ce changement.

Avant d’accuser l’implémentation, relisons cependant la spec disponible au moment du travail. Si elle disait seulement ne pas montrer les brouillons, l’agent pouvait raisonnablement choisir un filtre initial. Il manquait la notion d’état final. Nous devons alors compléter la décision et son exemple, au lieu de prétendre qu’un texte vague exprimait déjà tout le comportement souhaité.

Cette relecture aide aussi dans un projet existant. Le code historique peut montrer une pratique que personne n’avait documentée. Nous pouvons l’observer et écrire un test de caractérisation, c’est-à-dire un test qui décrit ce que le système fait actuellement. Cela ne transforme pas automatiquement ce comportement en besoin souhaité. La décision de le conserver ou de le changer doit rester explicite.

Une itération peut donc corriger deux choses : le programme et la compréhension partagée du besoin. Nous gardons la raison de la décision, le cas qui l’a révélée et le test ajouté. La prochaine session n’aura pas à reconstruire cette discussion depuis un long historique de chat. Elle disposera du choix et du contre-exemple qui lui donne son sens.

La validation complète fournit un autre choix à discuter. Une ancienne occurrence invalide peut être remplacée plus loin par une entrée valide. Notre contrat rejette quand même le fichier, car toutes les entrées doivent être valides. Une autre politique pourrait ignorer les erreurs dépassées, mais elle produirait un diagnostic différent. Le test doit refléter la politique décidée, plutôt que récompenser arbitrairement une implémentation.

Le mot vivant, appliqué à une spec, veut dire cela : elle suit les décisions réelles. Il ne signifie pas que le document doit changer automatiquement pour correspondre à tout ce que le code produit. Sinon, chaque bug pourrait être effacé en réécrivant la règle. Nous conservons une étape de revue lorsqu’un changement touche le comportement accepté par l’équipe.

### Sources

- [Kiro — Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/) — Documentation consultée le 3 décembre 2026. Comportement observé, comportement attendu et comportement à préserver lors d’une correction.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [JetBrains / DeepLearning.AI — Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/alpha/short-courses/spec-driven-development-with-coding-agents) — Cours public 2026 ; plan officiel et dépôt consultés le 3 décembre 2026. Constitution, feature specs, cycle plan–implement–verify et reprise de projets existants ; inspiration de structure, notre cas est original.

## 07 — Terminé signifie : critères satisfaits sur une version précise

Le paquet de revue contient la spec à jour, le diff, les résultats des contrôles et les limites restantes. Les tests de démonstration ne couvrent pas tous les risques d’un produit réel.

La validation porte sur une version précise. Un changement ultérieur peut demander de relancer les contrôles concernés.

### Narration

La fonction corrigée passe les cas de notre laboratoire. Nous ne devons pas réduire l’acceptation à une couleur verte. Le relecteur a besoin de savoir quelles règles ont été contrôlées, quels fichiers ont changé et ce qui reste en dehors de l’exercice. C’est le paquet de preuves qui rend cette étape transmissible à une autre personne.

Nous y plaçons d’abord la spec dans sa version relue. Elle décrit le remplacement par dernière occurrence, le filtrage après remplacement, l’ordre textuel et le rejet d’un fichier invalide. Les exemples de départ et de retrait permettent de retrouver rapidement le sens de ces phrases. Une future modification pourra s’appuyer sur ces cas plutôt que repartir d’un slogan.

Le diff montre ensuite le changement réalisé. Les résultats d’exécution gardent la commande et son état de sortie. Nous conservons aussi la sortie du rapport pour le fichier d’exemple. Dans notre cas, deux lignes sont attendues, mais leurs identifiants, leurs versions et leurs sources comptent autant que ce nombre. Le contrôle doit porter sur ce qui a une signification pour l’usage.

La sauvegarde demande sa propre preuve. Nous préparons un ancien rapport, soumettons une entrée invalide puis vérifions que ce contenu est resté inchangé. Le fait qu’une exception soit apparue ne suffirait pas si un fichier vide avait déjà remplacé l’ancien. Cette vérification relie le critère à l’état durable que la personne retrouvera après l’erreur.

Nous conservons les limites. Aucun appel réseau, aucun vrai moteur de langage et aucune publication d’entreprise ne sont nécessaires aux tests fournis. Le programme manipule des références contrôlées et un format de démonstration. Un produit destiné à accepter des contenus arbitraires ou plusieurs écritures concurrentes aurait besoin de règles et de contrôles supplémentaires adaptés à ces usages.

Quand un nouveau changement arrive, nous regardons quelles décisions il affecte. Modifier le format du titre peut laisser la sélection inchangée, mais demande de vérifier le rendu. Changer la définition d’un doublon touche davantage de cas. Cette lecture permet de cibler les contrôles puis d’élargir si un échec ou une interaction le justifie, au lieu de relancer des essais sans lien avec le risque du changement.

Une preuve peut aussi porter sur l’absence d’un effet attendu comme interdit. Nous vérifions que la fonction ne modifie pas les données d’entrée et qu’un fichier temporaire n’est pas laissé après un refus. Ces observations complètent la sortie heureuse. Elles ne couvrent pas toutes les pannes possibles ; elles couvrent les conséquences précises que notre spec a retenues.

Le dossier peut maintenant être relu sans la présence de son auteur. Il raconte ce qui était voulu, ce qui a changé et ce qui a été observé. C’est une forme utile de travail avec un agent : l’outil accélère la production, tandis que le résultat reste compréhensible et vérifiable dans les fichiers que l’équipe maîtrise.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 08 — Garder une spec assez petite pour être utilisée

Exercice facultatif : modifier une règle précise, mettre à jour son critère, proposer un changement puis examiner les preuves. Les fichiers Markdown suffisent ; un workflow propriétaire n’est pas requis.

La 302 poursuit avec des contrôles complémentaires et une régression qu’un test isolé peut laisser passer.

### Narration

Nous avons parcouru une feature complète, depuis une phrase ambiguë jusqu’à un résultat vérifiable. Pour réutiliser cette approche, le premier réflexe doit rester proportionné. Une correction de faute dans un titre n’exige pas le même dossier qu’une nouvelle règle de sélection ou qu’un traitement de données avec effets durables.

Une bonne petite spec permet de répondre vite à quatre questions. Quel résultat la personne attend-elle ? Quelles décisions changent le comportement ? Quels exemples permettent de les vérifier ? Qu’est-ce qui reste ouvert ou hors périmètre ? Lorsque ces réponses tiennent dans un document court, ajouter des pages de formalisme peut rendre le travail plus difficile à suivre.

Le laboratoire propose un exercice guidé facultatif. Copiez le dossier de démonstration dans un projet séparé, puis choisissez une modification de règle. Par exemple, demandez un ordre de sortie différent, défini par un champ explicite que vous ajoutez aux données. Écrivez d’abord le cas qui ferait changer le rapport. Conservez l’ancienne règle tant que la nouvelle décision n’a pas été relue.

Dans Kiro Crew, transmettez cette spec et les fichiers utiles au moteur choisi. Demandez une modification limitée et les contrôles nécessaires. Examinez ensuite le diff et le retour des tests. Si vous ne lancez pas d’agent, vous pouvez faire la même revue sur les variantes préparées. L’exercice porte sur la conduite du travail et l’examen des preuves, pas sur l’obligation d’utiliser un service particulier.

Pour un projet existant, commencez par une petite zone que l’équipe connaît. Notez le comportement actuel et les conséquences attendues du changement. Une reconstruction documentaire de tout le dépôt serait un autre chantier. La spec de votre modification doit rester assez ciblée pour que la personne qui la relit puisse réellement vérifier ses décisions.

Les supports JetBrains et les workflows Kiro donnent des exemples de structure et d’itération. Leurs fichiers et leurs interfaces sont des moyens possibles. Le savoir-faire que nous voulons garder est plus portable : définir, planifier, réaliser, vérifier puis mettre à jour les décisions qui ont changé. Le modèle et la surface peuvent évoluer sans retirer ce travail aux fichiers du projet.

La formation suivante approfondit la vérification. Nous y verrons pourquoi un test heureux, une revue ou un message d’agent ne suffisent pas isolément. Nous partirons du même outil pour préparer des contrôles qui trouvent des erreurs différentes, garder un diagnostic fondé sur les faits et décider quand la correction est suffisamment étayée pour être proposée à l’équipe.

### Sources

- [DeepLearning.AI — official course materials](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files) — Documentation consultée le 3 décembre 2026. Documents et exercices du cours JetBrains ; pas une preuve d’exécution de notre propre laboratoire.
- [Kiro — Specs](https://kiro.dev/docs/specs/) — Documentation consultée le 3 décembre 2026. Repères actuels requirements, design et tasks ; distinguer fonctions du harness et surface Crew.
- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.

## Exercices facultatifs

### La règle dit : la dernière occurrence décrit l’état final. R7 apparaît publié puis brouillon. Que doit produire la sélection ?

R7 est absent du rapport.

Résoudre les occurrences avant de filtrer exclut R7.

### Deux rapports ont chacun trois lignes. Quel contrôle peut encore révéler une erreur de doublon ?

Comparer les identifiants, versions et sources attendus.

Une ancienne version peut conserver le bon nombre de lignes.

### La spec demande de conserver l’ancien rapport sur entrée invalide. Quelle preuve est nécessaire ?

Vérifier aussi le contenu du fichier après le refus.

Le critère porte sur un effet durable, à observer directement.

### Le code produit un comportement que la spec ne décidait pas. Quelle étape rend la correction cohérente ?

Faire décider la règle, puis relier exemple, spec et contrôles.

La règle métier doit être explicitée avant d’évaluer le changement.

## Glossaire

- **SDD** : Spec Driven Development : développement guidé par une spécification conservée et mise à jour.
- **Spec** : Document de décisions sur le comportement attendu, les critères et les limites du changement.
- **Critère d’acceptation** : Condition observable permettant de décider si un résultat satisfait le besoin défini.
- **Test de caractérisation** : Contrôle qui décrit un comportement actuel, avant de décider s’il faut le conserver.
- **Traçabilité** : Relation entre besoin, décision de design, tâche et preuve de vérification.
- **Deterministic** : Qui produit le même résultat pour les mêmes entrées et les mêmes règles dans le périmètre décrit.

## Registre des sources

- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.
- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [JetBrains / DeepLearning.AI — Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/alpha/short-courses/spec-driven-development-with-coding-agents) — Cours public 2026 ; plan officiel et dépôt consultés le 3 décembre 2026. Constitution, feature specs, cycle plan–implement–verify et reprise de projets existants ; inspiration de structure, notre cas est original.
- [DeepLearning.AI — official course materials](https://github.com/https-deeplearning-ai/sc-spec-driven-development-files) — Documentation consultée le 3 décembre 2026. Documents et exercices du cours JetBrains ; pas une preuve d’exécution de notre propre laboratoire.
- [Kiro — Specs](https://kiro.dev/docs/specs/) — Documentation consultée le 3 décembre 2026. Repères actuels requirements, design et tasks ; distinguer fonctions du harness et surface Crew.
- [Kiro — Feature Specs](https://kiro.dev/docs/specs/feature-specs/) — Documentation consultée le 3 décembre 2026. Choix requirements-first et design-first selon le point de départ ; pas une obligation de produit pour utiliser Markdown.
- [Kiro — Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/) — Documentation consultée le 3 décembre 2026. Comportement observé, comportement attendu et comportement à préserver lors d’une correction.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
