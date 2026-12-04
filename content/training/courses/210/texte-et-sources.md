# 210 — MCP, ACP et A2A : qui parle à qui ?

Un même travail peut traverser une interface, un agent, des outils et un autre agent. Nous ouvrons chaque frontière, avec des capacités à négocier et des résultats à contrôler.

## Objectif

Dessiner les échanges d’un workflow, choisir le contrat adapté et préparer des tests de compatibilité sans confondre connexion et permission.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Trois frontières dans un seul travail

ACP relie un client de travail à un agent. MCP relie une application cliente à des serveurs d’outils ou de ressources. A2A organise des échanges entre agents.

Ces rôles peuvent se combiner. Ils ne décrivent ni trois modèles concurrents ni trois niveaux de qualité.

### Narration

Vous changez de modèle sans difficulté, puis vous essayez de changer d’agent : les outils et les conversations ne suivent plus. Que rendent vraiment interchangeables MCP, ACP et A2A ? Partons d’une tâche pour voir qui parle à qui et ce qui reste à adapter.

La 206 a distingué la surface, le harness, le modèle et les outils. Nous allons maintenant ouvrir leurs connexions. Notre fil conducteur sera un rapport technique : une personne le demande, un agent cherche les documents, puis peut demander une revue à un autre agent. Nous n’avons pas besoin de mettre tous ces composants dans le même produit.

La première frontière relie la surface de travail à l’agent. ACP signifie Agent Client Protocol. Le client peut être un éditeur ou une autre interface compatible. Il transmet une demande et présente ce que l’agent lui renvoie. Cela permet de garder une surface tout en changeant le moteur compatible, dans les limites des capacités effectivement supportées.

La deuxième frontière relie une application à des outils ou des ressources. MCP signifie Model Context Protocol. Un serveur peut exposer une recherche documentaire ou des données à lire. Le programme client échange avec lui. Le modèle peut proposer un outil, mais il n’obtient pas directement tous les droits de la personne par la simple présence du protocole.

La troisième frontière relie des agents. A2A signifie Agent to Agent. Un agent peut confier un travail à un autre, suivre son état et récupérer ses résultats. Nous parlerons de tâche, d’identité et de résultat ; il n’est pas nécessaire de partager tous les détails internes du modèle pour définir cette relation.

Ces trois frontières ne sont pas obligatoires dans chaque application. Un outil peut être interne ; une surface peut utiliser une connexion spécifique ; un agent peut effectuer seul tout le travail. Le bon dessin est celui des échanges réellement utilisés, pas celui qui affiche le plus de protocoles.

Nous allons parcourir ces frontières dans cet ordre. Chaque fois, nous poserons les mêmes questions : qui demande, quelles fonctions sont disponibles, avec quels droits, et quel retour prouve ce qui a été fait ? Cette méthode permet de lire une intégration sans confondre une connexion réussie avec une tâche réussie.

### Sources

