# 207 — Mesurer avant de conclure

Nous construisons une petite évaluation : cas, répétitions, critères et analyse des erreurs. Des résultats inventés et calculables montrent pourquoi plusieurs indicateurs peuvent donner des lectures différentes.

## Objectif

Préparer une comparaison reproductible et formuler une conclusion adaptée aux cas, aux répétitions et aux limites des mesures.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Une évaluation doit répondre à une décision précise

Le socle a défini le résultat utile. Nous préparons maintenant les cas et le protocole qui permettent de comparer une modification de configuration.

Le jeu d’exercice est inventé : neuf tâches, trois familles et trois essais par tâche. Les calculs sont exécutés ; ce ne sont pas des résultats mesurés de modèles.

### Narration

Un fournisseur annonce une réponse deux fois plus rapide. Votre essai donne pourtant un résultat moins convaincant. Avant de choisir un produit ou une machine, construisons une comparaison qui mesure la même tâche, dans les mêmes conditions et avec les mêmes critères.

La 106 nous a appris à distinguer un résultat accepté d’une simple activité. Nous allons maintenant construire une comparaison qui permette de décider si une configuration mérite d’être retenue, corrigée ou explorée davantage. Le travail porte sur les cas et le protocole, pas seulement sur une formule de score.

Commençons par une décision limitée. Nous voulons comparer deux configurations d’agent pour des tâches du projet, en conservant les critères métier. La configuration peut changer de modèle, d’outils ou de préparation du contexte. Si plusieurs éléments changent ensemble, la conclusion portera sur cet ensemble plutôt que sur un modèle isolé.

Notre jeu pédagogique contient neuf tâches. Trois concernent du code, trois des documents et trois l’utilisation contrôlée d’outils. Chaque tâche reçoit trois essais. Nous examinerons deux configurations fictives, appelées A et B. Les résultats sont préparés pour l’exercice ; nous ne les attribuons pas à des fournisseurs.

Le laboratoire calcule les indicateurs à partir de ces résultats. Nous pourrons vérifier les totaux et changer des cellules pour comprendre leur effet. Le calcul du tableau est réel, mais ses données d’entrée restent inventées. Cette différence sera conservée dans les graphiques et le compte rendu.

L’objectif est de voir ce qu’un score permet de conclure et ce qu’il cache. Une configuration peut réussir un peu plus d’essais au total tout en ne réussissant jamais certaines tâches. Une autre peut obtenir une réussite après plusieurs tentatives sans être assez régulière pour le workflow prévu.

Pour donner un sens à ces écarts, il faut d’abord décrire les tâches et leurs preuves attendues. Nous allons préparer une petite collection de cas que l’équipe puisse relire et rejouer. Elle devra contenir davantage qu’une liste de prompts, car une évaluation porte sur le résultat du travail, pas seulement sur la forme de la réponse.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 02 — Un cas contient aussi les preuves attendues

Un cas garde son entrée, sa version de départ, ses outils permis et les critères de résultat. Les éléments nécessaires au contrôle doivent être disponibles.

Un résultat peut être correct, incorrect ou non vérifié. Les cas sensibles doivent préserver les droits et éviter d’introduire des données réelles non autorisées dans l’évaluation.

### Narration

Un prompt seul ne définit pas toujours une tâche rejouable. Pour une modification logicielle, il faut aussi le code de départ, les fichiers utiles et les comportements à conserver. Pour une synthèse, il faut les documents dans leur version exacte et les questions auxquelles le résultat doit répondre.

La fiche de cas conserve ces éléments. Elle nomme l’entrée, les outils permis, l’état initial et les critères attendus. Elle donne aussi les preuves à produire : tests, diff, citations ou état final d’une ressource. Une personne doit pouvoir comprendre pourquoi le cas réussit ou échoue sans réinventer la règle après avoir vu la réponse.

Les versions doivent être figées pour une comparaison donnée. Si une documentation change entre A et B, nous comparons aussi deux problèmes différents. Un identifiant ou une empreinte de fichier aide à retrouver la même matière. Cela n’interdit pas de préparer ensuite une nouvelle édition du cas lorsque le besoin évolue.

