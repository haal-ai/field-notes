# 104 — Travailler avec un agent dans Kiro Crew

Le brief est prêt. Voyons comment choisir un projet et un agent, lui donner les bons outils et suivre ce qu’il fait réellement.

## Objectif

Distinguer interface, moteur d’agent, modèle et outils ; lire une action et son résultat.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — L’interface, l’agent et le modèle ont des rôles différents

Kiro Crew fournit un espace de travail. Le moteur d’agent organise les appels au modèle et aux outils. Le modèle produit des propositions de texte ou d’action.

Le choix du moteur d’agent et celui du service de modèles sont liés par leurs compatibilités ; ils ne sont pas automatiquement interchangeables.

### Narration

Vous avez maintenant une demande précise et un test pour la vérifier. Ouvrons le projet dans Kiro Crew. Nous allons suivre un vrai travail d’agent : ce qu’il reçoit, ce qu’il peut faire et les décisions que vous gardez en main.

Nous avons préparé une demande précise pour notre fonction de total. Nous allons maintenant la placer dans Kiro Crew. Cette leçon suit les rôles et les contrôles d’une session. Les dessins montrent le déroulement à comprendre ; le laboratoire fournit les fichiers que vous pourrez utiliser pour refaire l’exercice.

L’interface de Crew rassemble la conversation et les éléments du travail. Vous y choisissez une session, un projet et un agent. Elle permet de voir ce qui se passe, de répondre et d’examiner les résultats. Elle n’est pas à elle seule le modèle qui génère la réponse.

Le moteur d’agent fait fonctionner la boucle de travail. On rencontre aussi le mot anglais harness pour désigner cet ensemble qui relie le modèle aux outils et à leur exécution. Selon l’installation, Crew peut s’appuyer sur différents moteurs compatibles. Leurs fonctions et leurs contrôles doivent être vérifiés ; le nom de l’interface ne les rend pas identiques.

Le service de modèles fournit les calculs qui produisent la proposition suivante. Un même modèle peut être utilisé par plusieurs applications, et une application peut proposer plusieurs modèles. Mais chaque combinaison dépend des intégrations disponibles. Pouvoir sélectionner deux noms dans une liste ne prouve pas que toutes leurs capacités seront les mêmes.

Les outils font les opérations concrètes : lire un fichier, chercher du texte, lancer une commande ou appliquer une modification. Leur disponibilité et leurs accès comptent autant que la qualité du modèle. Un agent sans outil de lecture ne peut pas vérifier un fichier simplement en affirmant qu’il l’a vu.

Pour cette première pratique, nous allons garder un projet simple et un choix de moteur déjà configuré dans votre installation. L’objectif n’est pas de changer tous les réglages. Il est de savoir quel rôle fait quoi, puis de retrouver les opérations nécessaires à notre petit changement.

### Sources

- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 02 — Choisir une copie de travail clairement identifiée

Copiez `lab/initial` dans un dossier de travail. Dans Crew, ouvrez une session et choisissez ce dossier comme projet.

La documentation décrit le bouton **+** de la barre d’onglets pour une nouvelle session et un sélecteur de projet avec Favorites, Recent et Browse. Les libellés peuvent varier avec la version et la langue.

### Narration

Avant de demander une modification, choisissez le dossier dans lequel elle doit avoir lieu. Pour l’exercice, copiez le dossier initial du laboratoire dans un dossier de travail à vous. Vous pourrez ainsi comparer l’état de départ et vos changements sans écraser les autres variantes fournies.

Dans Crew, ouvrez une nouvelle session avec le bouton plus de la barre d’onglets, selon l’interface décrite dans la documentation. Choisissez ensuite le projet de cette session. Le sélecteur peut proposer les favoris, les projets récents et une navigation dans les dossiers. Les noms affichés dépendent de la langue et de la version.

Vérifiez le chemin choisi. Le dossier contient total.py, test_total.py et les éléments du brief que vous avez copiés. Si vous travaillez dans une autre copie, les observations et les modifications ne porteront pas sur les fichiers que vous examinez ensuite. Ce problème ressemble parfois à une mauvaise réponse du modèle alors que le projet sélectionné est simplement le mauvais.

