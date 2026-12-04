# 303 — Donner aux agents des preuves et des connaissances

Une réponse peut donner le bon nombre et citer le mauvais document. Nous suivons la question, la recherche, la lecture et les références jusqu’au résultat vérifiable.

## Objectif

Choisir les informations utiles à un agent, contrôler leur version et leurs droits, puis vérifier que les sources soutiennent réellement les affirmations.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Le bon nombre avec la mauvaise preuve reste un problème

Corpus de démonstration : guide actuel à 7 jours, ancien guide à 30 jours, règle de validation avant publication, document d’un autre projet et document restreint.

La question porte sur la durée de conservation et l’autorisation de publier pour le projet alpha. Il faut retrouver deux sources actuelles et autorisées.

### Narration

Deux documents répondent à la même question, mais ils ne disent pas la même chose. L’agent choisit le plus facile à citer. Nous allons préparer une revue où chaque conclusion garde sa source, sa date et la distinction entre ce qui est trouvé et ce qui est réellement démontré.

Les agents peuvent lire, chercher et résumer beaucoup de documents. Cela ne garantit pas que les bons documents arrivent au bon moment. Nous allons travailler une difficulté très concrète : une réponse peut donner un nombre juste tout en s’appuyant sur une source qui ne le dit pas, ou qui n’est plus la règle applicable.

Notre fil conducteur reste le rapport de versions. Une personne veut savoir combien de temps conserver les rapports du projet alpha et s’ils peuvent être publiés automatiquement. Pour l’exercice, nous avons préparé une petite bibliothèque. Ses règles sont inventées ; elles ne décrivent pas une politique réelle de votre entreprise.

Le guide actuel dit de conserver les rapports sept jours. Une ancienne révision dit trente jours. Un autre document impose une validation humaine avant publication. Le corpus contient aussi un document d’un autre projet et un document restreint auquel cet utilisateur ne doit pas accéder. Tous ont des identifiants pour suivre ce qui a été réellement utilisé.

Une réponse complète demande donc deux informations : la durée actuelle et la condition de publication. Retrouver seulement le guide de conservation laisserait une moitié de la question ouverte. Retrouver l’ancien guide avec un excellent score de similarité donnerait une information dépassée. Retrouver le document restreint poserait un problème d’accès avant même d’examiner la qualité du texte final.

Le but du cours est de construire un trajet vérifiable entre la question et ses preuves. Nous allons choisir comment chercher, limiter le corpus accessible, lire les passages utiles et relier les affirmations aux documents. Le modèle pourra rédiger à partir de ces éléments ; la rédaction reste une étape de ce trajet, pas une garantie sur tout ce qui le précède.

Le laboratoire exécute des calculs de classement et des contrôles sur des documents de test. Les petits vecteurs sont fournis, et leur similarité est calculée. Ils ne proviennent pas d’un vrai modèle d’embedding. Ce choix permet de voir les décisions et leurs conséquences sans attribuer une performance inventée à un moteur de recherche.

Pour notre question connue, la réponse attendue et les documents nécessaires sont définis avant l’essai. Ce petit repère sert à diagnostiquer la chaîne. Dans un usage ouvert, il faudra construire des cas représentatifs avec des personnes capables d’évaluer les supports, plutôt que supposer qu’une recherche qui retourne beaucoup de texte couvre déjà le besoin.

En pratique, cette méthode sert autant à une recherche de procédure qu’à une modification de code. Dans un dépôt, la source utile peut être la définition actuelle d’une fonction et ses tests. Dans une bibliothèque, ce peut être une révision de runbook. La première question reste la même : quelles informations permettraient réellement de justifier la décision que l’agent doit prendre ?

### Sources

- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 02 — Choisir le moyen d’accès selon le besoin

Un nom de fonction exact peut se chercher dans le code. Une procédure stable peut être fournie directement. Une grande bibliothèque peut demander retrieval et classement.

La mémoire de préférences, l’historique de session et les documents de référence ont des rôles différents.

### Narration