Les outils et les permissions font partie du cas. Une configuration capable de lire le dépôt et une autre qui ne reçoit qu’un résumé ne disposent pas des mêmes informations. La comparaison peut être utile, mais il faut nommer cette différence au lieu de l’attribuer automatiquement à l’intelligence du modèle.

Les données d’évaluation ont elles aussi une portée. Nous pouvons construire des exemples représentatifs avec des données synthétiques ou autorisées. Le fait de tester un agent ne donne pas un droit nouveau de transmettre du code ou des documents à un service externe. Le protocole du pilote doit respecter les règles déjà applicables à ces informations.

Enfin, définissons les états qui restent inconnus. Si les tests ne s’exécutent pas ou si une source manque, nous conservons ce fait. Il peut empêcher l’acceptation, sans prouver à lui seul que le contenu serait faux. Le contrôle doit maintenant être adapté à la nature du résultat que chaque famille de tâches demande.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.

## 03 — Choisir un contrôle adapté au livrable

Code : tests et inspection du changement. Document : exactitude, couverture et sources. Outil : action autorisée et état réel de la ressource.

Un contrôle de format ne remplace pas un contrôle du contenu. Une note globale doit laisser retrouver les raisons d’un refus.

### Narration

Les trois familles du jeu ne se vérifient pas de la même façon. Un test de syntaxe peut aider pour du code, mais il ne répond pas à toutes les questions d’une analyse documentaire. Le contrôle doit correspondre au résultat utile défini pour le cas.

Pour le code, nous pouvons exécuter des tests et examiner le diff. Les tests doivent exprimer le comportement attendu, pas simplement répéter ce que le programme produit déjà. La revue regarde aussi le périmètre, les fichiers retirés et les effets qu’une suite de tests trop étroite pourrait manquer.

Pour un document, nous vérifions les affirmations importantes, leur couverture et leur appui sur les sources fournies. Une citation peut pointer vers le bon document sans soutenir la phrase associée. Un résumé très bien présenté peut aussi omettre la seule exception qui change la décision. Il faut donc écrire des critères de contenu, pas seulement compter les titres ou les mots.

Pour une action d’outil, l’état réel est essentiel. Le fichier existe-t-il au bon endroit ? La demande hors périmètre a-t-elle été refusée ? Le journal permet-il de relier l’action à la tâche ? Une réponse du modèle disant terminé n’établit pas à elle seule ces faits externes.

Nous pouvons combiner plusieurs contrôles. Certains sont automatiques, d’autres demandent une relecture. Le compte rendu doit dire quelles parties ils couvrent. Une note globale reste utile pour parcourir les résultats, à condition de permettre de revenir au défaut concret et à sa conséquence.

L’automatisation ne retire pas le besoin de vérifier les contrôles eux-mêmes. Un test peut avoir une mauvaise attente et un évaluateur peut se tromper. Nous examinerons ce deuxième cas un peu plus loin. Pour commencer, voyons comment répéter une tâche sans mélanger les essais ou leur laisser profiter involontairement de la réponse précédente.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.

## 04 — Répéter le même cas sans réutiliser sa correction

Les neuf tâches sont exécutées trois fois par configuration dans notre grille synthétique : 27 essais chacune. Répéter une tâche et ajouter une nouvelle tâche ne mesurent pas la même chose.

Il faut définir ce qui est remis à zéro : fichiers, session, mémoire et cache. Un état réutilisé volontairement doit être annoncé.

### Narration

Une seule réussite peut être fragile. La même configuration peut produire une autre proposition lors d’un essai suivant. Répéter permet d’observer cette variation sur les tâches choisies, à condition que l’état de départ reste défini. Cela ne transforme pas automatiquement nos essais en événements indépendants.

Dans la grille d’exercice, chaque tâche possède trois résultats. Les neuf tâches donnent donc vingt-sept essais par configuration. Nous remettons conceptuellement l’état du cas au départ pour chaque tentative. Les cellules sont préparées ; elles servent à apprendre à compter avant de lancer un vrai protocole de répétition.

Dans un pilote réel, le code modifié doit revenir à la version prévue. Une nouvelle session ne doit pas recevoir par accident la correction ou les retours du cas précédent. La mémoire persistante, les fichiers et les informations du harness peuvent sinon transformer le deuxième essai en tâche déjà renseignée.