Il est utile de commencer par une demande de lecture. Demandez quels fichiers sont présents et où se trouve la fonction de total. Comparez le résultat avec votre copie. À ce stade, vous ne demandez pas encore la modification. Vous vérifiez le point de départ du travail.

Vous pouvez aussi utiliser le terminal si cette interface vous convient. Dans le dossier de travail, la commande kirocrew chat ouvre la conversation avec la configuration disponible. Cette commande a été vérifiée dans l’aide de l’installation utilisée pour préparer le cours. L’interface graphique reste une autre façon d’organiser le même exercice.

Nous avons maintenant un projet et une session identifiables. Conservez ce lien pendant la suite : quand un outil lit ou change un fichier, nous devons pouvoir savoir dans quel dossier il agit. Choisissons ensuite les capacités de l’agent au lieu de supposer qu’elles sont toutes présentes.

### Sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro Crew — Chat](https://kiro.dev/docs/crew/chat/) — Documentation consultée le 3 décembre 2026. Fichiers, contexte affiché, messages et outils de conversation.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 03 — Vérifier ce que l’agent peut faire

Pour l’exercice, il faut au moins lire les fichiers, proposer une modification et exécuter les tests dans la copie de travail.

Un modèle, un moteur d’agent et un outil ne sont pas une seule capacité. Vérifiez la combinaison réellement choisie.

### Narration

Un agent peut être présenté comme capable de programmer, mais cette formule ne suffit pas pour préparer une session. Il faut savoir quels outils sont disponibles, dans quel dossier ils peuvent agir et comment leurs résultats seront visibles.

Pour notre exercice, la lecture est la première capacité nécessaire. L’agent doit pouvoir ouvrir la fonction et les tests. Une recherche de texte peut l’aider à trouver un appelant ou une règle, mais nous lui avons déjà fourni les chemins utiles pour commencer. Il ne faut pas confondre une recherche proposée avec une lecture réussie.

La modification demande une autre capacité. Le moteur peut proposer un patch à examiner ou disposer d’un outil qui applique les changements selon les règles de la session. Il faut vérifier lequel de ces comportements est actif. Une réponse contenant du code n’indique pas automatiquement que le fichier sur disque a été modifié.

L’exécution des tests demande encore un outil adapté. Le terminal ou une fonction équivalente doit lancer la bonne commande dans le bon projet. Le résultat doit fournir un état et une sortie lisibles. Si cette capacité manque, l’agent peut préparer les fichiers, mais la validation restera à faire par une personne ou par un autre système.

Le modèle choisi doit aussi fonctionner avec ces échanges. Un service peut produire du texte sans proposer les mêmes appels d’outils qu’un autre. La compatibilité se vérifie donc sur une tâche réelle, avec le moteur et la configuration utilisés. Un meilleur score de modèle sur une autre tâche ne remplace pas ce contrôle.

Vous pouvez commencer avec une configuration connue, puis noter ce qu’elle permet réellement. Nous n’avons pas besoin de choisir le meilleur produit du marché pour ce petit travail. Nous devons surtout disposer des trois capacités qui servent notre besoin : lire, modifier de façon contrôlable et vérifier le résultat.

### Sources

- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 04 — Savoir quelles consignes arrivent dans la session

Le brief définit la tâche. Des consignes de projet peuvent compléter le cadre de travail. La documentation Crew décrit notamment `.kiro/steering/*.md` ; le comportement dépend du moteur et de sa version.

Pour le laboratoire, fournissez explicitement le brief et demandez une reformulation courte avant de modifier le code.

### Narration

Une session peut recevoir plus que le texte de votre dernier message. Elle peut aussi utiliser des consignes du projet, une configuration d’agent et des éléments de mémoire. Il faut comprendre assez de ce contexte pour ne pas attribuer une décision à une règle qui n’a jamais été fournie.

Le brief du laboratoire reste notre référence pour le besoin. Il indique la règle des quantités négatives, les cas à préserver et la validation attendue. Nous pouvons le fournir explicitement dans la conversation ou demander à l’agent de le lire dans le projet. Le résultat de cette lecture doit être retrouvé comme pour le code.