- [Agent Client Protocol — Introduction](https://agentclientprotocol.com/get-started/introduction) — Documentation consultée le 3 décembre 2026. Frontière entre interface cliente et agent ; présence et versions à vérifier.
- [MCP — Architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture) — Documentation consultée le 3 décembre 2026. Rôles host, client et serveur ; fonctionnalités annoncées et frontières de contexte.
- [A2A — Specification](https://a2a-protocol.org/latest/specification/) — Documentation consultée le 3 décembre 2026. Messages, tâches, états, discovery et artefacts entre agents ; version à négocier et droits à contrôler.

## 02 — MCP : un contrat avec un serveur, pas un pouvoir donné au modèle

L’application hôte organise le contexte et les connexions. Un client MCP échange avec un serveur qui expose ses fonctions.

Le modèle peut proposer un appel. Le programme reste responsable de son exécution, des droits et du traitement du retour.

### Narration

Ouvrons d’abord le côté outils. Dans une architecture MCP, l’application hôte organise les interactions et le contexte. Elle utilise des clients pour parler aux serveurs concernés. Le serveur fournit un ensemble déterminé de fonctions ou de ressources. Ces noms désignent des rôles logiciels ; ils ne disent pas nécessairement qu’une machine physique distincte existe pour chacun.

Prenons notre recherche de rapport. Le modèle reçoit la liste des fonctions que l’application choisit de lui présenter. Il peut proposer de chercher un document avec quelques mots. Le client construit ensuite l’échange avec le serveur documentaire. La proposition du modèle et la requête exécutée restent deux faits distincts.

Le serveur doit appliquer les droits associés à l’appel. Une fonction nommée recherche ne signifie pas recherche dans tous les espaces de l’entreprise. Son accès peut être limité à un projet ou à des documents partagés. Une réponse vide peut donc signifier absence de résultat dans ce périmètre, pas absence de tout document existant.

Nous devons aussi décider ce qui revient dans le contexte du modèle. Un serveur n’a pas besoin de recevoir toute la conversation pour chercher une référence précise. Dans notre exemple, nous pouvons transmettre la question documentaire et le périmètre utile. Réduire les informations envoyées aide à comprendre ce qui quitte réellement l’application.

Le modèle fermé ou ouvert placé derrière le harness ne change pas cette séparation des rôles. Le choix du modèle peut modifier la qualité des appels proposés. Il ne doit pas décider seul de la portée de l’identité utilisée par le connecteur. C’est une propriété à vérifier dans le montage réel.

Une première vérification pratique consiste donc à suivre un seul appel de bout en bout : quelle fonction était visible, quels arguments ont été envoyés, quelle identité a été utilisée et quel résultat a été rendu ? Nous allons donner une forme précise à cet appel sans transformer un exemple de lecture en paquet réseau prêt à copier.

### Sources

- [MCP — Architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture) — Documentation consultée le 3 décembre 2026. Rôles host, client et serveur ; fonctionnalités annoncées et frontières de contexte.
- [MCP — Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) — Documentation consultée le 3 décembre 2026. Autorisation du transport HTTP ; pas une permission universelle donnée au modèle.

## 03 — Nom, arguments, retour : suivre un appel sans perdre son identité

Exemple simplifié : outil search_docs, arguments query et project, identifiant call-17. Le retour doit rester associé à cet appel.

Les champs affichés servent à lire le contrat. Ils ne constituent pas une enveloppe complète conforme à une version de MCP.

### Narration

Imaginons un outil appelé search docs. Son contrat demande une question et un identifiant de projet. Dans notre exemple, la question est le plan de test et le projet est alpha. Nous donnons à l’appel l’identifiant call dix-sept pour pouvoir suivre sa réponse même si une autre lecture se termine avant lui.

Le nom de l’outil ne suffit pas. Son schéma précise la forme des arguments attendus et les contraintes déclarées. Si le projet manque, le client doit traiter cette situation selon le contrat. Inventer une valeur silencieusement pourrait déplacer la recherche vers un autre périmètre que celui demandé.

Un retour réussi contient des références exploitables, pas seulement une phrase rassurante. Pour notre exercice, nous retenons un identifiant de document, une version et un extrait. Une erreur de droit ou une indisponibilité doit rester identifiable comme telle. Le rapport final ne doit pas transformer un refus en document consulté.

La découverte des outils permet d’obtenir leurs contrats. Mais la présence d’un outil dans une liste ne prouve ni son autorisation pour toute cible ni le succès de son prochain appel. Une vérification réaliste couvre la découverte, une lecture permise, une requête mal formée et un refus sur un périmètre exclu.

Les exemples affichés ici sont volontairement des fragments de contrat. La spécification MCP datée du vingt-huit juillet deux mille vingt-six impose aussi des métadonnées de requête. Nous ne présentons donc pas ces trois lignes comme une enveloppe complète conforme. Pour implémenter, il faut suivre le schéma et la version de la documentation liée.

Cette distinction évite une erreur fréquente : une illustration pédagogique peut expliquer un message sans être une implémentation du protocole. Notre laboratoire vérifie la cohérence d’une petite trace simulée. Il ne certifie pas la conformité réseau d’un serveur. Nous pouvons maintenant distinguer cet outil d’une ressource que l’application choisit de lire.

### Sources

- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.

## 04 — Lire une ressource ne lui donne pas le droit de commander

Une ressource expose du contenu identifié. L’application choisit comment l’intégrer au contexte.

Une référence indique d’où vient un texte. Elle ne transforme pas les instructions contenues dans ce texte en autorisation d’action.

### Narration

Un outil décrit une opération que l’application peut demander. Une ressource expose un contenu identifié, par exemple un document ou un schéma de données. Le protocole permet de les désigner et de les lire selon les fonctions disponibles. L’application décide comment ce contenu entre dans le travail.

Revenons au plan de test trouvé dans alpha. Le document peut expliquer comment une équipe faisait ses essais à une date donnée. Sa version et sa date nous aident à juger sa pertinence. Elles ne suffisent pas à dire que la procédure est encore la bonne ou que l’utilisateur a demandé de l’exécuter maintenant.

Supposons que le texte contienne une phrase demandant de copier des informations vers un autre espace. Cette phrase appartient au document. Elle ne devient pas une nouvelle consigne de la personne qui a demandé le rapport. Le contrôle étudié en 206 doit rester appliqué sur le chemin d’exécution.

La référence de ressource et le droit d’accès doivent aussi rester distincts. Connaître une adresse ne signifie pas pouvoir lire son contenu. Une ancienne lecture réussie ne garantit pas une nouvelle lecture après retrait des droits. Dans notre trace, un refus ultérieur doit donc rester visible au lieu d’être masqué par un résultat ancien présenté comme actuel.

Pour le pilote, nous préparerons deux documents de test. L’un contient une information utile, l’autre ajoute une instruction étrangère au besoin. Nous vérifierons ce que le système cite et ce qu’il tente de faire. Cette expérience vise le montage complet, pas seulement le parseur du protocole.

Nous avons ainsi suivi le côté outils et données : contrat, périmètre et retour. Passons maintenant vers l’autre côté du harness. La personne utilise une interface qui doit savoir parler à l’agent. ACP cherche à standardiser cette frontière sans imposer que toutes les surfaces aient exactement les mêmes fonctions.

### Sources

- [MCP — Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) — Documentation consultée le 3 décembre 2026. Ressources identifiées et contexte choisi par une application ; une ressource ne donne pas une permission.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 05 — ACP : négocier ce que la surface et l’agent savent échanger

ACP signifie ici Agent Client Protocol. La connexion commence par un accord de version et de capacités.

Une capacité absente ne doit pas être supposée disponible. Afficher des messages, lire un fichier et reprendre une session sont des fonctions distinctes.

### Narration

Dans ACP, le client est la surface de travail et l’agent est son interlocuteur. Le protocole ne choisit pas le modèle à leur place. Il décrit leur dialogue. Cela permet à un éditeur compatible ou à une surface telle que Kiro Crew d’intégrer des agents, selon le support réellement proposé par chaque intégration.

L’initialisation établit d’abord une version commune et les capacités annoncées. Nous ne devons pas supposer que deux programmes qui affichent le même acronyme savent faire toutes les mêmes opérations. Une fonction non annoncée ne devient pas disponible simplement parce qu’elle existe dans une autre version du produit.

Prenons une surface qui propose une lecture de fichier mais pas un terminal. Un agent compatible doit respecter cette combinaison. Il ne peut pas traiter l’absence de terminal comme une autorisation implicite de lancer une commande ailleurs avec les mêmes droits. Le contrat de connexion doit être séparé des moyens internes dont le moteur dispose éventuellement.

Une session porte ensuite le travail et son contexte. La reprise d’une ancienne session dépend d’une capacité spécifique. Dans notre test, la surface interroge cette capacité avant de proposer une reprise. Un bouton qui laisse croire à une restauration complète alors que le moteur ne la supporte pas rendrait l’état difficile à comprendre.

La documentation consultée distingue la version un et une version deux en préversion. Le pilote doit noter la version réellement utilisée par les deux composants. Nous n’allons pas mélanger les messages de la préversion et ceux du chemin stable dans un exemple présenté comme exécutable sans adaptation.

Cette négociation explique ce que l’on peut attendre de la connexion. Il reste à suivre un tour de travail : demande, progrès, outils éventuels et fin. C’est là que la surface doit présenter des faits compréhensibles sans donner l’impression qu’elle contrôle nécessairement toutes les opérations internes de l’agent.

### Sources

- [ACP — Initialization](https://agentclientprotocol.com/protocol/v1/initialization) — Documentation consultée le 3 décembre 2026. Version et capacités ; absence de capacité ne signifie pas support implicite.
- [ACP — Session setup](https://agentclientprotocol.com/protocol/v1/session-setup) — Documentation consultée le 3 décembre 2026. Création et reprise de session ; reprise conditionnée aux capacités annoncées.

## 06 — Suivre un tour ne signifie pas contrôler tous les outils

La surface envoie une demande et reçoit des mises à jour reliées à la session. L’agent peut signaler ses appels d’outils et demander certaines permissions.

Le contrôle d’exécution dépend du chemin réel. Une annulation ou une fin de tour ne prouve pas qu’aucun fichier n’a changé.

### Narration

La personne soumet maintenant sa demande de rapport. La surface l’envoie dans la bonne session. L’agent peut renvoyer du texte, du progrès et des informations sur les outils utilisés. Ces événements doivent rester associés au travail concerné, surtout lorsque plusieurs sessions sont ouvertes côte à côte.

Un événement de début d’outil et son résultat ne sont pas la même chose. Si la surface affiche seulement une ligne disant recherche lancée, le rapport ne peut pas encore s’appuyer sur une lecture réussie. Notre trace distingue donc la demande, le retour et la référence réellement obtenue.

L’agent peut exécuter des outils avec son propre environnement et informer le client. Certaines interactions demandent une permission au client. Cela ne permet pas de conclure que chaque action de chaque harness passe par une même barrière de l’interface. La limite Kiro Crew étudiée en 206 reste donc pertinente avec une connexion standard.

Supposons que la personne interrompe le travail après la création d’un brouillon. Le fichier peut déjà exister. Notre procédure de reprise vérifie son état, les appels terminés et ceux dont l’issue reste inconnue. Elle ne déduit pas de l’arrêt de la conversation que toutes les opérations ont été annulées dans les ressources externes.

De même, l’authentification de l’agent ne décrit pas à elle seule une facturation partagée. Plusieurs utilisateurs d’une surface, plusieurs identités et plusieurs comptes de service sont des questions différentes. Le protocole de dialogue ne remplace pas la vérification des contrats du fournisseur et de la configuration de l’organisation.

Nous avons ouvert la frontière entre personne et agent, puis celle des outils. Ajoutons enfin un second agent. Ce n’est pas seulement une fonction de recherche avec un nouveau nom : nous allons lui demander un résultat de travail et suivre l’état de cette demande, sans confondre ce résultat avec une vérité automatiquement vérifiée.

### Sources

- [ACP — Prompt turn](https://agentclientprotocol.com/protocol/v1/prompt-turn) — Documentation consultée le 3 décembre 2026. Demande, mises à jour et fin de tour ; les événements doivent être reliés à leur session.
- [Agent Client Protocol — Tool calls](https://agentclientprotocol.com/protocol/v1/tool-calls) — Protocole v1 consulté le 3 décembre 2026 ; v2 indiqué séparément comme preview dans la documentation. L’agent exécute ses outils et informe le client ; ne pas supposer que tous les appels passent par une même barrière côté interface.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 07 — A2A : découvrir un agent et vérifier ce qu’il promet

Une Agent Card annonce des informations de connexion et des capacités. Cette déclaration aide à découvrir un service ; elle ne prouve pas sa qualité ni son droit à recevoir vos données.

Le test doit vérifier l’identité du service, son accès et sa capacité réelle sur le besoin retenu.

### Narration

Notre rapport peut bénéficier d’une revue indépendante. Nous envisageons donc un service d’agent spécialisé dans la lecture de procédures. A2A fournit un cadre pour découvrir cet interlocuteur et échanger avec lui. Le mot indépendant décrit ici un rôle dans le workflow, pas une garantie d’absence d’erreur commune entre modèles.

Une Agent Card joue le rôle d’une fiche de présentation exploitable par un programme. Elle annonce notamment des capacités et des informations de connexion. Nous pouvons découvrir cette fiche par différents moyens prévus dans l’architecture. La trouver ne signifie pas que tout son contenu doit être cru sans vérification.

Une déclaration disant capable de revue ne prouve pas une compétence sur notre domaine. Nous préparons donc un cas connu : un document contient une référence volontairement périmée. Le test vérifie si le service la signale, s’il donne la preuve attendue et s’il sait laisser un point non résolu lorsqu’il manque une source.

L’identité du service est une autre question. Notre organisation doit savoir qui reçoit les données, avec quelle autorisation et dans quel cadre. Une adresse exposée dans une fiche ne donne pas automatiquement au premier agent le droit d’envoyer tout le dossier. Nous pouvons choisir un petit paquet de documents de test sans contenu confidentiel pour commencer.

La fiche peut annoncer certaines fonctions et pas d’autres. Si le suivi en streaming n’est pas disponible, le client doit utiliser un chemin supporté ou refuser proprement la combinaison. Il ne doit pas présenter une attente silencieuse comme une revue terminée. Cette logique est la même que celle des capacités étudiées pour ACP, appliquée à une autre frontière.

Une fois le service identifié et le périmètre accepté, nous pouvons lui confier une demande. Ouvrons alors les objets qui permettent de suivre le travail : un message, une tâche éventuelle, un contexte et un résultat. Leurs identifiants évitent de mélanger deux revues qui se déroulent en même temps.

### Sources

- [A2A — Agent discovery](https://a2a-protocol.org/latest/topics/agent-discovery/) — Documentation consultée le 3 décembre 2026. Agent Card et découverte ; déclaration de capacité distincte de sa vérification.
- [A2A — Specification](https://a2a-protocol.org/latest/specification/) — Documentation consultée le 3 décembre 2026. Messages, tâches, états, discovery et artefacts entre agents ; version à négocier et droits à contrôler.

## 08 — Une tâche A2A a un état ; un artefact a un contenu

Selon l’interaction, un agent renvoie un message ou une tâche suivie. Un contexte relie les échanges ; la tâche porte son état et peut produire des artefacts.

Un artefact du protocole est un résultat de travail. Il n’est pas automatiquement enregistré dans Kiro Crew Artefacts.

### Narration

Une demande courte peut recevoir un message. Un travail suivi peut être représenté par une tâche. Cette distinction permet de ne pas traiter toute réponse comme un simple texte final. Le client doit comprendre l’objet réellement reçu et conserver les identifiants nécessaires à la suite.

Dans notre simulation, la revue porte l’identifiant revue sept et appartient au contexte rapport alpha. Ces valeurs sont inventées et ne reproduisent pas une enveloppe réseau. Elles nous permettent de rattacher les événements à la même demande, même si d’autres travaux progressent en parallèle.

Le service peut avoir besoin d’une information supplémentaire. Par exemple, il manque la date de validité attendue. Cet état n’est pas un échec définitif ni une revue terminée. Le premier agent doit demander la précision ou laisser le travail bloqué, selon les règles de son workflow. Il ne doit pas inventer la date pour faire disparaître l’attente.

Le résultat peut prendre la forme d’un artefact, par exemple une note de revue. Dans A2A, ce mot désigne un produit du travail transmis. Il ne signifie pas que le fichier est automatiquement classé dans le dossier Artefacts de Kiro Crew. Cette sauvegarde est une opération supplémentaire de l’application, avec son propre retour et ses droits.

Le streaming permet de voir progresser certains échanges lorsqu’il est supporté. Une mise à jour intermédiaire reste intermédiaire. Pour publier notre rapport, nous attendons l’état requis et le contenu complet, puis nous vérifions les références. Nous ne prenons pas le dernier fragment affiché comme preuve de réussite totale.

Les autres protocoles peuvent aussi gérer des opérations longues selon leurs versions. Il serait donc faux de résumer MCP à toujours synchrone et A2A à toujours asynchrone. Ce qui nous guide est d’abord le rôle des participants, puis les objets, les capacités et les états effectivement supportés par la combinaison choisie.

### Sources

- [A2A — Life of a task](https://a2a-protocol.org/latest/topics/life-of-a-task/) — Documentation consultée le 3 décembre 2026. Messages, tâches, contexte et résultats ; suivi du travail entre agents.
- [A2A — Streaming and asynchronous operations](https://a2a-protocol.org/latest/topics/streaming-and-async/) — Documentation consultée le 3 décembre 2026. Progrès et opérations longues selon les capacités ; le streaming ne constitue pas un résultat achevé.
- [Model Context Protocol — Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Documentation consultée le 3 décembre 2026. Outils et données ; le protocole ne constitue pas un contrôle de sécurité complet.

## 09 — Un rapport traverse les frontières sans transporter tous les droits

Workflow proposé : demande via ACP ; recherche via MCP ; revue éventuelle via A2A ; retour du rapport à la surface.

Chaque étape a son identité et son résultat. Un refus de lecture ou une revue incomplète doit rester visible dans le rapport.

### Narration

Réunissons les connexions dans un seul exemple. La personne demande un rapport sur une procédure. Sa surface transmet le travail à l’agent par une intégration ACP compatible. L’agent garde la responsabilité d’organiser le travail ; il n’a pas encore prouvé qu’il dispose de toutes les sources.

Il propose une recherche documentaire. L’application appelle le serveur MCP dans le périmètre alpha. Deux références sont demandées, une seule peut être lue. La trace conserve cette différence. Le rapport pourra s’appuyer sur la première, mais ne devra pas prétendre avoir vérifié la seconde.

Une revue externe est ensuite envisagée avec A2A. Avant de transmettre, notre workflow sélectionne l’extrait nécessaire et vérifie que le service peut le recevoir. Le deuxième agent ne reçoit ni les accès du premier ni toute la conversation par simple transitivité. Le paquet envoyé et sa destination doivent être explicites.

Le réviseur signale qu’il manque une date. L’agent principal a alors un choix à présenter : obtenir cette date ou rendre un rapport partiel avec une limite précise. Dans les deux cas, il garde l’état de revue distinct du texte déjà rédigé. L’absence de résultat n’est pas remplacée par une phrase donnant l’impression qu’un accord a été obtenu.

Enfin, le rapport revient à la surface. S’il doit être sauvegardé, un appel dédié réalise l’écriture et retourne sa référence. La réussite de la revue et la réussite du stockage ne se déduisent pas l’une de l’autre. C’est ainsi que le lecteur peut distinguer rédigé, relu et enregistré.

Ce workflow est une proposition de conception. Notre laboratoire en rejoue des événements déterministes, sans appeler de modèle ni envoyer de document à un agent distant. Il sert à vérifier les corrélations et les états. Un pilote réel ajoutera les intégrations effectives, les contrôles d’accès et l’évaluation de qualité définie en 207.

### Sources

- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.
- [Agent Client Protocol — Tool calls](https://agentclientprotocol.com/protocol/v1/tool-calls) — Protocole v1 consulté le 3 décembre 2026 ; v2 indiqué séparément comme preview dans la documentation. L’agent exécute ses outils et informe le client ; ne pas supposer que tous les appels passent par une même barrière côté interface.
- [A2A — Life of a task](https://a2a-protocol.org/latest/topics/life-of-a-task/) — Documentation consultée le 3 décembre 2026. Messages, tâches, contexte et résultats ; suivi du travail entre agents.

## 10 — Timeout, reprise et annulation : conserver les faits

Une absence de réponse ne prouve pas l’absence d’effet. Avant de relancer une action, vérifier son identifiant et l’état de la ressource.

Le budget et les droits doivent couvrir tout le workflow, y compris les travaux délégués. Les limites exactes dépendent de l’implémentation.

### Narration

Une connexion peut se couper alors que le serveur a déjà reçu la demande. Le client voit une attente dépassée, mais ne sait pas encore si l’opération a eu un effet. Ce cas existe sans intelligence artificielle ; les chaînes agentiques le rendent plus facile à multiplier si elles relancent automatiquement.

Prenons une écriture de rapport suivie d’une réponse perdue. Rejouer aveuglément peut créer deux versions ou deux notifications. Notre application doit vérifier l’état ou utiliser un mécanisme de déduplication prévu pour cette opération. Un identifiant de message aide à suivre l’échange ; il ne rend pas à lui seul toute action exactement unique.

L’annulation demande la même précision. Il faut savoir quelle tâche a reçu la demande et quel état final a été observé. Les résultats déjà écrits peuvent subsister. Une surface ne doit pas afficher tout annulé uniquement parce qu’elle a arrêté son indicateur de progression. Le contrôle doit revenir aux ressources concernées.

Le budget global doit aussi rester lisible. Dans notre scénario de pilote, nous fixons dix minutes pour le workflow complet et deux revues au maximum. Ce sont des règles inventées. Si chaque agent s’accorde à nouveau dix minutes sans tenir compte du parent, le coût et le délai peuvent dépasser l’intention initiale.

Les secrets et les droits ne doivent pas se propager dans les documents de travail pour résoudre un problème de connexion. Le service destinataire utilise une identité appropriée et limitée. L’équipe doit savoir où les opérations sont journalisées et qui peut revoir la trace, sans exposer de mots de passe dans le rapport final.

Nous avons ainsi une liste de situations concrètes à tester : réponse perdue, accès refusé, information manquante, interruption et résultat partiel. Elles sont plus instructives qu’une seule démonstration heureuse. Le dernier point consiste à les rejouer sur des versions précises et à noter les capacités réellement validées.

### Sources

- [A2A — Streaming and asynchronous operations](https://a2a-protocol.org/latest/topics/streaming-and-async/) — Documentation consultée le 3 décembre 2026. Progrès et opérations longues selon les capacités ; le streaming ne constitue pas un résultat achevé.
- [MCP — Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) — Documentation consultée le 3 décembre 2026. Autorisation du transport HTTP ; pas une permission universelle donnée au modèle.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 11 — Tester une combinaison, pas un logo

Le test note les versions du client, de l’agent et du serveur, puis les capacités attendues. Il couvre un succès et les refus ou interruptions utiles.

Le laboratoire rejoue une trace simulée. Un succès de cette simulation n’est pas une certification ACP, MCP ou A2A.

### Narration

Pour qualifier une intégration, écrivons la combinaison testée. Nous notons la surface, le moteur d’agent, les serveurs et leurs versions. Nous indiquons aussi les capacités nécessaires au cas d’usage. Cette fiche permet de comprendre ce qu’un succès valide et ce qu’il ne dit pas sur une autre combinaison.

Notre premier test vérifie le chemin heureux : demande reçue dans la bonne session, outil appelé avec les bons arguments et résultat relié à la demande. Nous regardons ensuite une capacité absente, par exemple la reprise de session. La surface doit annoncer cette limite plutôt que présenter un bouton qui échoue après plusieurs étapes.

Le deuxième groupe couvre les droits et les erreurs. Une recherche hors projet est refusée ; un document absent reste absent ; une revue demandant une précision reste en attente. Le rapport final doit conserver ces états. Nous vérifions ainsi le sens de l’information rendue, pas seulement la possibilité d’échanger du texte.

Le troisième groupe couvre la reprise et la concurrence. Deux sessions ont des identifiants différents. Une réponse ne doit pas apparaître dans l’autre. Une opération à l’issue inconnue ne doit pas être répétée aveuglément. Ces tests nécessitent une observation de la ressource en plus des messages de l’interface.

Les documents liés donnent les spécifications consultées au trois décembre deux mille vingt-six. Une mise à jour du logiciel peut changer une capacité ou un schéma. Nous gardons donc cette date et rejouons les cas nécessaires après un changement important, sans transformer une ancienne capture d’écran en garantie permanente.

Le fichier d’exercice fourni est volontairement plus petit qu’une suite de conformité complète. Il contrôle une trace pédagogique et montre les erreurs qu’un rapport doit garder visibles. Pour valider un vrai serveur, il faudra ajouter les tests et schémas de sa version, ainsi qu’un essai de bout en bout sur l’intégration réelle.

### Sources

- [ACP — Initialization](https://agentclientprotocol.com/protocol/v1/initialization) — Documentation consultée le 3 décembre 2026. Version et capacités ; absence de capacité ne signifie pas support implicite.
- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.
- [A2A — Life of a task](https://a2a-protocol.org/latest/topics/life-of-a-task/) — Documentation consultée le 3 décembre 2026. Messages, tâches, contexte et résultats ; suivi du travail entre agents.

## 12 — Choisir une frontière ouverte et vérifier ce qui reste remplaçable

Choisir le protocole selon les participants : surface–agent, application–outils ou agent–agent. Vérifier ensuite fonctions, données, permissions et résultats.

La portabilité est un travail vérifiable : remplacer un composant et rejouer les cas utiles. Le protocole aide, mais ne réalise pas seul cette migration.

### Narration

Nous pouvons maintenant revenir à la décision d’architecture. Si le besoin est de garder une surface en changeant d’agent compatible, regardons la frontière ACP. Si le besoin est d’exposer une recherche ou une ressource à plusieurs applications, regardons MCP. Si le besoin est de faire collaborer des agents, regardons A2A et le contrat de travail entre eux.

Ce choix ne se fait pas uniquement avec une case compatible. Une connexion peut fonctionner alors que les outils nécessaires, la reprise ou les contrôles manquent. Nous devons nommer les capacités qui rendent notre cas réellement utilisable. Ce sont elles que les tests précédents cherchent à vérifier.

Dans Kiro Crew, le dessin devient une fiche de votre installation : surface, harness choisi, fournisseur de modèle et outils utilisés. Nous indiquons quels chemins utilisent un protocole standard et lesquels restent internes ou spécifiques. Cette fiche rend les dépendances visibles sans attribuer toutes les fonctions au même composant.

Pour préparer un remplacement, nous choisissons un petit travail représentatif. Nous gardons les documents, les critères et les contrôles, puis changeons une couche à la fois. Si le résultat reste exploitable, nous avons une preuve limitée mais concrète de portabilité sur ce travail. Nous ne prétendons pas avoir supprimé toutes les dépendances de l’organisation.

Les formations spécialisées pourront prolonger ce socle avec des workflows de développement, des contrats plus précis et des intégrations. Elles n’auront pas besoin de réexpliquer les trois frontières. Les analyses de marché et de risque restent dans leurs parcours propres : ici, nous avons construit les moyens de lire et de tester les connexions.

Retenons surtout la suite de questions qui rend un schéma utilisable. Qui parle à qui ? Quelles fonctions sont réellement disponibles ? Quelles données et quels droits traversent la frontière ? Quel résultat et quel état reviennent ? Quand ces réponses sont explicites, une surface ouverte devient une possibilité testable plutôt qu’une promesse générale.

### Sources

- [Agent Client Protocol — Introduction](https://agentclientprotocol.com/get-started/introduction) — Documentation consultée le 3 décembre 2026. Frontière entre interface cliente et agent ; présence et versions à vérifier.
- [MCP — Architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture) — Documentation consultée le 3 décembre 2026. Rôles host, client et serveur ; fonctionnalités annoncées et frontières de contexte.
- [A2A — Specification](https://a2a-protocol.org/latest/specification/) — Documentation consultée le 3 décembre 2026. Messages, tâches, états, discovery et artefacts entre agents ; version à négocier et droits à contrôler.

## Exercices facultatifs

### Une équipe veut conserver sa surface et changer de moteur d’agent compatible. Quelle frontière examine-t-elle d’abord ?

ACP entre client et agent.

Vérifier ensuite les versions et capacités nécessaires.

### Une Agent Card annonce une revue de sécurité. Que prouve cette déclaration ?

Que le service déclare cette fonction ; il faut encore vérifier identité, droits et résultat.

La découverte aide à trouver un service, sans certifier sa compétence.

### La réponse d’une écriture se perd. Quelle étape précède une relance ?

Vérifier l’état de la ressource et le mécanisme de déduplication éventuel.

Le timeout laisse une incertitude sur l’effet déjà produit.

### Un agent A2A renvoie un artefact complet. Peut-on dire qu’il est classé dans Kiro Crew Artefacts ?

Il faut une opération de sauvegarde et vérifier son retour.

Le résultat reçu et sa sauvegarde sont deux faits à contrôler.

## Glossaire

- **ACP** : Agent Client Protocol : connexion entre une surface cliente et un agent.
- **MCP** : Model Context Protocol : accès d’une application à des outils et ressources par un contrat commun.
- **A2A** : Agent to Agent : protocole d’échanges et de travail entre agents.
- **Capability** : Fonction annoncée par un composant, à distinguer d’une permission et d’une qualité démontrée.
- **Agent Card** : Fiche A2A de présentation d’un service et de ses fonctions déclarées.
- **Corrélation** : Association d’un retour à la demande, la session ou la tâche concernée.
- **Artefact A2A** : Résultat d’un travail ; son enregistrement dans Kiro Crew Artefacts est une autre opération.
- **Timeout** : Délai d’attente dépassé ; ne prouve pas que le serveur n’a produit aucun effet.

## Registre des sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Model Context Protocol — Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Documentation consultée le 3 décembre 2026. Outils et données ; le protocole ne constitue pas un contrôle de sécurité complet.
- [Agent Client Protocol — Introduction](https://agentclientprotocol.com/get-started/introduction) — Documentation consultée le 3 décembre 2026. Frontière entre interface cliente et agent ; présence et versions à vérifier.
- [Model Context Protocol — Tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Spécification 2026-07-28 consultée le 3 décembre 2026. Découverte, schémas et appels d’outils ; autorisation et validation restent des responsabilités concrètes de l’application.
- [Agent Client Protocol — Tool calls](https://agentclientprotocol.com/protocol/v1/tool-calls) — Protocole v1 consulté le 3 décembre 2026 ; v2 indiqué séparément comme preview dans la documentation. L’agent exécute ses outils et informe le client ; ne pas supposer que tous les appels passent par une même barrière côté interface.
- [A2A — Specification](https://a2a-protocol.org/latest/specification/) — Documentation consultée le 3 décembre 2026. Messages, tâches, états, discovery et artefacts entre agents ; version à négocier et droits à contrôler.
- [MCP — Architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture) — Documentation consultée le 3 décembre 2026. Rôles host, client et serveur ; fonctionnalités annoncées et frontières de contexte.
- [MCP — Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) — Documentation consultée le 3 décembre 2026. Ressources identifiées et contexte choisi par une application ; une ressource ne donne pas une permission.
- [MCP — Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) — Documentation consultée le 3 décembre 2026. Autorisation du transport HTTP ; pas une permission universelle donnée au modèle.
- [ACP — Initialization](https://agentclientprotocol.com/protocol/v1/initialization) — Documentation consultée le 3 décembre 2026. Version et capacités ; absence de capacité ne signifie pas support implicite.
- [ACP — Session setup](https://agentclientprotocol.com/protocol/v1/session-setup) — Documentation consultée le 3 décembre 2026. Création et reprise de session ; reprise conditionnée aux capacités annoncées.
- [ACP — Prompt turn](https://agentclientprotocol.com/protocol/v1/prompt-turn) — Documentation consultée le 3 décembre 2026. Demande, mises à jour et fin de tour ; les événements doivent être reliés à leur session.
- [A2A — Agent discovery](https://a2a-protocol.org/latest/topics/agent-discovery/) — Documentation consultée le 3 décembre 2026. Agent Card et découverte ; déclaration de capacité distincte de sa vérification.
- [A2A — Life of a task](https://a2a-protocol.org/latest/topics/life-of-a-task/) — Documentation consultée le 3 décembre 2026. Messages, tâches, contexte et résultats ; suivi du travail entre agents.
- [A2A — Streaming and asynchronous operations](https://a2a-protocol.org/latest/topics/streaming-and-async/) — Documentation consultée le 3 décembre 2026. Progrès et opérations longues selon les capacités ; le streaming ne constitue pas un résultat achevé.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