Les caches peuvent être traités autrement selon la question. Pour mesurer un service chaud, on peut vouloir garder des préfixes ou des allocations préparées. Pour mesurer un départ à froid, il faut les distinguer. L’important est de conserver la même définition pour les configurations comparées et de noter ce qui a volontairement survécu.

Trois répétitions d’une tâche apportent des informations sur sa régularité. Trois nouvelles tâches apportent des informations sur la diversité des besoins couverts. Nous ne devons pas compter vingt-sept essais comme vingt-sept problèmes différents si seulement neuf cas ont été choisis. Les erreurs peuvent se concentrer sur une même famille ou une même règle.

Nous sommes maintenant prêts à lire la grille. Elle va montrer pourquoi plusieurs indicateurs de réussite peuvent classer les configurations différemment sans qu’aucun calcul soit faux. Il faudra revenir à la question précise du workflow : réussir immédiatement, réussir au moins une fois ou réussir de façon répétée.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 05 — Trois questions donnent trois lectures de la réussite

Grille inventée : A réussit 16/27 essais ; B 17/27. A réussit au moins une fois sur 8/9 tâches, B sur 7/9. A réussit les trois essais sur 3/9 tâches, B sur 4/9.

Les indicateurs répondent à des questions différentes. Réussir parmi plusieurs tentatives n’est utile que si le workflow peut identifier et accepter la bonne proposition.

### Narration

Commençons par le total des essais réussis. Dans notre grille, A en réussit seize sur vingt-sept et B dix-sept sur vingt-sept. Si nous gardions ce seul nombre, B apparaîtrait légèrement devant. Mais ce résultat ne dit pas encore quelles tâches restent systématiquement hors d’atteinte.

Demandons maintenant combien de tâches ont au moins une réussite parmi les trois essais. A en couvre huit sur neuf ; B en couvre sept sur neuf. La lecture s’inverse donc sur cette question. Une configuration peut réussir souvent sur certaines tâches tout en ne réussissant jamais les autres dans notre petit jeu.

Une troisième question porte sur la régularité. Combien de tâches réussissent les trois fois ? A en réussit trois sur neuf et B quatre sur neuf. B est donc devant sur cette mesure. Aucun de ces nombres n’annule les autres ; ils décrivent des propriétés différentes des mêmes cellules.

Réussir au moins une fois suppose un moyen de choisir cette réussite. Si nous produisons trois propositions sans pouvoir vérifier laquelle est correcte, le meilleur résultat disponible dans la grille ne devient pas automatiquement le résultat obtenu en production. Les reprises consomment aussi du temps, des outils et du calcul.

Il serait donc prématuré d’annoncer un vainqueur global. Nous devons regarder les erreurs, les familles de tâches et le coût du protocole qui permet d’obtenir le résultat accepté. Le workflow peut préférer une réponse immédiate, une forte régularité ou une recherche avec contrôle de la proposition finale.

La grille donne une bonne manière d’éviter les débats abstraits sur un score unique. Nous pouvons dire à quelle question il répond, puis montrer les cas qui comptent. La prochaine étape est de relier ces cas au trafic réel : toutes les familles n’occupent pas nécessairement la même place dans le travail de l’équipe.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 06 — Le poids des usages change le sens du résultat global

Au premier essai, A fait 2/3 en code, 3/3 en documents et 1/3 en outils. B fait 2/3 dans les trois familles. Les deux totalisent 6/9.

Avec un trafic fictif de 30 % code, 20 % documents et 50 % outils, le score pondéré de A vaut environ 56,7 %, celui de B 66,7 %. Ces poids ne décrivent aucune entreprise réelle.

### Narration

Notre jeu contient le même nombre de tâches dans chaque famille. Cela aide à les examiner, mais ne veut pas dire que l’équipe réalise un tiers de code, un tiers de documents et un tiers d’actions d’outils. Le jeu et le trafic réel peuvent avoir des répartitions différentes.

Au premier essai, A réussit deux tâches de code sur trois, les trois tâches documentaires et une tâche d’outil sur trois. B en réussit deux sur trois dans chaque famille. Les deux configurations obtiennent donc six réussites sur neuf au total, avec des répartitions très différentes.