Les fichiers de steering peuvent ajouter des consignes de travail. La documentation Crew décrit des fichiers sous le dossier .kiro, puis steering. Ils peuvent porter des conventions de code ou une façon de lancer les tests. Leur chargement dépend du moteur et de la version. Dans une intégration différente, d’autres conventions de fichiers peuvent être utilisées.

Il faut éviter deux erreurs. La première consiste à supposer qu’un fichier de consignes présent sur disque est forcément actif. La seconde consiste à recopier partout des règles contradictoires. Le mieux est de savoir quelles consignes sont prises en compte et de maintenir une référence claire pour le projet.

Pour cette première session, demandez une reformulation courte. L’agent doit nommer la règle à ajouter, le cas zéro à conserver et la limite du changement. Cette reformulation ne garantit pas la réussite, mais elle permet de repérer une confusion avant la modification. Si elle contredit le brief, corrigez le point précis.

Nous savons maintenant quel travail est demandé et quelles informations doivent l’accompagner. Regardons comment le modèle fait une demande d’outil et comment l’application décide de l’exécuter. Cette séparation est essentielle pour lire la suite d’une session sans confondre intention et action.

### Sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro — Steering](https://kiro.dev/docs/steering/) — Documentation consultée le 3 décembre 2026. Consignes de projet et modes d’inclusion ; ne remplace pas un contrôle d’accès.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 05 — Un outil transforme une demande en opération

Un appel d’outil contient une opération et ses arguments. Le runtime vérifie ce qu’il peut exécuter, puis fournit le résultat à l’agent.

Les événements de l’interface doivent permettre de distinguer demande, exécution et résultat.

### Narration

L’agent veut maintenant lire la fonction. Il ne suffit pas qu’il écrive je vais ouvrir total.py. Le moteur doit produire une demande d’outil compréhensible par le runtime, avec l’opération et les informations nécessaires pour l’exécuter.

Dans notre schéma, la demande contient le chemin total.py. Un outil de lecture reçoit ce chemin si l’action est permise, puis renvoie le contenu. Le modèle peut utiliser ce retour au prochain appel. Le dessin montre les rôles ; les noms exacts des outils et des événements peuvent changer selon le moteur choisi.

La même logique s’applique à une commande de test. L’opération comprend la commande à lancer et le dossier où elle doit s’exécuter. Si le dossier est faux, le résultat peut concerner un autre fichier ou ne trouver aucun test. Les arguments de l’action font donc partie de ce qu’il faut examiner.

Certains outils sont reliés par MCP, les lettres ème, cé, pé. Cela signifie Model Context Protocol. Ce protocole définit des échanges entre une application et des outils ou des données. D’autres outils peuvent être intégrés autrement. Connaître le protocole ne suffit pas à savoir quels accès ont été accordés ni si un appel a réussi.

Après l’exécution, le retour doit être pris en compte. Il peut s’agir d’un contenu de fichier, d’une erreur ou d’une sortie de commande. L’agent ne doit pas raconter la suite comme si tout avait réussi lorsque l’outil a signalé un échec. La lecture de ces retours nous aidera à reconnaître ce qui a réellement eu lieu.

Nous allons donc suivre des événements, pas seulement la réponse finale de l’agent. Commençons par la décision d’exécuter ou non une action, puis nous lirons une petite trace de travail. L’objectif est de savoir à quel moment une proposition peut devenir un changement sur vos fichiers.

### Sources