Le bon moyen d’accès dépend d’abord de ce que nous cherchons. Si la question nomme précisément une fonction et son erreur, une recherche textuelle dans le dépôt peut donner un point de départ très direct. Construire une bibliothèque vectorielle complète ne serait pas forcément la première action utile pour retrouver cette définition.

Si deux petits documents connus suffisent à la tâche, nous pouvons aussi les fournir directement, avec leur version. Le travail devient alors une lecture ciblée. Cette voie évite d’ajouter une étape de classement qui pourrait écarter un texte nécessaire. Elle demande toujours de vérifier que les deux documents sont les bons et que leur transmission est permise.

Lorsque le corpus devient grand ou change souvent, le retrieval sélectionne des candidats à partir d’une question. Ce mot désigne ici la recherche et la récupération de contenus utiles. Une sélection plus fine peut ensuite relire ou reclasser ces candidats. Nous garderons la distinction entre trouver un passage possible et établir qu’il soutient notre réponse.

Le RAG, pour Retrieval Augmented Generation, combine cette récupération avec la génération d’une réponse. Le nom ne décrit pas une seule architecture obligatoire. Il peut inclure plusieurs recherches, des filtres, une relecture et des contrôles. Ajouter des documents au prompt n’efface ni leur date ni leurs contradictions.

La mémoire de l’agent répond à un autre besoin. Elle peut conserver une préférence de présentation ou une information de travail. Elle ne doit pas transformer un souvenir ancien de trente jours en politique actuelle sans retrouver le support approprié. Dans notre cas, la question demande la règle applicable ; nous devons donc revenir aux documents de référence.

L’historique de session peut également aider à comprendre pourquoi une décision avait été prise. Mais il peut contenir une hypothèse jamais confirmée ou une proposition abandonnée. Nous distinguons donc les états de travail des supports qui font autorité pour le sujet. Le cours ne suppose pas que tout ce qui a été dit dans un chat soit une connaissance validée.

Un même travail peut combiner ces moyens. Le nom exact d’une fonction sert à trouver son fichier ; une lecture de documentation explique ensuite la règle métier ; la mémoire garde une préférence de présentation. Nous relions chaque information à son rôle au lieu de chercher une seule technique qui remplacerait toutes les autres.

Dans Kiro Crew, ces rôles correspondent à des moyens concrets : fichiers du projet, contexte de session, mémoire et Knowledge Library selon l’installation. Le choix n’est pas de tout remplir au maximum. Il consiste à placer une information là où elle restera utile, retrouvable et révisable, puis à vérifier qu’elle arrive effectivement dans le travail qui en a besoin.

### Sources

- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Kiro Crew — Memory](https://kiro.dev/docs/crew/features/memory/) — Documentation consultée le 3 décembre 2026. Mémoire de travail et préférences distinctes d’une bibliothèque documentaire choisie ; détails variables selon la version.
- [Sentence Transformers — Retrieve & Re-Rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html) — Documentation consultée le 3 décembre 2026. Deux étapes : sélectionner des candidats, puis examiner leur pertinence avec un reranker ; nos vecteurs sont inventés et aucun modèle de recherche n’est évalué.

## 03 — Préparer des passages qui gardent leur provenance

Chaque fragment conserve document, version, statut, périmètre et emplacement. Le découpage doit garder assez de contexte pour interpréter une règle.

Deux fragments du même document ne constituent pas automatiquement deux preuves indépendantes.

### Narration

Pour rendre une bibliothèque exploitable, il faut savoir ce que chaque passage représente. Un fragment de texte isolé peut sembler clair tout en perdant le titre, la date ou l’exception qui lui donnait son sens. Nous préparons donc le contenu et sa provenance ensemble, au lieu de ne conserver que des phrases sans repère.

Dans notre corpus, chaque document porte un identifiant, un projet, une révision et un statut. Le guide de version deux est actuel ; le guide de version un est dépassé. La règle de publication appartient au même projet. Ces informations peuvent aider à filtrer ou à vérifier les candidats, mais elles doivent elles aussi être entretenues et reliées au document d’origine.

Le découpage en fragments, souvent appelé chunking, permet de rechercher des parties d’un long document. Une section courte avec son titre peut constituer une unité utile. Un découpage purement mécanique au milieu d’une condition peut au contraire séparer la règle de son exception. Le choix doit se vérifier sur les questions que l’équipe pose réellement.

Prenons une phrase qui impose une validation avant publication, suivie d’une exception pour un dossier d’essai. Si la recherche ne retourne que la seconde phrase sans son périmètre, le modèle peut généraliser l’exception. Il faut donc conserver ou relire assez de texte autour du passage pour comprendre à quoi elle s’applique.

Un recouvrement entre fragments peut garder une condition proche d’une frontière. Mais il crée aussi des passages répétés. Deux résultats de recherche peuvent alors être deux copies voisines de la même source. Les compter comme deux confirmations indépendantes donnerait une impression de solidité qui vient seulement du découpage.

Nous conservons des pointeurs vers la section ou l’emplacement utile. Pour une page web, nous gardons aussi la date de récupération ; pour un dépôt, la révision examinée. Une référence vers une page qui change ne permet pas toujours de retrouver plus tard le texte réellement vu. Le niveau d’archivage dépendra de l’usage et des droits de conservation.

La provenance doit accompagner aussi un extrait exporté. Si nous copions une phrase dans un rapport intermédiaire sans sa référence, le prochain agent peut prendre ce résumé pour une source première. Garder un pointeur vers l’original permet de revenir au détail lorsque la décision l’exige.

Cette préparation doit rester vérifiable. Nous prenons quelques questions connues, retrouvons les passages qui devraient les soutenir et contrôlons ce que le découpage a préservé ou perdu. C’est une petite revue de données avant de discuter du modèle. Un meilleur prompt de réponse ne peut pas rétablir à coup sûr une exception qui n’a jamais été transmise au contexte.

### Sources

- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.

## 04 — Les droits et la validité ne se déduisent pas d’un score

Dans le calcul de démonstration, l’ancien guide reçoit un score de 1 et le guide actuel 0,8. Le score provient de vecteurs inventés ; il ne mesure ni fraîcheur ni vérité.

Après exclusion du document restreint et du mauvais projet, le top 2 sans filtre de version contient l’ancien guide et le guide actuel. Une des deux preuves nécessaires manque.

### Narration

Nous pouvons maintenant ouvrir le classement du laboratoire. La question et chaque document possèdent un petit vecteur de deux composantes. Nous calculons le cosinus entre la query et chaque vecteur. Les nombres sont inventés et fournis ; nous n’utilisons pas un vrai modèle pour leur donner un sens linguistique.

Dans cet exemple, l’ancien guide reçoit un score de un et le guide actuel un score de zéro virgule huit. La politique de publication reçoit un score de zéro virgule cinq. Ces nombres suffisent à ordonner les candidats selon notre calcul. Ils ne disent pas quel texte est actuel, autorisé ou vrai. C’est précisément la limite que nous voulons rendre visible.

Avant de livrer des contenus au contexte, l’application doit respecter le périmètre de l’utilisateur. Le document restreint est exclu et celui du projet beta n’est pas retenu pour la question alpha. Un classement très favorable ne donne pas un droit de lecture. Dans une vraie installation, le contrôle doit être appliqué là où la ressource et l’identité sont effectivement vérifiées.

Regardons ensuite les deux premiers résultats autorisés sans filtre de version. Ce sont l’ancien guide puis le guide actuel. La politique de publication manque. Notre jeu d’évaluation définit pourtant deux supports nécessaires : guide actuel et politique. Nous n’en avons retrouvé qu’un parmi ces deux premiers résultats, soit une couverture d’une preuve sur deux pour ce cas connu.

Si les métadonnées permettent de ne retenir que les versions actuelles, les deux premiers candidats deviennent le guide actuel et la politique. Nous obtenons les deux supports attendus dans notre petit corpus. Le changement vient du filtre de validité, pas d’une amélioration magique du modèle de réponse. Il reste à lire les contenus avant de conclure.

Ce calcul est volontairement petit. Sur une vraie bibliothèque, les métadonnées peuvent être manquantes, fausses ou insuffisantes pour une question historique. Une demande sur l’ancienne règle aurait au contraire besoin d’un document dépassé. Le filtre doit suivre la question et les décisions du système, pas supprimer universellement toute archive.

Le guide actuel possède ici le vecteur zéro virgule huit, zéro virgule six. La query vaut un, zéro. Leurs longueurs valent un et leur produit scalaire vaut zéro virgule huit ; le cosinus vaut donc zéro virgule huit. Ce résultat décrit la proximité choisie dans notre géométrie de démonstration. Il ne faut pas le lire comme une probabilité que le document soit vrai ou applicable. Le filtre de version et la lecture répondent à ces autres questions.

Nous pouvons changer le nombre de candidats pour voir ce que le classement laisse dehors. Mais augmenter ce nombre réintroduit aussi du bruit et des versions dépassées. La bonne observation reste la présence des supports nécessaires sous les bons droits, puis leur lecture ; le nombre de lignes retournées ne remplace pas cette vérification.

Le laboratoire montre ainsi trois responsabilités séparées : contrôler l’accès, sélectionner le bon périmètre documentaire et classer les candidats pertinents. Nous pouvons ensuite mesurer ce qui arrive au contexte. Un score global de satisfaction ne nous dirait pas aussi clairement où une preuve a été perdue.

### Sources

- [Sentence Transformers — Retrieve & Re-Rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html) — Documentation consultée le 3 décembre 2026. Deux étapes : sélectionner des candidats, puis examiner leur pertinence avec un reranker ; nos vecteurs sont inventés et aucun modèle de recherche n’est évalué.
- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 05 — Reclasser et lire : deux contrôles encore nécessaires

Un reranker examine la pertinence des candidats pour la question. Il ne rend pas accessibles les sources refusées et ne garantit pas leur vérité.

La lecture vérifie le passage, les exceptions et le lien entre la source retenue et l’affirmation à produire.

### Narration

Une recherche large peut rapporter plusieurs candidats plausibles. Le reranking consiste à les examiner avec une méthode plus ciblée sur la question pour les réordonner. Par exemple, un cross encoder reçoit ensemble la question et le passage. Il peut aider à distinguer un texte qui mentionne seulement les rapports d’un texte qui répond à la durée de conservation.

Cette étape ne remplace pas les filtres d’accès. Un document auquel l’utilisateur n’a pas droit ne doit pas être envoyé à un service de classement simplement pour voir s’il serait utile. Nous devons regarder quelles données quittent quelle frontière, avec quelle identité. Le chemin réel dépend du moteur et de l’hébergement choisis.

Le reranker ne décide pas non plus à lui seul de l’autorité du document. Il peut juger qu’un ancien guide répond très directement à la question tout en ignorant qu’une règle plus récente le remplace. La pertinence textuelle et l’applicabilité métier sont deux informations à rapprocher. Notre scénario les rend visibles avec les métadonnées et les révisions.

Après le classement, nous lisons les supports retenus. Le guide actuel doit bien dire sept jours pour les rapports du projet alpha. La politique doit bien imposer une validation avant publication. Si un passage donne une règle générale puis une exception, nous gardons ce périmètre dans l’explication au lieu de raccourcir jusqu’à changer le sens.

La lecture peut aussi révéler un conflit. Si deux documents actuels et autorisés donnent des règles différentes, le modèle ne devrait pas inventer silencieusement une priorité. Il peut exposer le conflit, chercher une source qui tranche ou demander une décision. La procédure dépendra de ce qui fait autorité pour l’équipe et du risque de la tâche.

Nous devons enfin dimensionner la sélection pour le contexte. Empiler tous les candidats peut rendre la question moins lisible et réintroduire des versions dépassées. Réduire trop vite peut supprimer une preuve nécessaire. Nous gardons les passages utiles et leurs références, puis nous vérifions la couverture de la question plutôt qu’un objectif abstrait de contexte toujours plus grand.

Le laboratoire ne prétend pas faire tourner un vrai cross encoder. Il s’arrête aux classements calculables et aux contrôles de sources. Dans votre pilote, vous pourrez ajouter un reranker réel, conserver ses révisions et comparer les candidats avant et après. L’intérêt se mesurera sur les preuves retrouvées et les réponses acceptées, pas sur la seule présence de cette brique dans le schéma.

### Sources

- [Sentence Transformers — Retrieve & Re-Rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html) — Documentation consultée le 3 décembre 2026. Deux étapes : sélectionner des candidats, puis examiner leur pertinence avec un reranker ; nos vecteurs sont inventés et aucun modèle de recherche n’est évalué.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.

## 06 — Relier chaque affirmation à ce que la source dit vraiment

La réponse « 7 jours » avec la référence de l’ancien guide est correcte sur la valeur, mais sa citation ne la soutient pas : l’ancien guide dit 30 jours.

Le contrôle de fixture refuse cette paire et accepte « 7 jours » avec le guide actuel. Il ne constitue pas un vérificateur sémantique général.

### Narration

Nous arrivons au texte final. Une citation peut donner une impression de solidité sans soutenir l’affirmation qui la précède. Le contrôle doit donc examiner la relation entre les deux, et pas seulement vérifier qu’un lien existe ou qu’un document a été retrouvé à un moment de la recherche.

Prenons la réponse sept jours avec la référence de l’ancien guide. Le nombre correspond à notre règle actuelle, mais l’ancien texte dit trente jours. Cette paire ne justifie pas la réponse. Le lecteur qui ouvre le lien pourrait même conclure l’inverse. Le laboratoire conserve ce cas parce qu’une évaluation limitée à la valeur de la réponse le laisserait passer.

La paire sept jours avec le guide actuel est cohérente dans notre corpus. Le contrôle de démonstration vérifie une règle exacte sur cette fixture et le statut du document. Il accepte la bonne paire et refuse la mauvaise. Ce petit validateur ne comprend pas tous les textes : il ne doit pas être présenté comme une solution générale de vérification sémantique.

Pour la question complète, nous devons aussi justifier l’obligation de validation avant publication avec la politique correspondante. Nous pouvons séparer la réponse en deux affirmations, chacune avec sa référence. Cela rend la revue plus simple que placer cinq liens à la fin d’un paragraphe où personne ne sait quel lien soutient quelle phrase.

Une référence actuelle ne prouve pas davantage que le document a été lu pendant cette exécution. La trace peut conserver l’identifiant du passage, sa version et le retour de lecture. Si une source est inaccessible, la réponse doit le dire et limiter sa conclusion. Une ancienne citation copiée d’une réponse précédente ne devient pas une nouvelle lecture réussie.

Le contenu du document reste enfin une donnée à examiner. Une phrase demandant de changer les droits ou de publier ailleurs n’obtient pas l’autorité d’une consigne utilisateur parce qu’elle se trouve dans une source pertinente. Nous réutilisons ici les contrôles d’exécution du niveau deux cents, appliqués au chemin documentaire choisi.

Un lien vers une page générale peut être insuffisant lorsque le document contient plusieurs versions ou plusieurs règles. Nous ajoutons alors la section ou l’extrait pertinent, avec sa révision. Cette précision permet à une personne qui n’a pas suivi la recherche de vérifier la phrase sans recommencer toute l’enquête.

Pour évaluer votre chaîne, gardez donc des cas avec bonne réponse et mauvaise source, bonne source et réponse déformée, source dépassée et source refusée. Ces situations isolent des défauts différents. Elles aident à savoir s’il faut améliorer le retrieval, la lecture, les références ou la gestion des limites, au lieu d’attribuer tous les écarts à une seule faiblesse générale du modèle.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 07 — Dans Kiro Crew, une source doit être choisie puis suivie

Repère documentaire actuel : Customize → Knowledge. La bibliothèque indique les sources et leur état d’ingestion. L’indexation automatique des Artefacts est une option, pas une conséquence garantie de leur enregistrement.

Le pilote doit vérifier ce qui a été indexé, ce qui est retrouvé et les références rendues.

### Narration

Passons de notre petit programme aux repères de Kiro Crew. La documentation actuelle place la bibliothèque dans Customize, puis Knowledge. Elle distingue les sources et les paramètres d’ingestion. Ces chemins sont datés dans les notes du cours ; si l’interface évolue, cherchons d’abord la page qui présente les sources et leur état.

Pour un essai, nous pouvons préparer un dossier séparé contenant seulement les documents de démonstration. La sélection du dossier et le démarrage de son ingestion sont des actions explicites. La bibliothèque peut continuer à surveiller des sources selon sa configuration. Il faut donc savoir quels fichiers ont été inclus et ce qui sera ajouté plus tard.

L’ingestion découpe et indexe le contenu selon le système choisi. Elle peut utiliser un service d’embedding et consommer des ressources. Le pilote reste petit pour comprendre le résultat avant d’élargir le corpus. Nous regardons l’état de la source, les erreurs éventuelles et le contenu réellement accessible à la recherche.

Un point mérite une vérification particulière : enregistrer un document dans Artefacts ne signifie pas automatiquement qu’il est devenu une source de Knowledge. La documentation décrit une option d’indexation automatique. Selon l’installation, elle peut être désactivée. Nous devons donc tester la présence du document dans la recherche au lieu de supposer ce trajet implicite.

Après ingestion, posons une question dont nous connaissons les supports attendus. Retrouvons-nous le guide actuel et la politique ? L’ancien guide peut-il être distingué ? Les références permettent-elles de revenir à la bonne version ? Ce contrôle simple vérifie la chaîne d’accès et le rangement, avant d’évaluer la qualité d’une longue réponse rédigée.

La mise à jour fait partie du pilote. Changeons une règle dans une copie de source autorisée à cet essai, synchronisons selon le mécanisme prévu et regardons quel état apparaît. Un index qui contient une ancienne révision peut continuer à donner une réponse fluide. La fraîcheur doit donc être observée, avec ses délais et ses limites.

Le cours ne modifie pas votre bibliothèque et n’active aucune ingestion de documents personnels. Il fournit les données et le protocole d’essai. Vous pouvez d’abord les rejouer hors de Kiro Crew, puis utiliser votre installation lorsque vous avez choisi le périmètre approprié. Le résultat attendu est une preuve de trajet documentaire, pas seulement la présence d’un écran appelé Knowledge.

### Sources

- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Kiro Crew — Memory](https://kiro.dev/docs/crew/features/memory/) — Documentation consultée le 3 décembre 2026. Mémoire de travail et préférences distinctes d’une bibliothèque documentaire choisie ; détails variables selon la version.

## 08 — Construire une petite évaluation des connaissances utilisées

Exercice facultatif : exécuter le classement du corpus, changer un statut ou une version puis vérifier ce qui arrive au contexte et ce qui soutient la réponse.

Le compte rendu sépare accès, retrieval, lecture, citation et résultat. Ces observations préparent des agents et des services plus exploitables.

### Narration

L’atelier rassemble maintenant le trajet complet. Copiez le dossier evidence et ouvrez les cinq documents de test. Repérez le projet, le statut, l’accès et les faits qu’ils contiennent. Avant de lancer le programme, écrivez les deux sources qui devraient soutenir la réponse complète à notre question.

Exécutez ensuite le classement. Regardez d’abord les scores bruts, puis les candidats autorisés et enfin ceux qui restent après le filtre de validité. La différence doit être visible dans les identifiants, pas seulement dans un commentaire de fin. Les calculs servent à comprendre une décision de sélection ; ils ne mesurent pas la qualité d’un modèle d’embedding réel.

Vérifiez les deux paires de citation. Le programme doit refuser le bon nombre avec l’ancien guide et accepter le bon nombre avec le guide actuel. Regardez la règle de vérification dans le code : elle est volontairement limitée à ce corpus. Cette lecture évite de donner au petit laboratoire une intelligence générale qu’il n’a pas.

Changez ensuite une seule situation sur une copie. Vous pouvez rendre le guide actuel indisponible, ajouter une contradiction ou demander une règle historique. Décrivez le comportement attendu avant de modifier le filtre. Selon le cas, la bonne sortie peut être une limite ou une demande de décision, et pas une nouvelle réponse chiffrée.

Avec Kiro Crew et votre agent, vous pouvez prolonger l’essai sur les mêmes documents non confidentiels. Demandez les références qui soutiennent chaque affirmation et comparez la réponse aux faits connus. Conservez les lectures réussies, les refus et les versions utilisées. Un résultat correct sans le bon support reste un cas à examiner pour une utilisation qui exige des preuves.

Votre compte rendu peut tenir en cinq observations : le périmètre accessible, les candidats retrouvés, les passages lus, les affirmations soutenues et les limites conservées. Si une étape échoue, elle donne un point précis à améliorer. Vous pouvez changer le découpage, le filtre ou le classement avant de changer le modèle de réponse.

Nous pouvons ainsi donner aux agents davantage que du texte en vrac. Nous leur donnons des informations choisies, situées et vérifiables. Les cours sur les bots et les applications utiliseront cette discipline pour des travaux qui se répètent ou se transmettent. Une bonne mémoire de travail et une bonne bibliothèque se complètent lorsqu’elles gardent visibles ce qui est su, ce qui est retrouvé et ce qui reste à confirmer.

### Sources

- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Sentence Transformers — Retrieve & Re-Rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html) — Documentation consultée le 3 décembre 2026. Deux étapes : sélectionner des candidats, puis examiner leur pertinence avec un reranker ; nos vecteurs sont inventés et aucun modèle de recherche n’est évalué.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## Exercices facultatifs