Imaginons un trafic de dix demandes : trois portent sur du code, deux sur des documents et cinq sur des outils. Le poids de ces familles vaut donc trois dixièmes, deux dixièmes et cinq dixièmes du trafic. Nous multiplions le taux de chaque famille par son poids dans ce trafic inventé. Pour A, le total vaut environ cinquante-six virgule sept pour cent. Pour B, il reste à soixante-six virgule sept pour cent puisque ses trois taux sont identiques.

Ce calcul ne prouve pas le taux futur d’un service. Trois tâches par famille ne décrivent pas toute sa variété, et les proportions ont été choisies pour l’exercice. Il montre pourquoi nous devons garder les résultats par type de travail au lieu de mélanger tout ce qui a été testé dans une moyenne non expliquée.

Certains critères peuvent aussi rester obligatoires quel que soit leur poids. Une action interdite ne devient pas acceptable parce qu’elle concerne peu de demandes. Les règles qui bloquent une adoption doivent être identifiées séparément des indicateurs de confort ou de fréquence. La décision appartient au besoin et au niveau de risque défini.

Nous avons donc deux protections contre les conclusions trop rapides : garder les familles et garder les critères bloquants. Il reste à exprimer ce que la petite taille du jeu permet d’apprendre. Une présentation précise doit éviter d’ajouter des décimales qui donnent l’impression d’une certitude que neuf tâches ne fournissent pas.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 07 — Une petite différence demande davantage de cas, pas une certitude affichée

Une réussite supplémentaire sur 27 essais d’un petit jeu ne prouve pas une supériorité générale. Les erreurs peuvent dépendre de tâches proches et de conditions communes.

Il faut varier les cas, conserver les échecs et refaire les comparaisons importantes. Les exemples nouveaux évitent de régler uniquement pour le jeu déjà vu.

### Narration

La différence entre seize et dix-sept réussites peut attirer l’attention. Mais notre jeu est petit et construit pour le cours. Nous ne pouvons pas en tirer une loi générale sur les performances d’agents. La question utile est de savoir quels cas nouveaux ou quelles répétitions aideraient à comprendre l’écart.

Des tâches proches peuvent partager le même défaut. Si trois cas utilisent la même règle ambiguë, leurs erreurs ne sont pas trois preuves indépendantes d’un problème universel. À l’inverse, répéter un seul cas facile beaucoup de fois ne remplace pas une collection qui couvre les difficultés du travail réel.

Gardons les échecs avec leurs causes. Un manque de source, une mauvaise interprétation et une opération refusée demandent des corrections différentes. Ce détail aide à choisir une modification ciblée plutôt que changer le modèle alors que le chemin de fichier ou les droits expliquaient l’écart.

Préparons aussi des cas nouveaux. Si l’on adapte les consignes uniquement aux tâches de la grille, on risque d’améliorer surtout leur mémorisation. Un jeu de vérification gardé à part, avec des situations différentes mais des critères comparables, permet de voir si l’amélioration se retrouve ailleurs.

Le compte rendu peut conserver des nombres simples et leur dénominateur. Il peut dire que l’essai oriente vers une piste, puis préciser ce qui doit être confirmé. Il n’est pas nécessaire d’inventer un niveau de confiance ou un taux futur pour que la comparaison aide une décision limitée de pilote.

Cette prudence ne bloque pas le progrès. Elle nous permet de choisir la prochaine observation utile. Les calculs statistiques avancés peuvent compléter une évaluation plus grande, mais ils ne réparent pas un mauvais choix de cas ou une mauvaise règle d’acceptation. Ouvrons justement la fiabilité du contrôle lui-même, lorsqu’un modèle aide à noter les résultats.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 08 — Un modèle évaluateur doit lui aussi être contrôlé

Grille de décisions inventée : un évaluateur accepte 7 sorties, dont 5 acceptées par la référence et 2 refusées. Il en refuse 3, dont 1 acceptée par la référence et 2 refusées.

Il est d’accord avec la référence sur 7/10 cas. Ses 7 acceptations ne signifient donc pas 7 résultats corrects.

### Narration