- [Model Context Protocol — Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Documentation consultée le 3 décembre 2026. Outils et données ; le protocole ne constitue pas un contrôle de sécurité complet.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 06 — Une autorisation porte sur une action précise

Examiner une opération signifie regarder son type, sa cible et ses effets possibles. Lire un fichier, écrire un patch et lancer une commande ne sont pas la même action.

Les contrôles varient selon le moteur et la configuration ; le prompt ne constitue pas une barrière d’accès.

### Narration

Avant qu’une opération soit exécutée, le runtime applique les contrôles prévus par la configuration. Selon le moteur et la session, certaines actions peuvent être automatiques, d’autres demander une intervention, et d’autres être bloquées. Il ne faut pas supposer que toutes les combinaisons fonctionnent de la même façon.

Regardez d’abord la cible de l’action. Lire total.py dans la copie de travail n’a pas le même effet que modifier un fichier dans un autre projet. Une commande doit aussi être examinée avec son dossier d’exécution. Le nom de l’outil seul ne décrit pas tout ce qui va se passer.

Examinez ensuite la nature de l’opération. Une lecture apporte de l’information. Une écriture change l’état des fichiers. Un test exécute du code. Pour notre laboratoire, ces opérations restent limitées à une copie prévue pour l’exercice. La publication d’un changement n’en fait pas partie.

La configuration des accès reste importante même si le brief est clair. Dire dans une phrase de ne toucher qu’au projet explique le besoin, mais ne remplace pas une limitation de l’environnement. Inversement, une action permise par la configuration ne signifie pas qu’elle répond au bon besoin. Il faut les deux : des droits adaptés et un travail correctement défini.

La documentation Crew décrit aussi des différences entre harnesses. Certains appels peuvent passer par des mécanismes propres au moteur choisi. Pour un usage d’équipe, il faut donc tester les contrôles de la combinaison réelle. Nous n’allons pas modifier une politique générale pour ce premier exercice.

Dans votre session, prenez le temps de repérer comment une demande d’action apparaît, comment elle est acceptée ou refusée et comment son résultat est montré. Cette observation est déjà un apprentissage utile. Elle vous donnera les repères nécessaires pour suivre la modification de la prochaine leçon.

### Sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Kiro — Permissions](https://kiro.dev/docs/permissions/) — Documentation consultée le 3 décembre 2026. Périmètres, autorisations et comportement selon la configuration.

## 07 — Lire la trace au lieu de deviner

Une trace utile relie la demande, l’appel d’outil, son résultat et la décision suivante.

Dans l’exercice guidé : lecture des fichiers, préparation des tests, modification et exécution. Les résultats Python fournis dans le laboratoire sont réels ; les échanges d’agent du dessin illustrent le déroulement à suivre.

### Narration

Comment savoir si le travail avance réellement ? La réponse finale peut résumer plusieurs opérations sans en montrer le détail. Une trace permet de retrouver les étapes importantes et de relier une affirmation à un résultat.

La première lecture fournit le point de départ. L’agent lit total.py et test_total.py, puis décrit le comportement actuel. Nous devons pouvoir retrouver les fichiers concernés et le contenu reçu. Si une lecture échoue, l’explication ne doit pas être présentée comme une observation du fichier.

L’étape de préparation indique ensuite les cas à ajouter. Dans notre laboratoire, les quantités négatives ne sont pas encore refusées. Les nouveaux tests doivent donc faire apparaître cet écart sur le code actuel. La prochaine leçon montrera les résultats réellement exécutés sur les variantes de fichiers fournies.

La modification change un état concret. On peut comparer le fichier avant et après. Une phrase comme correction appliquée doit donc être reliée à un changement visible. Si l’agent a seulement proposé un bloc de code, il faut le traiter comme une proposition et non comme un fichier déjà modifié.

L’exécution des tests fournit enfin un retour. La commande, son état de sortie et le détail des cas comptent. Une commande qui ne trouve aucun test ne vérifie pas les six cas du brief, même si elle termine rapidement. Il faut lire le résultat en tenant compte de ce qui a été réellement lancé.

Le dessin est un guide de ces étapes, pas une capture d’un appel de modèle particulier. Le laboratoire, lui, contient des fichiers et des journaux Python exécutés pour préparer le cours. Vous pourrez utiliser ces repères pour examiner votre propre session et comparer ce qu’elle a fait à ce qui était attendu.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Kiro Crew — Chat](https://kiro.dev/docs/crew/chat/) — Documentation consultée le 3 décembre 2026. Fichiers, contexte affiché, messages et outils de conversation.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 08 — Un outil en erreur apporte une information

Un chemin faux, une commande absente et un test en échec ne signifient pas la même chose.

La suite utile dépend du résultat : corriger le chemin, préparer l’environnement ou examiner le comportement du code.

### Narration

Une erreur d’outil n’est pas toujours un échec du modèle. Elle peut aussi signaler un problème de chemin, d’environnement ou d’accès. L’important est de lire ce résultat correctement et de choisir une suite adaptée.

Si le fichier est introuvable, il faut vérifier le chemin et le projet. Peut-être que le laboratoire a été copié sous un autre nom. L’agent peut chercher dans le dossier autorisé ou demander où se trouve le fichier. Il ne doit pas continuer à décrire un contenu qu’il n’a pas reçu.

Si Python n’est pas disponible, la commande de test ne peut pas être exécutée telle quelle. Cela ne dit pas encore que les tests échouent ou que le code est faux. Il faut identifier l’environnement disponible et expliquer la validation qui reste à faire. La bibliothèque de test du laboratoire ne demande pas de paquet supplémentaire, mais elle demande un interpréteur Python.

Si un test échoue, la situation est encore différente. Le programme a été exécuté et le résultat n’a pas satisfait un contrôle. Il faut examiner le cas, la valeur attendue et ce qui s’est produit. Dans notre changement, les nouveaux tests négatifs doivent d’abord échouer sur le code actuel ; c’est une observation utile avant la correction.

Une permission refusée demande aussi d’être reconnue comme telle. Répéter une commande sous plusieurs formes ne constitue pas une validation. Il faut soit adapter la tâche à ce qui est autorisé, soit faire préciser l’accès nécessaire par la personne responsable. Le résultat doit rester lisible dans le compte rendu.

Nous pouvons donc préparer une petite règle de conduite : lire le retour, identifier le type de problème et choisir la prochaine étape en fonction de ce fait. Cette méthode évite de demander au modèle de simplement essayer plus fort, alors que le prochain progrès dépend d’un fichier, d’un outil ou d’une décision précise.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Kiro — Permissions](https://kiro.dev/docs/permissions/) — Documentation consultée le 3 décembre 2026. Périmètres, autorisations et comportement selon la configuration.

## 09 — Une nouvelle session ne reprend pas tout automatiquement

Le contexte de session, les fichiers de projet et la mémoire durable sont trois choses différentes.

Une reprise fiable indique le dossier, la règle de travail, les fichiers changés et le dernier résultat vérifié.

### Narration

Vous interrompez l’exercice, puis vous ouvrez un nouvel onglet. Est-ce que l’agent connaît exactement tout ce qui s’est passé dans la première session ? Il ne faut pas le supposer. L’application peut partager certaines informations durables sans transmettre l’intégralité de la conversation active.

Le contexte de session contient les échanges disponibles pour ce travail. Il peut évoluer, être résumé ou être remplacé selon le moteur et la longueur de la discussion. Il ne constitue donc pas une archive parfaite de chaque détail utile. Les éléments importants doivent rester retrouvables ailleurs lorsque la tâche le demande.

Les fichiers du projet portent l’état concret du code. Si une modification a été appliquée, une nouvelle lecture et un diff permettent de l’examiner. Les fichiers ne racontent pas forcément pourquoi une décision a été prise. C’est le rôle du brief, des tests et d’un compte rendu de garder ce lien.

La mémoire durable de l’application peut fournir des préférences ou des résumés à une autre session. Son périmètre et son contenu dépendent de la configuration. Elle peut aider à reprendre, mais elle ne doit pas être confondue avec le retour exact d’une commande qui vient d’être exécutée.

Un bon point de reprise reste court et précis. Indiquez le dossier, le changement demandé, les fichiers touchés et le dernier contrôle effectué. Si un test échoue encore, notez son cas. La personne ou l’agent qui reprend peut ainsi vérifier l’état actuel au lieu de reconstruire toute l’histoire à partir d’une formule comme presque terminé.

Pour notre laboratoire, ces éléments tiennent dans le brief, le diff et la sortie des tests. La prochaine leçon les utilisera pour suivre une modification complète. Avant cela, voyons comment distinguer une action effectivement exécutée d’un résultat que l’on accepte pour la suite du travail.

### Sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro — Steering](https://kiro.dev/docs/steering/) — Documentation consultée le 3 décembre 2026. Consignes de projet et modes d’inclusion ; ne remplace pas un contrôle d’accès.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 10 — Exécuter n’est pas encore accepter le résultat

Une action peut réussir techniquement tout en produisant un mauvais changement. Un test peut s’exécuter sans couvrir le besoin.

La revue relie le diff, les cas contrôlés et la règle métier avant de décider de garder le résultat.

### Narration

Une commande a terminé avec succès. Pouvons-nous dire que tout le travail est réussi ? Pas encore. Il faut savoir quelle commande a été exécutée et si son résultat répond au besoin que nous avions défini.

Une lecture réussie apporte le contenu d’un fichier. Elle ne prouve pas que l’agent a tiré la bonne conclusion. Une écriture réussie change un fichier. Elle ne prouve pas que le changement est correct. Ces opérations fournissent des faits utiles, mais la tâche demande encore de les relier aux critères attendus.

Un test vert concerne les cas qu’il exécute. Dans notre laboratoire, les quatre tests de départ réussissent alors que la règle des quantités négatives manque. Cela ne rend pas les tests inutiles ; cela montre simplement qu’ils ne couvrent pas encore le nouveau besoin. Nous ajouterons les cas qui permettent de voir cet écart.

La revue du diff cherche autre chose. Elle permet de vérifier l’étendue du changement, la condition ajoutée et les effets non demandés. Une correction qui refuse aussi zéro ne respecte pas le brief, même si elle paraît simple. Les tests et la revue apportent donc des contrôles complémentaires.

Accepter le résultat signifie décider que les éléments disponibles suffisent pour la prochaine étape. Dans cet exercice, la prochaine étape est une revue de la petite modification. Dans un vrai projet, d’autres contrôles peuvent être nécessaires avant une livraison. Le cours ne transforme pas le succès d’une commande en autorisation universelle de publier.

Nous pouvons maintenant relire une session avec trois questions : qu’a demandé l’agent, qu’est-ce qui a été exécuté, et qu’avons-nous réellement vérifié ? Ce repère simple évite beaucoup de confusion. Utilisons-le pour préparer votre propre session guidée sur le laboratoire.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 11 — Démarrer une session sans lancer tout le changement

Premier message proposé : lire le brief, la fonction et les tests ; reformuler la règle ; proposer un plan court ; attendre avant de modifier.

Ce message permet de vérifier le projet, le contexte et les capacités avant d’exécuter la suite.

### Narration

Nous avons les repères nécessaires pour commencer une session guidée. Vous pouvez d’abord faire une étape de lecture sans demander la modification complète. Cela permet de vérifier le projet et les informations reçues avant de passer au code.

Ouvrez votre copie de travail dans une session Crew. Le premier message peut demander de lire le brief, total.py et test_total.py. Demandez ensuite de reformuler la règle des quantités négatives, le cas zéro à préserver et les limites du changement. Précisez que cette première étape ne demande pas encore d’écrire dans les fichiers.

Observez les retours des outils. Les lectures ont-elles réussi ? Le chemin correspond-il à la copie choisie ? L’agent décrit-il le bon code et les cas du brief ? Si une réponse manque de précision, corrigez l’écart concret plutôt que d’ajouter beaucoup de consignes générales.

Examinez le plan proposé. Il devrait prévoir les tests manquants, une petite modification et une validation. Il n’a pas besoin de réorganiser tout le projet. Si une étape dépasse le besoin, faites préciser son intérêt avant de poursuivre. Vous gardez ainsi le lien entre le brief et les actions prévues.

Vous pouvez ensuite passer à la modification dans l’exercice de la 105. Les fichiers fournis permettent aussi de suivre le cours sans lancer d’agent : état de départ, tests supplémentaires, proposition incorrecte et correction finale. Les journaux Python montrent ce qui a été exécuté sur ces variantes.

Cette préparation peut sembler courte, mais elle donne une base solide pour travailler. La session, les fichiers et les critères sont identifiables. Les outils et leurs résultats sont visibles. Il nous reste à faire le changement et à décider si les preuves obtenues répondent réellement au besoin.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Kiro Crew — Chat](https://kiro.dev/docs/crew/chat/) — Documentation consultée le 3 décembre 2026. Fichiers, contexte affiché, messages et outils de conversation.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.

## 12 — Une routine simple pour suivre le travail

Avant : projet, agent, outils et critères. Pendant : appels, cibles et résultats. Après : diff, tests et limites.

La 105 applique cette routine au changement de la fonction de total, avec les fichiers et les résultats exécutés du laboratoire.

### Narration

Résumons la routine que vous pourrez utiliser sur votre propre travail. Elle ne dépend pas d’un produit de modèle particulier. Elle dépend surtout de la clarté du besoin et de la possibilité de retrouver les actions et leurs résultats.

Avant la tâche, vérifiez le projet et l’agent choisis. Le brief doit être disponible. Les outils nécessaires doivent exister et disposer d’un accès adapté. Il faut aussi savoir ce que l’on attend à la fin : une proposition, une modification prête à relire ou une autre forme de livrable.

Pendant la tâche, regardez les opérations utiles. Quel fichier a été lu ? Quelle commande a été lancée ? Dans quel dossier ? Quel retour a-t-elle produit ? Vous n’avez pas besoin de lire chaque détail de calcul du modèle pour retrouver les faits qui comptent.

Après la tâche, examinez le diff et les contrôles. Les cas du brief sont-ils couverts ? Le résultat a-t-il été exécuté ou seulement proposé ? Qu’est-ce qui reste à vérifier ? Un compte rendu court doit permettre de répondre à ces questions sans reconstruire toute la conversation.

Cette routine aide aussi lorsque vous changez de moteur d’agent. Le produit peut présenter les actions autrement ou offrir d’autres capacités. Vous pouvez comparer les mêmes points concrets : fichiers, opérations, résultats et contrôles. Cela évite de juger seulement la fluidité de la conversation ou la qualité du discours final.

Nous sommes maintenant prêts pour une modification complète. Dans la 105, nous partirons du code et de ses tests existants. Nous ajouterons les cas qui montrent le besoin, nous examinerons une proposition trop large sur zéro, puis la correction attendue. Vous pourrez lire les preuves fournies ou refaire les commandes dans votre propre copie. Le but sera de savoir pourquoi on garde le changement, pas seulement de voir du code apparaître.

### Sources

- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## Exercices facultatifs

### L’agent écrit « fichier vérifié », mais l’outil répond « introuvable ». Que retenez-vous ?

La lecture n’a pas fourni le contenu ; il faut corriger le chemin.

Il faut retrouver une lecture réussie du bon fichier.

### Une réponse contient un bloc de code. Qu’est-ce que cela suffit à établir ?

Une proposition de code est présente.

Le bloc peut être une proposition ; il ne prouve pas une modification appliquée.

### La commande Python est absente. Quelle formulation est correcte ?

Les tests n’ont pas pu être exécutés dans cet environnement.

Le blocage porte sur l’outil d’exécution, pas encore sur le résultat des tests.

### Les quatre tests existants sont verts avant le changement. Peut-on en déduire que les quantités négatives sont refusées ?

Non, il faut des cas qui contrôlent cette règle.

Le laboratoire montre précisément cette différence de couverture.

## Glossaire

- **Session** : Conversation de travail avec son projet, son agent et son contexte.
- **Harness** : Programme qui organise la boucle d’un agent autour du modèle et des outils.
- **Runtime** : Programme en cours d’exécution qui fait fonctionner les opérations de l’agent.
- **Outil** : Fonction qui lit, cherche, écrit ou exécute une opération concrète.
- **MCP** : Model Context Protocol : échanges entre applications, outils et données.
- **Steering** : Consignes de projet chargées selon la configuration et le moteur.
- **Trace** : Suite d’événements permettant de retrouver les appels, leurs arguments et leurs résultats.
- **Autorisation** : Droit d’exécuter une action dans un périmètre donné ; distinct de l’acceptation du résultat.

## Registre des sources

- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.
- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro Crew — Chat](https://kiro.dev/docs/crew/chat/) — Documentation consultée le 3 décembre 2026. Fichiers, contexte affiché, messages et outils de conversation.
- [Kiro — Steering](https://kiro.dev/docs/steering/) — Documentation consultée le 3 décembre 2026. Consignes de projet et modes d’inclusion ; ne remplace pas un contrôle d’accès.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Kiro — Permissions](https://kiro.dev/docs/permissions/) — Documentation consultée le 3 décembre 2026. Périmètres, autorisations et comportement selon la configuration.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.
- [Model Context Protocol — Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Documentation consultée le 3 décembre 2026. Outils et données ; le protocole ne constitue pas un contrôle de sécurité complet.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