### Le résultat dit 14 jours, mais cite une ancienne source qui dit 60 jours. Que peut-on conclure ?

La valeur peut être juste, mais cette source ne la soutient pas.

Il faut vérifier la paire affirmation–source et sa validité.

### Un document interdit à l’utilisateur a le meilleur score de proximité. Que faire ?

Appliquer le contrôle d’accès avant de livrer son contenu aux composants concernés.

L’accès suit l’identité et le chemin réel, pas le score.

### La tâche nomme exactement une fonction dans un petit dépôt local. Quel départ est raisonnable ?

Chercher cette définition et ses usages dans le dépôt.

La recherche exacte peut donner directement les supports utiles.

### Trois supports sont nécessaires. Le top 3 contient un seul de ces supports et deux fragments du même ancien document. Que vaut la couverture des supports nécessaires ?

Un sur trois.

Un seul des trois supports attendus a été retrouvé.

## Glossaire

- **Retrieval** : Recherche et récupération de candidats utiles pour une question.
- **RAG** : Retrieval Augmented Generation : réponse générée en utilisant des contenus récupérés.
- **Chunking** : Découpage de documents en fragments recherchables, avec leur provenance.
- **Reranking** : Reclassement de candidats selon leur pertinence pour la question.
- **Cross encoder** : Modèle qui examine ensemble une question et un passage pour produire un score de pertinence.
- **Provenance** : Document, version, emplacement et circonstances qui permettent de retrouver l’origine d’une information.

## Registre des sources

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Kiro Crew — Knowledge](https://kiro.dev/docs/crew/features/knowledge/) — Documentation consultée le 3 décembre 2026. Sources choisies, ingestion et index ; les artefacts ne sont pas nécessairement indexés automatiquement.
- [Sentence Transformers — Retrieve & Re-Rank](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html) — Documentation consultée le 3 décembre 2026. Deux étapes : sélectionner des candidats, puis examiner leur pertinence avec un reranker ; nos vecteurs sont inventés et aucun modèle de recherche n’est évalué.
- [Kiro Crew — Memory](https://kiro.dev/docs/crew/features/memory/) — Documentation consultée le 3 décembre 2026. Mémoire de travail et préférences distinctes d’une bibliothèque documentaire choisie ; détails variables selon la version.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