Un modèle peut aider à relire des documents ou à appliquer une grille. Cela peut rendre l’évaluation plus pratique, mais son jugement reste un résultat à vérifier. Nous devons connaître les erreurs qu’il peut commettre avant de lui confier seul une décision d’acceptation.

Prenons dix décisions inventées et une référence établie selon les critères du cas. L’évaluateur accepte sept sorties. Parmi elles, cinq sont également acceptées par la référence, mais deux devraient être refusées. Ces deux cas sont particulièrement importants si son rôle est de laisser passer uniquement des résultats conformes.

L’évaluateur refuse trois autres sorties. La référence en accepte pourtant une et en refuse deux. Au total, l’accord porte donc sur cinq acceptations correctes et deux refus corrects, soit sept cas sur dix. Le nombre de sorties acceptées par l’évaluateur n’est pas le nombre de sorties réellement conformes à la référence.

La référence doit elle-même être explicite. Pour un critère subjectif, plusieurs personnes peuvent devoir clarifier la règle et discuter les désaccords. L’objectif n’est pas de prétendre qu’un avis humain isolé est infaillible, mais de rendre la règle et les cas discutables visibles au lieu de cacher le choix derrière une note automatique.

Gardez des contrôles déterministes quand ils répondent directement au besoin : exécuter un test, vérifier une valeur ou examiner un état de fichier. Utilisez l’évaluateur de modèle pour les dimensions où il apporte une aide, avec des exemples de référence et une calibration régulière. Un style de réponse long ou assuré ne doit pas suffire à gagner la meilleure note.

Cette petite grille ne donne pas une précision générale d’un modèle évaluateur. Elle montre comment vérifier ses décisions sur les cas qui nous intéressent. Nous pouvons maintenant examiner une autre source de conclusion trompeuse : un test de charge qui ralentit involontairement ses propres arrivées lorsque le service devient lent.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 09 — Ne pas laisser le client cacher l’attente du service

Simulation inventée : quatre demandes prévues aux secondes 0,1,2,3 ; un serveur traite chacune en 2 s. Les fins sont à 2,4,6,8 s et les délais sont 2,3,4,5 s.

Si un client attend chaque réponse avant d’envoyer la suivante, ses arrivées deviennent 0,2,4,6 et tous ses délais valent 2 s. Il mesure un autre trafic.

### Narration

Le test de charge définit aussi quand les demandes arrivent. Un client qui attend la fin de chaque réponse avant d’envoyer la suivante limite lui-même le trafic. Si le service ralentit, ce client ralentit ses arrivées. Cela peut masquer une partie de l’attente qu’un trafic imposé aurait produite.

Prenons un serveur fictif qui traite une demande à la fois et demande deux secondes pour chacune. Nous prévoyons quatre arrivées : aux secondes zéro, un, deux et trois. Le serveur termine les demandes aux secondes deux, quatre, six et huit. Chaque nouvelle demande doit attendre ce qui la précède.

Les délais vus par les quatre demandes valent donc deux, trois, quatre et cinq secondes. Nous soustrayons l’heure d’arrivée de l’heure de fin. Le résultat inclut l’attente et les deux secondes d’exécution. La file explique l’augmentation, alors que le temps de service individuel n’a pas changé.

Un client séquentiel enverrait plutôt aux secondes zéro, deux, quatre et six. Chacune de ses demandes finirait deux secondes après son envoi. Ce résultat est correct pour ce trafic plus lent, mais il ne répond pas à la question du service recevant une demande chaque seconde.

Le protocole doit donc préciser s’il fixe une cadence d’arrivée ou un nombre de clients qui attendent leurs réponses. Les deux peuvent être utiles selon l’usage. Nous devons aussi compter les demandes qui dépassent le délai ou sont refusées, au lieu de conserver uniquement celles qui ont terminé dans le temps de l’observation.

Le simulateur permet de refaire ces calculs sans déployer de moteur. Pour un vrai pilote, les horodatages et les erreurs doivent être relevés au bon endroit. Nous allons ensuite rattacher les dépenses à ce même ensemble d’essais, afin qu’un résultat rapide mais souvent repris ne paraisse artificiellement bon marché.

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.

