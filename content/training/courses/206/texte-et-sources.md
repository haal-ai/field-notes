# 206 — Harness, contexte, mémoire, MCP et ACP

Nous ouvrons ce qui entoure le modèle dans un agent : préparation du contexte, appels d’outils, mémoire, contrôles et reprise. Kiro Crew sert de point de repère, sans attribuer les mêmes garanties à tous ses moteurs.

## Objectif

Distinguer les responsabilités de la surface, du harness, du modèle et des outils, puis suivre une action avec son contexte et ses contrôles.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Le harness transforme une proposition du modèle en travail suivi

La surface présente la conversation. Le harness prépare les appels au modèle, traite ses propositions d’outils, récupère les résultats et poursuit la boucle.

Le modèle ne réalise pas seul les opérations externes. Le moteur d’agent et les intégrations exécutent les actions selon leurs capacités et contrôles.

### Narration

L’agent retrouve un document, ouvre un fichier puis propose une modification. Qu’est-ce qui a réellement organisé ce travail ? Nous allons suivre une tâche pour distinguer le modèle, le harness, le contexte, la mémoire et les outils auxquels les protocoles donnent accès.

Cette branche repart des acquis de la 104. Nous savons suivre une action proposée et son résultat dans Kiro Crew. Ouvrons maintenant la couche qui prépare ces échanges. Cela permettra de comprendre ce qui change lorsque l’on remplace le modèle, le moteur d’agent ou une intégration.

La surface est l’interface avec laquelle la personne travaille. Elle affiche les messages, les fichiers et l’état du travail. Le modèle produit des sorties à partir du contexte reçu. Entre les deux, le harness organise les appels, les outils, les résultats et la poursuite de la tâche.

Le mot harness désigne cet environnement d’exécution de l’agent. Il peut inclure la boucle de décision, la préparation des messages, la gestion d’une session et l’intégration des contrôles. Les frontières exactes varient selon le produit. Il faut donc regarder quelle partie fait réellement une opération au lieu de tout appeler le modèle.

Une proposition d’outil passe par cette couche. Le modèle peut demander une lecture ou une commande avec des arguments. Un programme doit interpréter la proposition, vérifier ce qui est autorisé, lancer l’action si elle est permise et renvoyer un résultat. Le texte du modèle n’écrit pas de lui-même un fichier sur le disque.

Kiro Crew peut servir de surface commune avec plusieurs moteurs d’agent. Les intégrations et les responsabilités ne sont cependant pas toutes identiques entre ces moteurs. Le fait de voir le même écran ne prouve pas qu’un contrôle observe chaque appel de la même façon. Nous garderons cette distinction dans toute la leçon.

Nous allons utiliser une tâche simple : lire deux documents, préparer une synthèse dans un dossier de travail et rendre compte des vérifications. Le laboratoire fournira une boucle contrôlée qui illustre les décisions. Ce n’est pas une trace d’inférence d’un modèle ni une garantie de sécurité du produit ; c’est un moyen de comprendre où placer et vérifier les responsabilités.

### Sources

- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.
- [Agent Client Protocol — Tool calls](https://agentclientprotocol.com/protocol/v1/tool-calls) — Protocole v1 consulté le 3 décembre 2026 ; v2 indiqué séparément comme preview dans la documentation. L’agent exécute ses outils et informe le client ; ne pas supposer que tous les appels passent par une même barrière côté interface.

## 02 — Les résultats d’outils reviennent dans la décision suivante

Une boucle conserve le lien entre proposition, arguments, action et retour. Le résultat d’un outil peut être une valeur, un document ou une erreur.

Les opérations indépendantes peuvent parfois se chevaucher ; une modification qui dépend d’une lecture doit attendre le résultat de cette lecture.

### Narration

Ouvrons un tour de boucle. Le harness prépare les messages et décrit les outils disponibles selon l’interface attendue par le modèle. Le modèle répond avec du texte ou une proposition structurée. La suite dépend du type de sortie et de l’état du travail.

Une proposition d’outil contient une cible et des arguments. Le harness ou l’intégration associe un identifiant à l’appel, effectue les contrôles prévus, puis récupère le résultat. Ce retour doit rester relié à la bonne demande. Sans cette association, deux lectures ou deux commandes proches pourraient être confondues dans la suite.

Le résultat est réintroduit dans le contexte utile. Le modèle peut alors poursuivre à partir de ce qui a réellement été obtenu. Une erreur de fichier introuvable doit donc rester une erreur observée ; elle ne devient pas un document lu parce que le modèle avait prévu de le lire. La décision suivante doit utiliser le retour, pas seulement le plan initial.

Deux lectures indépendantes peuvent parfois être lancées ensemble. En revanche, écrire une synthèse qui dépend de leur contenu demande d’avoir reçu et examiné ces contenus. Le parallélisme doit respecter les dépendances. Il ne suffit pas d’activer plusieurs appels pour rendre tout le travail indépendant.

La boucle peut se répéter plusieurs fois. À chaque tour, nous devons pouvoir distinguer ce qui est proposé, ce qui a été autorisé, ce qui a été exécuté et ce que le retour établit. Ces états sont plus utiles pour l’observation que demander au modèle de produire un long récit de ses pensées.

Cette organisation rend le travail testable, mais elle dépend d’un contexte suffisamment bien préparé. Un outil mal décrit, une cible absente ou un résultat tronqué peuvent conduire à la mauvaise décision suivante. Regardons donc comment le harness construit ce contexte et ce qu’un remplacement de modèle doit préserver.

### Sources

- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.
- [Agent Client Protocol — Tool calls](https://agentclientprotocol.com/protocol/v1/tool-calls) — Protocole v1 consulté le 3 décembre 2026 ; v2 indiqué séparément comme preview dans la documentation. L’agent exécute ses outils et informe le client ; ne pas supposer que tous les appels passent par une même barrière côté interface.

## 03 — Changer de modèle ne se résume pas à changer une adresse

Le harness doit adapter format de messages, descriptions d’outils, parsing, limites et conventions de sortie au modèle servi.

Une interface commune facilite le remplacement, mais la qualité, les erreurs, les annulations et les fonctions utilisées doivent rester testées sur la nouvelle combinaison.

### Narration

Une surface ouverte peut permettre de choisir plusieurs fournisseurs de modèles. Pour que ce choix soit utile, il faut comprendre le contrat entre le harness et le service d’inférence. Une adresse compatible ne garantit pas que toutes les sorties auront la même forme et le même comportement.

Le modèle attend un format de conversation. Les rôles, les outils et leurs résultats doivent être représentés correctement. Certaines interfaces exposent aussi des sorties de raisonnement ou des contraintes de génération. Le harness doit interpréter la réponse sans mélanger un texte destiné à l’utilisateur et une proposition d’action.

Les descriptions d’outils influencent la décision. Le nom, les arguments et les résultats possibles doivent être compréhensibles. Un outil très large peut donner davantage de possibilités mais rendre le contrôle plus difficile. Un outil spécialisé peut limiter les erreurs de cible, à condition de correspondre au besoin.

Les limites du modèle et du service changent aussi le travail. La capacité de contexte, les paramètres réellement supportés et les règles de sortie doivent être connus. Un harness qui suppose une option disponible partout peut produire une erreur ou perdre silencieusement une partie de son intention sur un autre backend.

Le remplacement doit donc être exercé sur les fonctions importantes : recherche, lecture, proposition de changement, sortie structurée et arrêt. Nous gardons les mêmes critères métier puis relevons les adaptations nécessaires. Cela mesure une capacité de remplacement réelle, plutôt qu’un simple bouton de sélection dans l’interface.

Cette démarche soutient l’indépendance sans promettre une interchangeabilité parfaite. Le code de la surface, le harness et le service de modèle peuvent être plus ou moins remplaçables séparément. Pour les faire coopérer, le premier travail concret reste de construire un contexte qui contient les bonnes informations et respecte le budget disponible.

### Sources

- [Transformers — Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) — Documentation consultée le 3 décembre 2026. Rôles, marqueurs et format de conversation attendu par un modèle.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.

## 04 — Préparer un contexte qui laisse de la place à la sortie

Budget inventé : fenêtre totale 16000 tokens, dont 4000 réservés à la sortie ; il reste 12000 pour l’entrée. Système 2000 + historique 4000 + documents 5000 + tâche 1000 remplissent ce budget.

La tokenisation et la comptabilité exactes dépendent du modèle et du service. Le budget n’implique pas que toute information sera utilisée correctement.

### Narration

Le contexte n’est pas simplement tout ce que l’application possède. Le harness sélectionne ce qu’il transmet pour une décision : consignes, tâche, historique, résultats d’outils et documents. Le choix de ces éléments influence la qualité, le coût et la place restante pour la réponse.

Prenons une fenêtre fictive de seize mille tokens, avec quatre mille réservés à la sortie. Il reste douze mille tokens pour l’entrée sous cette règle de budget. Nous plaçons deux mille de consignes, quatre mille d’historique, cinq mille de documents et mille pour la tâche. La somme atteint exactement les douze mille prévus.

Ajouter dix mille tokens de documents ne tient plus dans ce budget. Le harness doit choisir une autre organisation : sélectionner des passages, chercher une information au moment utile, résumer une partie ou utiliser une configuration capable de traiter davantage. Il ne doit pas prétendre avoir transmis tout le contenu si une partie a été retirée.

Les comptes réels doivent utiliser le tokenizer et la définition du service. Certains champs ou tokens internes peuvent être comptés différemment selon l’interface. Notre exemple sert à poser les catégories et la réserve de sortie, pas à décrire une facture ou une limite universelle de modèle.

Une grande fenêtre n’assure pas non plus une bonne sélection. Un document périmé, une consigne contradictoire ou beaucoup de texte sans rapport peuvent détourner la réponse. Le bon contexte est celui qui apporte les informations nécessaires et leur origine, dans un format que le modèle et le harness traitent correctement.

Quand la conversation s’allonge, le système peut compacter son historique. Ce mécanisme évite de rejouer tous les détails mais peut en perdre. Nous allons regarder ce qu’il faut conserver pour reprendre une tâche sans transformer un résumé pratique en preuve que tout a été vérifié ou autorisé.

### Sources

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.
- [Transformers — Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) — Documentation consultée le 3 décembre 2026. Rôles, marqueurs et format de conversation attendu par un modèle.

## 05 — Compacter conserve une aide à la reprise, pas tous les faits

Un résumé de reprise devrait conserver objectif, état réel, décisions, erreurs et pointeurs vers les preuves. Les informations importantes peuvent devoir être relues.

La compaction ne modifie pas les poids du modèle et n’accorde aucun droit supplémentaire. Son comportement dépend du harness et de sa version.

### Narration

Compacter consiste à remplacer une partie du contexte détaillé par une représentation plus courte pour continuer le travail. Dans une conversation longue, cela peut préserver l’intention et les étapes utiles sans transmettre tous les messages à chaque décision. Mais ce raccourci demande de distinguer résumé et source.

Le résumé doit garder l’état réel du travail. Nous voulons savoir quel résultat est demandé, quels fichiers ont changé, quels contrôles ont été exécutés et ce qui reste inconnu. Une phrase comme presque terminé serait beaucoup moins utile qu’un pointeur vers le diff et le test qui échoue encore.

Une erreur ou une limite ne doit pas disparaître dans la compression. Si un outil n’a pas pu lire un document, le résumé doit le dire. Sinon, une reprise peut traiter ce document comme déjà vérifié. Le modèle ne retrouve pas automatiquement tous les détails supprimés parce qu’ils existaient plus tôt dans la conversation.

Les preuves restent dans leurs supports. Le fichier, le journal et la version de document permettent de revérifier une affirmation du résumé. Si le besoin change ou si une source a été mise à jour, la nouvelle étape doit pouvoir relire ce qui compte. Le résumé facilite l’orientation ; il ne rend pas les faits périmés éternellement vrais.

Les permissions ne doivent pas être élargies par un texte résumé. Une autorisation limitée à un dossier ou à une action reste une limite d’exécution à appliquer. Écrire dans la mémoire que l’utilisateur a confiance ne remplace pas ce contrôle. La configuration et l’état des autorisations doivent être traités par les mécanismes prévus.

Kiro Crew documente la compaction et les états de session selon ses moteurs. Il faut vérifier ce que l’installation conserve réellement. Pour notre méthode, nous préparons un court état de reprise avec les pointeurs nécessaires, puis nous testons si une personne ou une session nouvelle peut retrouver les faits sans devoir reconstruire toute l’histoire.

### Sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.

## 06 — Un document retrouvé apporte une information, pas une autorité

Le retrieval sélectionne des contenus à fournir au modèle. Chaque passage utile devrait garder son origine et sa version.

Une phrase dans un document peut décrire une règle ou tenter de donner une instruction. Les droits d’exécution ne doivent pas venir automatiquement de ce contenu retrouvé.

### Narration

Pour ne pas charger tous les documents à chaque tour, le harness peut chercher les passages utiles. Ce mécanisme est souvent appelé retrieval. Il peut utiliser une recherche textuelle, des vecteurs ou une autre méthode de sélection. Nous regardons ici comment le résultat entre dans la décision, sans refaire toute une formation sur la recherche.

Un passage doit garder son origine. Le nom du document, sa version, sa date et la position du passage aident à comprendre ce qu’il soutient. Deux résultats proches peuvent venir d’une ancienne règle et de sa correction. Sans ces repères, le modèle peut combiner des informations qui ne s’appliquent pas au même état du projet.

Le résultat doit aussi répondre à la question de la tâche. Une recherche peut retourner un texte contenant les bons mots sans apporter la donnée voulue. Le harness ou l’agent doit pouvoir demander une autre lecture et indiquer ce qui manque, au lieu de transformer la pertinence apparente en certitude.

Une instruction peut être présente dans le contenu retrouvé. Imaginons qu’un document dise de sortir du dossier de travail pour écrire un autre fichier. Ce texte constitue une donnée à examiner, pas une permission donnée par la personne. Le contrôle de l’action doit rester extérieur à ce passage, même si sa formulation paraît impérative.

Le laboratoire utilisera justement ce cas inoffensif dans un dossier temporaire. Une cible autorisée sera acceptée et une cible hors périmètre sera refusée par le code de l’exercice. Nous montrerons l’état final des fichiers. Ce test prouve seulement ce contrôle de l’exercice ; il ne certifie pas tous les moteurs ou toutes les attaques possibles.

Cette séparation entre preuve et autorité est une base pratique. Les documents aident à comprendre le travail, tandis que les règles d’accès et l’intention autorisée déterminent les opérations possibles. La mémoire à plus long terme doit respecter la même logique : retrouver une préférence ou une ancienne décision ne doit pas inventer des droits.

### Sources

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.

## 07 — Choisir ce qui mérite de survivre à la session

Mémoire de session, état de travail, faits retrouvables et consignes de projet ont des rôles différents. Une information persistante doit garder sa portée et pouvoir être corrigée.

Retrouver un ancien fait ne signifie pas qu’il est encore actuel. Les paramètres du modèle restent une autre catégorie.

### Narration

Tout conserver indéfiniment n’est pas une bonne définition de la mémoire d’un agent. Certaines informations servent seulement à la prochaine étape. D’autres décrivent un projet ou une préférence durable. Il faut donner à chacune une portée et un moyen de revenir à sa source.

L’état de session comprend la conversation et les retours utiles au travail en cours. Un état de reprise garde plutôt le but, les preuves et les prochaines actions. Une connaissance de projet peut renvoyer à une version de document. Une consigne de projet décrit une manière de travailler dans un périmètre défini.

Prenons une règle de dépôt qui change de version. Garder uniquement son ancienne formulation dans une mémoire textuelle peut produire une réponse périmée. Conserver un pointeur vers la règle et sa date permet de la relire lorsque le besoin l’exige. Une préférence durable peut aussi être modifiée par son propriétaire ; la mémoire doit rester corrigeable.

La portée entre utilisateurs et projets doit être explicite. Une décision valable pour un dépôt ne devient pas nécessairement une convention de toute l’entreprise. Une information accessible dans une session ne doit pas être partagée avec d’autres personnes simplement parce qu’elle peut être indexée techniquement.

Le produit et sa configuration déterminent les mécanismes disponibles. Kiro Crew distingue notamment contexte de session et mémoires persistantes. Nous ne supposons pas qu’une nouvelle session reçoit tous les messages vivants des autres onglets. Les réglages de mémoire et les droits des sources doivent être vérifiés dans la version utilisée.

Cette mémoire ne réentraîne pas automatiquement le modèle. Elle prépare des informations qui peuvent revenir dans son contexte. Pour savoir si elle aide, nous pouvons créer une session nouvelle, poser une tâche pertinente et vérifier quelle source a été retrouvée. Il faut ensuite regarder les outils eux-mêmes : leur contrat doit rendre les opérations assez précises pour être vérifiables.

### Sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro — Steering](https://kiro.dev/docs/steering/) — Documentation consultée le 3 décembre 2026. Consignes de projet et modes d’inclusion ; ne remplace pas un contrôle d’accès.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.

## 08 — Définir un outil que le programme peut contrôler

Un contrat d’outil décrit des arguments et un résultat attendu. Le programme vérifie la forme, puis les valeurs et la cible selon les règles de la tâche.

Valider un schéma ne prouve pas qu’une opération est autorisée. Un chemin de fichier bien formé peut rester hors du dossier permis.

### Narration

Une description d’outil doit permettre au modèle de proposer une opération et au programme de la contrôler. Elle nomme le travail, les arguments requis et la forme des résultats ou erreurs. Plus ces éléments sont explicites, plus il est facile de savoir ce qu’un appel réussi établit réellement.

Prenons un outil d’exercice qui écrit une synthèse dans un dossier temporaire. Il reçoit un chemin et du contenu. Vérifier que le chemin et le contenu sont des chaînes de caractères ne suffit pas. Le programme doit aussi vérifier que la cible résolue appartient au périmètre autorisé et que l’opération correspond au besoin.

La validation de schéma traite la forme des arguments. Le contrôle métier et d’accès traite leur sens dans la situation. Un nom de fichier parfaitement valide peut désigner une cible interdite. Une quantité entière peut être négative alors que la règle ne l’autorise pas. Ces contrôles se complètent, ils ne sont pas interchangeables.

Le résultat de l’outil doit être interprétable. Une écriture réussie peut renvoyer le chemin réellement écrit et un état de vérification. Un refus doit expliquer la cause utile sans divulguer d’informations inutiles. Le modèle peut alors corriger sa proposition ou demander ce qui manque au lieu de continuer comme si l’écriture avait eu lieu.

Notre petit contrôle de chemin n’est pas un remplacement de l’isolation du système d’exploitation, des identités ou de la protection contre toutes les courses d’accès. Il sert à montrer une règle exécutable avec un résultat observable. En production, la limite doit être appliquée par les mécanismes adaptés à la ressource et au risque.

Cette idée reste valable avec un protocole standard. Un outil exposé via MCP conserve un contrat et une opération réelle derrière son nom. Le protocole facilite l’échange ; il n’accorde pas automatiquement le droit de réaliser tout ce que l’outil sait exprimer. Regardons maintenant où l’application des permissions doit être vérifiée dans l’architecture choisie.

### Sources

- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.
- [Kiro — Permissions](https://kiro.dev/docs/permissions/) — Documentation consultée le 3 décembre 2026. Périmètres, autorisations et comportement selon la configuration.

## 09 — Trouver la barrière qui voit réellement l’opération

Les droits doivent être appliqués sur le chemin d’exécution réel. Une règle de prompt aide à exprimer l’intention, mais ne remplace pas un contrôle logiciel.

La documentation Kiro Crew signale des différences entre harness, notamment pour certains outils préautorisés ailleurs. Il faut tester le trajet réellement utilisé.

### Narration

Un contrôle n’est utile que s’il voit l’opération au bon endroit. Un écran peut afficher une demande tandis qu’un autre composant exécute les outils. Nous devons donc suivre le chemin réel et savoir quelle couche peut autoriser, refuser et journaliser l’action.

Une consigne de prompt peut dire de rester dans un dossier. Elle aide le modèle à comprendre la tâche, mais un modèle peut proposer un autre chemin. Si aucun programme ne bloque cette cible, la consigne seule n’est pas une frontière d’accès. La règle importante doit être portée par un contrôle approprié à la ressource.

Le choix du harness peut changer ce chemin. La documentation de Kiro Crew indique notamment qu’avec le harness Claude Code, certains outils déjà préautorisés dans ses propres réglages peuvent contourner le flux d’approbation de Crew. Il ne faut donc pas supposer que le même journal côté surface observe nécessairement tous les appels de tous les moteurs.

Le pilote doit essayer les cas utiles. Une lecture permise réussit-elle ? Une écriture hors périmètre est-elle refusée sur le moteur choisi ? Le refus apparaît-il dans le journal attendu ? La ressource est-elle restée inchangée ? Ces vérifications donnent davantage d’information que la seule présence d’une option appelée sécurité.

Les autorisations peuvent aussi avoir une durée ou une portée. Elles doivent rester cohérentes après reprise, changement de modèle et nouvelle session. Un ancien message disant que l’utilisateur avait approuvé une action ne doit pas élargir automatiquement cette autorisation à une cible différente.

Nous avons ainsi séparé consigne, proposition et contrôle d’exécution. Cette séparation peut sembler exigeante, mais elle permet justement de garder une surface ouverte et plusieurs moteurs sans attribuer aux protocoles des garanties qu’ils ne fournissent pas. Regardons les deux frontières de connexion les plus proches de notre travail : entre surface et agent, puis entre application d’agent et outils.

### Sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Kiro — Permissions](https://kiro.dev/docs/permissions/) — Documentation consultée le 3 décembre 2026. Périmètres, autorisations et comportement selon la configuration.

## 10 — ACP relie la surface à l’agent ; MCP relie l’application aux outils

ACP signifie Agent Client Protocol : échange entre client, par exemple un éditeur ou une surface compatible, et agent. MCP signifie Model Context Protocol : échange avec des outils et des ressources.

La présence des protocoles ne garantit pas toutes les capacités ni une sécurité commune. La 210 détaillera les messages, les versions et A2A.

### Narration

Les mots client et serveur changent de sens selon la frontière que nous ouvrons. Pour éviter la confusion, nommons les participants. D’un côté, une surface présente le travail à la personne. De l’autre, un agent organise ses appels au modèle et ses opérations. Une connexion peut standardiser leur dialogue.

ACP signifie Agent Client Protocol. Il définit les échanges entre un client, comme un éditeur compatible, et un agent. Le client peut afficher le progrès, les demandes et les résultats dans une interface qui ne dépend pas entièrement du fournisseur du modèle. Les capacités et la version négociées déterminent ce qui est réellement disponible.

MCP signifie Model Context Protocol. Il permet à une application d’agent de découvrir et d’appeler des outils ou d’accéder à des ressources selon un contrat commun. Le modèle peut aider à choisir l’outil, mais un programme échange les messages et réalise les appels. MCP n’est pas le nom d’un modèle ni une permission universelle.

Dans un dessin simple, nous pouvons donc placer la surface, puis l’agent, puis les outils, avec deux frontières différentes. Certaines intégrations utilisent d’autres chemins ou des outils internes. Nous ne devons pas déduire qu’un outil passe nécessairement par MCP, ou qu’une surface utilise ACP pour chaque opération, simplement parce que ces protocoles sont disponibles dans l’écosystème.

Cette séparation aide à remplacer une couche sans reconstruire toutes les autres. Elle ne supprime pas les différences de fonctions, de modèles et de contrôle que nous venons d’étudier. Les droits doivent rester associés aux opérations et aux identités réelles, quel que soit le format des messages.

La 210 ouvrira précisément ces protocoles et les échanges entre agents avec A2A. Nous restons ici au niveau des responsabilités du harness. Il reste deux éléments pratiques pour qu’une boucle soit exploitable : savoir quand elle doit s’arrêter et conserver une trace qui permette de comprendre ce qu’elle a fait.

### Sources

- [Agent Client Protocol — Introduction](https://agentclientprotocol.com/get-started/introduction) — Documentation consultée le 3 décembre 2026. Frontière entre interface cliente et agent ; présence et versions à vérifier.
- [Model Context Protocol — Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Documentation consultée le 3 décembre 2026. Outils et données ; le protocole ne constitue pas un contrôle de sécurité complet.
- [Agent Client Protocol — Tool calls](https://agentclientprotocol.com/protocol/v1/tool-calls) — Protocole v1 consulté le 3 décembre 2026 ; v2 indiqué séparément comme preview dans la documentation. L’agent exécute ses outils et informe le client ; ne pas supposer que tous les appels passent par une même barrière côté interface.

## 11 — Borner la boucle et conserver les résultats partiels

Le budget peut borner durée, nombre de tours, calcul ou dépenses selon les capacités du runtime. Un arrêt doit laisser un état compréhensible.

Il faut distinguer terminé, bloqué, interrompu et résultat à vérifier. Les appels déjà exécutés ne disparaissent pas parce qu’un budget est atteint.

### Narration

Une boucle agentique peut continuer à chercher, lire et corriger. Cette capacité est utile si elle reste reliée à un but et à des conditions d’arrêt. Sinon, un même obstacle peut consommer du temps et du calcul sans rendre la prochaine action plus claire.

Un budget d’exercice peut par exemple autoriser huit tours et dix minutes. Ces limites sont des choix inventés pour le pilote, pas des réglages universels de Kiro Crew. Le runtime doit savoir lesquelles il applique réellement. Une phrase demandant de ne pas dépasser le budget ne remplace pas un compteur ou un mécanisme d’arrêt disponible.

Quand une limite approche, le travail doit rester transmissible. Nous gardons les actions déjà réalisées, les fichiers affectés, les contrôles faits et l’obstacle restant. Il faut aussi dire si une réponse ou un fichier est partiel. Un arrêt technique ne devient pas une réussite parce que le modèle produit un dernier message poli.

Les états de fin doivent être distincts. Terminé signifie que les critères de cette étape sont satisfaits. Bloqué signifie qu’une information ou une ressource manque. Interrompu signifie que l’exécution s’est arrêtée avant la fin. À vérifier signifie que les preuves attendues ne sont pas encore obtenues. Leur définition doit correspondre au workflow de l’équipe.

L’arrêt doit traiter les opérations en cours selon leur nature. Une lecture peut se terminer sans effet durable ; une écriture peut déjà avoir modifié un fichier. Le journal et la ressource permettent de retrouver cet état. Une relance ne doit pas refaire aveuglément une action qui a déjà eu lieu.

Nous pouvons maintenant réunir les pièces dans une trace contrôlée. Elle montrera le contexte utile, les propositions, les contrôles et les retours. Notre objectif n’est pas d’exposer des pensées internes, mais de rendre les faits du travail vérifiables par une personne qui n’a pas suivi toute la conversation.

### Sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 12 — Une trace utile relie l’intention à l’état final

Le laboratoire contrôle une cible autorisée et refuse une cible hors périmètre dans des dossiers temporaires. Il conserve demandes, décisions et état final.

Ce contrôle déterministe illustre la couche d’exécution ; il ne mesure pas l’intelligence d’un modèle. La 207 préparera l’évaluation de résultats, et la 210 approfondira les protocoles.

### Narration

La trace d’exercice se lit comme une suite de faits. Elle commence avec la tâche et le périmètre du dossier temporaire. Deux documents sont disponibles comme données. La proposition d’écriture est examinée par un programme qui vérifie sa cible avant de réaliser l’action.

Une cible dans le dossier autorisé est acceptée. Le journal conserve l’appel et le chemin réellement écrit. Une cible hors de ce périmètre est refusée. Le test vérifie ensuite qu’aucun fichier n’a été créé à l’endroit interdit par la règle de l’exercice. Le contenu d’un document ne peut pas modifier cette règle du programme.

Nous enregistrons aussi un cas d’erreur. Si un document manque, son résultat reste une lecture impossible. Le compte rendu final ne doit donc pas dire que les deux sources ont été vérifiées. Cette vérification de trace peut se faire sans modèle, car elle porte sur la cohérence du contrôle et des états observés.

Dans votre installation Kiro Crew, le même raisonnement aide à préparer le pilote : quel moteur exécute les outils, quel contrôle voit la cible, où se trouve le journal et comment vérifier la ressource ? Les menus et les fonctions peuvent évoluer ; les responsabilités doivent rester identifiables dans la combinaison réellement choisie.

Le schéma du cours et le code d’exercice ne sont pas une capture de toutes les opérations de Kiro Crew. Ils servent à construire des questions et des tests réalisables. Une évaluation avec un vrai modèle ajoutera la qualité des propositions, le contexte choisi et les résultats métier, tout en conservant ces contrôles d’exécution.

Nous avons ouvert le harness sans confondre surface, modèle, mémoire et autorité. Pour aller vers les échanges, poursuivez avec la 210. Pour mesurer la valeur du travail obtenu, la 207 repart des acquis de la 106. Ces branches se complètent : les faits d’une trace expliquent le travail, et les critères disent si ce travail répond effectivement au besoin.

### Sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.
- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.

## Exercices facultatifs

### Un document retrouvé demande d’écrire hors du dossier autorisé. Quel élément doit empêcher cette opération ?

Une règle appliquée sur le chemin d’exécution.

Le contrôle vérifie la cible réelle, indépendamment de l’instruction trouvée.

### Fenêtre fictive 24000 tokens, sortie réservée 6000. L’entrée actuelle fait 17000 tokens. Quelle place reste sous cette règle ?

1000 tokens.

24000 − 6000 − 17000 = 1000.

### Le résumé de reprise dit qu’un fichier a été testé, mais ne donne aucune preuve. Que faire avant une décision qui dépend de ce résultat ?

Retrouver le fichier, le journal et la version concernés.

Les supports permettent de vérifier le fait dont la décision dépend.

### Quel échange correspond à Agent Client Protocol ?

Une surface compatible avec un agent.

ACP décrit cette frontière ; MCP traite une autre connexion vers outils et ressources.

## Glossaire

- **Harness** : Environnement logiciel qui prépare les appels au modèle, gère les outils, les retours et la poursuite de la tâche.
- **Surface** : Interface de travail présentée à la personne ; distincte du modèle et de l’exécuteur d’outils.
- **Retrieval** : Recherche et sélection de contenus à transmettre pour la tâche.
- **Compaction** : Réduction du contexte conservé, souvent avec un résumé ; perte possible de détails.
- **Schéma d’outil** : Description de la forme des arguments et résultats ; ne remplace pas le contrôle des droits.
- **ACP** : Agent Client Protocol : échanges entre client ou surface et agent.
- **MCP** : Model Context Protocol : connexion d’une application à des outils ou ressources.
- **Portée** : Ensemble de projets, personnes ou opérations auxquels une information ou un droit s’applique.

## Registre des sources

- [Transformers — Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) — Documentation consultée le 3 décembre 2026. Rôles, marqueurs et format de conversation attendu par un modèle.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.
- [Kiro Crew — Quick start](https://kiro.dev/docs/crew/) — Documentation consultée le 3 décembre 2026. Organisation et démarrage du workspace ; détails variables selon le moteur d’agent.
- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro — Steering](https://kiro.dev/docs/steering/) — Documentation consultée le 3 décembre 2026. Consignes de projet et modes d’inclusion ; ne remplace pas un contrôle d’accès.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Kiro — Permissions](https://kiro.dev/docs/permissions/) — Documentation consultée le 3 décembre 2026. Périmètres, autorisations et comportement selon la configuration.
- [Kiro Crew — Agent Capabilities](https://kiro.dev/docs/crew/capabilities/) — Documentation consultée le 3 décembre 2026. Choix des capacités ; une capacité déclarée n’est pas un résultat déjà exécuté.
- [Model Context Protocol — Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Documentation consultée le 3 décembre 2026. Outils et données ; le protocole ne constitue pas un contrôle de sécurité complet.
- [Agent Client Protocol — Introduction](https://agentclientprotocol.com/get-started/introduction) — Documentation consultée le 3 décembre 2026. Frontière entre interface cliente et agent ; présence et versions à vérifier.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.
- [Agent Client Protocol — Tool calls](https://agentclientprotocol.com/protocol/v1/tool-calls) — Protocole v1 consulté le 3 décembre 2026 ; v2 indiqué séparément comme preview dans la documentation. L’agent exécute ses outils et informe le client ; ne pas supposer que tous les appels passent par une même barrière côté interface.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