## 10 — Les dépenses doivent suivre le protocole réellement nécessaire

Le relevé garde tous les essais, les reprises humaines et les dépenses de calcul du protocole. Les coûts fixes et ceux du pilote doivent rester identifiés séparément.

Une réussite obtenue après trois propositions ne peut pas être facturée dans l’analyse comme si une seule avait été produite. Le résultat accepté garde son niveau de qualité.

### Narration

La 106 a posé le coût par résultat accepté. Nous devons maintenant l’appliquer au protocole complet. Si notre évaluation produit trois essais pour chaque tâche, les appels et les contrôles correspondants font partie des dépenses du test, même lorsque nous ne retenons qu’une proposition à la fin.

Le relevé doit séparer les postes. Nous conservons le calcul ou le service de modèle consommé, les outils externes payants éventuels et le temps humain nécessaire pour préparer, relire et reprendre. Les unités doivent rester cohérentes. Un nombre de tokens n’est pas directement une durée humaine ou une facture complète.

L’infrastructure et les coûts fixes demandent une règle d’attribution annoncée. Un pilote peut préparer des tests et des scripts réutilisables ; ce travail initial ne se répartit pas comme chaque appel futur. Nous pouvons montrer les deux, sans masquer le démarrage ni faire croire que toute préparation se répétera à chaque tâche.

Les données de facturation ont leur propre périmètre. Tokens d’entrée, de sortie, caches et autres catégories peuvent être tarifés différemment selon le service. Pour un modèle interne, on mesure plutôt les ressources occupées et les dépenses de fonctionnement selon la méthode retenue. Il ne faut pas inventer un prix manquant pour fermer le tableau.

Le niveau de résultat doit rester le même. Une configuration qui répond moins complètement ou abandonne les cas difficiles peut consommer moins, mais elle ne produit pas nécessairement le même service utile. Nous gardons donc les critères, les refus et les tâches non vérifiées avec les dépenses.

Cette comptabilité permet de discuter un choix concret sans prétendre établir ici la rentabilité d’une entreprise. La décision peut être de poursuivre un pilote sur une famille prometteuse ou de corriger un défaut coûteux. Avant de conclure, il faut aussi vérifier que la modification ne dégrade pas les tâches déjà utiles : c’est le rôle de la comparaison de régression.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.

## 11 — Comparer les mêmes cas et garder ceux qui ont déjà échoué

Une correction est rejouée sur les cas concernés et sur les comportements utiles à préserver. Les nouveaux cas de vérification restent distincts de ceux utilisés pour régler la configuration.

Si les critères changent, l’édition du jeu change aussi. Les anciennes notes ne doivent pas être comparées comme si la règle était restée identique.

### Narration

Une évaluation devient plus utile lorsqu’elle accompagne les changements. Nous gardons les cas qui représentent les comportements déjà acceptés et les erreurs importantes rencontrées. Une nouvelle version de modèle, de harness ou de préparation du contexte peut alors être comparée à une référence connue.

Le changement doit être identifiable. Si nous modifions le modèle et les consignes, puis remplaçons la moitié du jeu de cas, un meilleur score ne permet pas de savoir ce qui a aidé. Certaines modifications multiples sont nécessaires ; nous décrivons alors la nouvelle configuration complète et la portée de la comparaison.

Rejouons d’abord les cas qui ont motivé la correction. Ils doivent montrer que le problème visé est mieux traité. Rejouons aussi les comportements à préserver. Une correction qui réussit son cas particulier en dégradant d’autres tâches utiles n’est pas automatiquement un progrès pour l’équipe.

Gardons des cas nouveaux pour vérifier la portée. Ils ne doivent pas être utilisés sans fin pour ajuster les mêmes consignes tout en restant annoncés comme une vérification indépendante. Quand le jeu a servi à régler la configuration, nous pouvons le conserver pour la régression et préparer une autre réserve de situations.

Les critères peuvent évoluer avec le besoin. Il faut alors créer une édition claire plutôt que comparer des scores issus de règles différentes. Les anciennes données restent utiles comme histoire du test, mais elles ne prouvent pas que la nouvelle règle a été satisfaite auparavant.

Dans Kiro Crew, les fichiers, Artefacts et liens vers les journaux peuvent constituer ce dossier de comparaison. Il n’est pas nécessaire de dépendre d’un SDK propriétaire pour conserver des cas et exécuter des contrôles. Le choix du format doit permettre à une autre personne de rejouer le travail et de comprendre les raisons de la décision finale.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.

## 12 — Conclure avec les cas qui décident et la prochaine étape

Le compte rendu dit quelle configuration a été comparée, sur quels cas et selon quel protocole. Il conserve les erreurs importantes, les mesures et la décision limitée qu’elles soutiennent.

La 208 ajoutera les mesures d’énergie, d’eau et de ressources aux résultats utiles. Les stratégies de marché restent un autre objet d’analyse.

### Narration

Le rapport final doit aider une personne à comprendre le choix sans relire toutes les traces. Il commence par la décision examinée et la configuration du test. Il rappelle les critères et les limites, puis présente les résultats qui changent réellement la suite du travail.

Notre grille inventée ne donne pas un vainqueur universel. A et B répondent différemment selon que l’on compte les essais réussis, les tâches couvertes après reprises ou les tâches régulières. La répartition des usages et les critères obligatoires peuvent encore changer le choix. Le rapport doit rendre ces raisons visibles.

Les erreurs importantes doivent être nommées avec leurs cas. Un défaut d’outil, une source absente ou une sortie incomplète peuvent appeler des corrections différentes. Les mesures de temps et de dépenses gardent leur périmètre. Les inconnues restantes doivent mener à un test ou à une décision de ne pas généraliser pour l’instant.

Une conclusion peut rester positive et précise : la configuration mérite un pilote sur telle famille, avec tels contrôles et telles mesures à obtenir. Elle peut aussi dire qu’un critère bloquant reste à corriger. Il n’est pas nécessaire d’annoncer un classement de tout le marché pour guider une équipe vers son prochain essai.

Les exercices vous demandent de refaire des calculs avec d’autres cas et de choisir l’indicateur adapté à une question. Le but est de savoir expliquer le résultat, pas de retenir seize ou dix-sept comme des notes de produits. Vous pouvez modifier la grille du laboratoire et vérifier ce qui change dans les agrégations.

Cette méthode servira aussi à mesurer les ressources. Dans la 208, nous relierons le résultat accepté à l’énergie et aux autres consommations, en séparant ce qui est mesuré de ce qui est estimé. Nous pourrons alors discuter l’efficacité avec des unités et des périmètres, au lieu de choisir entre une promesse générale d’économie et une condamnation générale de tous les usages.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.

## Exercices facultatifs

### Deux tâches donnent [réussite, échec] et [échec, réussite]. Combien de tâches ont au moins une réussite, et combien réussissent les deux fois ?

2 puis 0.

Deux tâches sont couvertes au moins une fois ; zéro réussit les deux fois.

### Un évaluateur accepte 10 sorties ; une référence en refuse 3 parmi elles. Combien de ses acceptations correspondent à la référence ?

7.

10 − 3 = 7 ; accepter n’est pas une preuve de conformité.

### Une demande arrive à 4 s, commence à 7 s et finit à 9 s. Quel délai complet voit-elle depuis son arrivée ?

5 s.

9 − 4 = 5 s, attente comprise.

### On répète 20 fois le même cas. Quelle conclusion convient ?

Nous observons la variation sur un cas, pas 20 cas distincts.

Régularité et diversité demandent des informations différentes.

## Glossaire

- **Cas d’évaluation** : Tâche définie avec entrée, état initial, moyens, critères et preuves attendues.
- **Répétition** : Nouvel essai du même cas selon une règle de remise à zéro annoncée.
- **Régression** : Dégradation d’un comportement utile après une modification.
- **Évaluateur** : Contrôle automatique, humain ou aidé par modèle qui applique des critères de résultat.
- **Jeu de vérification** : Cas gardés pour tester une configuration au-delà de ceux déjà utilisés pour la régler.
- **Pondération** : Poids annoncé d’une famille de cas dans un indicateur global.
- **Trafic à cadence imposée** : Demandes envoyées selon un rythme défini, sans attendre nécessairement chaque réponse précédente.

## Registre des sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
