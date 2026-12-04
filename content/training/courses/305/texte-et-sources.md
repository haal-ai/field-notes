# 305 — Construire une application Kiro Crew et garder des interfaces ouvertes

Du rapport de versions à une petite application : prévisualiser, enregistrer un brouillon cohérent et comprendre qui réalise chaque opération.

## Objectif

Construire une fonction utile avec une interface, un backend vérifiable et un cœur réutilisable hors de Kiro Crew.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Commencer par les deux actions utiles

Release Lab propose deux actions : prévisualiser le rapport, puis enregistrer un brouillon correspondant aux mêmes entrées. L’exemple fourni fonctionne sans appel de modèle et sans publication externe.

### Narration

Votre prototype d’application fonctionne dans Kiro Crew. Comment en faire un outil utile sans enfermer toute sa logique dans cette interface ? Nous allons séparer le service rendu, ses données et les adaptations qui le relient à un agent ou à une application.

Dans le cours précédent, nous avons donné une responsabilité à un bot. Pour suivre son travail, une conversation peut suffire au départ. Mais quand une personne doit comparer des entrées, relire un rapport et conserver un brouillon, une petite application peut rendre les décisions plus visibles. Nous allons construire cette surface sans ajouter de fonctions qui ne servent pas encore le besoin.

Notre exemple s’appelle Release Lab. Il reprend le rapport de versions du laboratoire : une liste de publications et de brouillons, avec leurs identifiants, leurs versions et leurs sources. La première action affiche le rapport correspondant à ces données. La seconde enregistre un brouillon de ce même résultat. Aucun envoi vers une messagerie ne fait partie de l’application.

La question à résoudre est simple : comment éviter de sauvegarder un rapport différent de celui que la personne vient de relire ? Entre les deux actions, elle peut changer une version dans le formulaire. Nous devons rendre ce changement visible et empêcher la confusion. Le cœur du problème porte donc sur la cohérence entre une entrée, une prévisualisation et une sauvegarde.

Nous choisissons trois états visibles pour commencer : aucune prévisualisation, prévisualisation prête et brouillon enregistré. Une erreur de données ou une entrée modifiée doit ramener vers une action claire. Un bouton disant terminé sans référence de fichier ne permettrait pas de retrouver le résultat. Nous afficherons donc aussi la référence du brouillon produit par le backend.

Les règles de sélection sont déjà connues. Nous n’allons pas réexpliquer comment retenir la dernière occurrence de chaque identifiant. Nous réutilisons le même code de domaine et ses tests. Ce choix donne un point stable à l’application : si le rapport change alors que les données et cette version du code restent identiques, nous savons où commencer le diagnostic.

Une application liée à l’IA n’a pas besoin d’utiliser un modèle pour chaque opération. Ici, trier des publications, vérifier des champs et enregistrer un texte sont des fonctions déterministes. Ajouter un appel de modèle à ces étapes rendrait les sorties plus variables sans résoudre notre problème. Un modèle pourra aider plus tard pour une synthèse, dans une fonction séparée et avec ses propres critères.

Nous disposerons de deux surfaces pour le même service : une page autonome locale et un adaptateur pour Kiro Crew. Ce double accès rendra la séparation concrète. Le rapport et les règles pourront rester utiles si nous changeons d’interface. Nous allons maintenant suivre une action depuis le bouton jusqu’au fichier, en nommant les responsabilités à chaque frontière.

### Sources

- [Kiro Crew — Apps](https://kiro.dev/docs/crew/apps/) — Documentation consultée le 3 décembre 2026. Une app peut rassembler UI, backend, outils et assets ; installation et activation sont distinctes.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 02 — Séparer ce que voit la personne et ce qui agit

La surface affiche et recueille les actions. Le backend contrôle les opérations. Le cœur métier sélectionne les versions et produit le rapport. L’adaptateur relie ce service à son environnement.

### Narration

Partons du bouton Prévisualiser. La page lit les données du formulaire et les transmet au backend. Celui-ci vérifie leur forme, appelle le code de sélection, puis renvoie le rapport. La page affiche le texte reçu. Chacune de ces étapes peut être examinée séparément, ce qui facilite aussi bien le test que le remplacement d’un composant.

La surface ne doit pas être le seul endroit où une règle importante existe. Une personne peut appeler directement une route sans cliquer sur le bouton prévu. Un autre client peut envoyer un ancien format. Le backend doit donc valider les entrées qu’il reçoit. Le formulaire aide l’utilisateur ; il ne constitue pas à lui seul une frontière de confiance pour le service.

Le cœur métier contient les fonctions qui ne dépendent pas de l’écran ni du transport. Dans notre paquet, il sélectionne les lignes utiles et construit le texte Markdown. Il peut être appelé depuis un test, un script local ou une route HTTP. H T T P désigne le protocole de communication utilisé ici entre le navigateur et le serveur. Il transporte une demande ; il ne définit pas la règle de sélection du rapport.

L’adaptateur traduit les conventions de l’environnement. La version autonome reçoit des requêtes sur une adresse locale. La version Kiro Crew déclare des routes dans l’espace de l’application et utilise le dossier de données fourni par l’hôte. Les deux appellent les mêmes fonctions de service. Si le contrat reste stable, changer cet adaptateur ne demande pas de réécrire les critères métier.

Regardons une erreur concrète : une ligne n’a pas de source. Le cœur refuse l’entrée. Le backend transforme ce refus en réponse d’erreur exploitable. L’interface montre le problème et ne propose pas de sauvegarder une réussite imaginaire. La même erreur doit rester compréhensible pour un client sans écran. C’est pourquoi l’état retourné fait partie du contrat, au même titre que le texte du rapport.

Cette séparation ne signifie pas multiplier les services déployés. Nos fichiers peuvent vivre dans le même petit paquet et le même processus. Nous séparons d’abord les responsabilités et les dépendances dans le code. Une architecture lisible peut rester très compacte tant que sa taille et ses contraintes le permettent.

Pour le vérifier, on peut lancer les tests du cœur sans ouvrir Kiro Crew, puis le service local sans modèle. Si une panne du service d’inférence empêche malgré tout notre tri déterministe, nous avons probablement créé un couplage inutile. Ce test de séparation est plus parlant qu’un dessin rempli de composants. Passons maintenant au contenu exact des demandes et des réponses.

### Sources

- [Kiro Crew — Build your first app](https://kiro.dev/docs/crew/apps/build-first-app/) — Documentation consultée le 3 décembre 2026. Structure d’un paquet d’application et essai local ; publication dans un registre distincte de l’exercice.
- [Kiro Crew — SDK / API reference](https://kiro.dev/docs/crew/apps/sdk/) — Documentation consultée le 3 décembre 2026. Client HTTP de l’application et composants UI ; adaptateur fourni et testé sans installation dans le Crew utilisateur.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 03 — Définir un contrat que les deux surfaces peuvent respecter

POST /preview reçoit records et renvoie le rapport et input_hash. POST /draft reçoit les mêmes données et expected_hash. Une entrée invalide donne 400 ; une empreinte devenue différente donne 409.

### Narration

Le service doit annoncer ce qu’il attend et ce qu’il garantit. Pour Prévisualiser, notre demande contient un objet avec une liste nommée records. Chaque ligne porte les champs du rapport. La réponse contient un état, le texte calculé et une empreinte des données. Nous utilisons du JSON, un format de données textuel que le navigateur et Python savent lire sans partager leur code interne.

L’empreinte est calculée sur une représentation stable de l’entrée. Deux objets dont seules les clés sont rangées autrement donnent la même représentation canonique. En revanche, changer une version ou l’ordre des lignes change l’empreinte, car cet ordre porte un sens dans notre contrat. Le calcul utilise SHA deux cent cinquante-six, une fonction de hachage qui résume les octets en une valeur de taille fixe.

Cette empreinte sert à comparer deux états d’entrée. Elle n’est ni un mot de passe, ni une signature de la personne, ni une autorisation d’écrire. Un client capable de recalculer la même valeur peut la fournir. Notre démonstration vérifie une cohérence de contenu ; elle ne prouve pas qu’une personne a réellement lu ou approuvé la prévisualisation.

Pour Enregistrer, le client renvoie les données et l’empreinte attendue. Le backend recalcule le rapport et l’empreinte avant toute écriture. Si les valeurs diffèrent, il répond par un conflit, avec le code quatre cent neuf. La personne doit alors prévisualiser les nouvelles données. Nous ne sauvegardons pas silencieusement un ancien rapport sous les nouvelles entrées.

Une entrée mal formée produit une autre réponse, avec le code quatre cents. Cela permet au client de distinguer corriger les champs et refaire une prévisualisation. Une erreur interne inattendue demande encore un autre traitement dans un service exploité. Le code de démonstration reste petit, mais le vocabulaire d’état doit déjà éviter de confondre toutes les situations en une seule réponse vide.

Nous séparons enfin la forme et le sens. Un objet peut être du JSON valide et contenir une version vide ou un état inconnu. Le parseur accepte sa syntaxe, puis les règles métier le refusent. Réciproquement, une réponse bien formée ne prouve pas que le rapport sélectionne les bonnes lignes. Les tests de la formation trois cent deux restent nécessaires.

Pour suivre une erreur entre les couches, nous pouvons aussi conserver un identifiant de demande dans les journaux du pilote. Cet identifiant relie les événements sans recopier tout le formulaire. Le guide demande de choisir les données de journal réellement utiles et leur durée de conservation. Une trace de diagnostic ne doit pas devenir, par commodité, une deuxième collection de documents métier sans propriétaire.

Le contrat conserve donc des exemples de réussite, d’entrée invalide et de conflit. Ils servent aux deux surfaces et aux tests sans écran. Si nous changeons un champ obligatoire, ces exemples doivent évoluer avec le service. Cette petite discipline évite qu’une interface affiche encore un succès alors que les réponses du service ne sont plus compatibles.

### Sources

- [Python — http.server](https://docs.python.org/3/library/http.server.html) — Documentation consultée le 3 décembre 2026. Serveur de démonstration limité à la machine locale, pas une architecture de production partagée.
- [Python — hashlib](https://docs.python.org/3/library/hashlib.html) — Documentation consultée le 3 décembre 2026. Empreinte SHA-256 des données du laboratoire ; cohérence distincte de l’authentification et de l’approbation.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 04 — Rejouer le changement qui crée une mauvaise sauvegarde

Le formulaire invalide sa prévisualisation dès qu’il change. Le backend refait le contrôle indépendamment. Le test modifie une version entre les deux appels et attend un refus sans fichier créé.

### Narration

Rejouons maintenant l’erreur qui justifie ces choix. Alice prévisualise un rapport avec la version un point un de la publication R un. Elle voit le bon texte. Avant d’enregistrer, elle remplace cette version par un point deux dans les données. Le rapport affiché ne décrit plus l’entrée courante. Sans règle explicite, un bouton peut enregistrer l’un en donnant l’impression d’avoir conservé l’autre.

Notre première réponse est visible dans l’interface. Toute modification du formulaire efface l’état de prévisualisation et désactive la sauvegarde. La personne comprend qu’une nouvelle lecture du résultat est nécessaire. Ce comportement réduit les erreurs de manipulation, mais le backend doit encore résister à une demande envoyée directement ou à une page plus ancienne.

Le test de service contourne donc le bouton. Il obtient une première empreinte, modifie une donnée, puis demande une sauvegarde avec cette ancienne empreinte. Le résultat attendu est le conflit prévu par le contrat. Nous vérifions aussi le dossier de sortie : aucun brouillon ne doit être créé par cette demande refusée. Le code de réponse seul ne suffirait pas si un fichier avait été écrit avant le contrôle.

Avec des données inchangées, le service peut enregistrer le rapport. Le nom du fichier est dérivé de l’empreinte calculée côté backend, dans son propre dossier de brouillons. Le client ne choisit pas un chemin libre sur la machine. La réponse fournit une référence relative que l’interface peut montrer. Un téléchargement explicite permet ensuite de récupérer le texte depuis la page autonome.

Cette identité de contenu a une conséquence : refaire exactement la même sauvegarde vise le même brouillon. Ce choix convient à notre exercice. Il ne définit pas automatiquement une politique de versions éditoriales, de signatures ou de conservation réglementaire. Si le besoin devient garder chaque approbation séparément, il faudra représenter cet événement et sa personne responsable dans un registre adapté.

Le service de démonstration n’est pas un système complet de transactions concurrentes. Deux utilisateurs, une panne pendant une écriture ou plusieurs machines demanderont des garanties supplémentaires. Nous n’allons pas cacher ces questions derrière le mot backend. Nous gardons une fonction bornée, dont nous pouvons expliquer les écritures et les limites, puis décidons lesquelles renforcer pour un vrai pilote.

Nous avons maintenant un contrôle observable : modifier l’entrée produit un conflit et ne crée pas de brouillon ; garder l’entrée produit un fichier qui correspond au texte calculé. Ce sont ces comportements que nous allons emporter dans Kiro Crew, plutôt que réécrire la fonction directement dans une conversation ou dans l’interface.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Python — hashlib](https://docs.python.org/3/library/hashlib.html) — Documentation consultée le 3 décembre 2026. Empreinte SHA-256 des données du laboratoire ; cohérence distincte de l’authentification et de l’approbation.

## 05 — Raccorder l’application à Kiro Crew

Le paquet App Kit fournit un manifest, une entrée UI et des routes backend. L’application utilise son propre espace /api/apps/do-tank-release-lab/. Le cours ne l’installe ni ne l’active dans votre Crew.

### Narration

Ouvrons le paquet destiné à Kiro Crew. Le manifest décrit le nom de l’application, son entrée d’interface et ses contributions backend. L’interface est un composant React ; les routes relient deux opérations de notre service aux conventions de l’hôte. Le paquet fourni contient aussi le cœur métier, pour que ces règles restent faciles à lire et à tester.

Le backend expose Prévisualiser et Enregistrer dans l’espace de l’application. L’interface utilise le client fourni par le kit de développement de Crew pour appeler ces routes. Le kit est souvent appelé SDK, pour Software Development Kit. Nous lui confions l’intégration avec l’hôte, sans déplacer une clé secrète dans le code visible du navigateur.

Le manifest déclare l’accès à notre propre espace d’API. Il ne demande pas d’agent, de planning ou d’envoi externe. Il faut cependant lire la portée réelle de ces déclarations. Dans la référence consultée, le contrôle décrit pour permissions porte sur la liste des routes API ; les autres marqueurs de cette section restent déclaratifs. Écrire network false ne constitue donc pas à lui seul une isolation réseau du processus backend.

La confiance doit porter sur le code effectivement chargé et sur l’environnement qui l’exécute. Une application backend peut réaliser des opérations au nom de son hôte selon les mécanismes disponibles. Pour le pilote, nous relisons les routes, les dépendances, les fichiers de données et les opérations attendues. Nous n’installons pas un paquet inconnu en supposant qu’un champ de manifest bloque tout le reste.

Notre adaptateur utilise le dossier de données donné à l’application par son contexte. Les brouillons y restent séparés du code du paquet. Cette organisation aide à mettre à jour l’interface sans faire disparaître les résultats. Elle ne démontre pas à elle seule une isolation par utilisateur dans une installation partagée : si ce besoin existe, il faut définir les identités, les droits et les chemins correspondants.

Dans Crew, installer et activer sont deux étapes distinctes. Le guide de l’exercice demande de vérifier le nom et le contenu du paquet, puis les informations de confiance affichées avant activation. La production de ce cours n’a pas modifié votre liste d’applications. Nous avons vérifié l’adaptateur et les routes en environnement de test, sans revendiquer une installation réelle dans votre instance.

Le résultat recherché reste modeste : retrouver les deux actions et les mêmes erreurs dans une autre surface. Si l’environnement refuse une route ou ne charge pas le composant, nous distinguons ce problème d’intégration du calcul du rapport. La version autonome permet de continuer à examiner le service pendant que nous corrigeons le raccordement à l’hôte.

### Sources

- [Kiro Crew — Apps](https://kiro.dev/docs/crew/apps/) — Documentation consultée le 3 décembre 2026. Une app peut rassembler UI, backend, outils et assets ; installation et activation sont distinctes.
- [Kiro Crew — Manifest reference](https://kiro.dev/docs/crew/apps/manifest/) — Documentation consultée le 3 décembre 2026. Contributions, backend et permissions ; seule permissions.api est indiquée comme contrôlée dans cette section, les autres marqueurs restent déclaratifs.
- [Kiro Crew — SDK / API reference](https://kiro.dev/docs/crew/apps/sdk/) — Documentation consultée le 3 décembre 2026. Client HTTP de l’application et composants UI ; adaptateur fourni et testé sans installation dans le Crew utilisateur.
- [Kiro Crew — Build your first app](https://kiro.dev/docs/crew/apps/build-first-app/) — Documentation consultée le 3 décembre 2026. Structure d’un paquet d’application et essai local ; publication dans un registre distincte de l’exercice.

## 06 — Ajouter un modèle seulement là où il apporte quelque chose

Une future synthèse peut appeler un service de modèle derrière une interface backend. Les fonctions de sélection, de cohérence et de sauvegarde restent déterministes. Le fournisseur et les capacités demandées doivent être explicites.

### Narration

Imaginons maintenant une évolution utile : après le rapport exact des versions, une personne demande une courte synthèse des changements importants. Cette fonction peut bénéficier d’un modèle. Nous ajoutons alors une opération distincte, qui reçoit le rapport et retourne une proposition de synthèse avec ses références. La fonction de sélection reste identique et peut toujours fonctionner sans ce service.

L’appel de modèle passe par le backend ou un service approprié, avec les secrets et les contrôles prévus. La surface connaît la demande et son état, pas une clé d’accès copiée dans une page. Nous choisissons un contrat qui décrit le résultat attendu : langue, sources autorisées, longueur et comportement si les documents ne suffisent pas. Une belle synthèse sans appui ne remplace pas le rapport vérifiable.

Pour changer de fournisseur, il faut examiner plus que l’adresse du serveur. Deux services peuvent accepter une forme de requête proche et traiter différemment les outils, les sorties structurées, les limites ou les erreurs. L’adaptateur doit annoncer les capacités dont cette fonction dépend. Nos exemples d’acceptation doivent être rejoués sur la nouvelle combinaison avant de lui donner le même rôle.

Nous pouvons également proposer une action dans une session d’agent plutôt qu’un appel direct de génération. Le harness reprend alors sa responsabilité sur les outils et le déroulement du travail. La surface doit montrer qu’une opération longue est en cours, permettre de retrouver son résultat et gérer son interruption. Un simple bouton qui ouvre un chat ne devient pas automatiquement un suivi fiable de tâche.

Les protocoles étudiés au niveau deux cents gardent ici leur place précise. Une interface d’agent, un outil exposé à l’agent et un endpoint de génération ne sont pas interchangeables parce qu’ils transportent du texte. Nous choisissons la frontière dont l’application a besoin. Notre petite prévisualisation ne demande ni de découvrir des outils externes ni de déléguer à un autre agent.

Pour préparer cette extension sans dépense, le guide propose un double de test. Il renvoie une synthèse connue ou une erreur contrôlée. Nous vérifions l’état de l’écran et les conditions de sauvegarde, sans appeler de modèle. Ce test ne mesure pas la qualité d’une vraie synthèse ; il vérifie que l’application reste compréhensible lorsque sa dépendance réussit, échoue ou répond trop tard.

Le bénéfice de cette séparation est concret : une indisponibilité de génération ne bloque pas la consultation du rapport exact. La personne peut lire les données et produire son brouillon selon les règles prévues. Le modèle devient une aide située dans le travail, avec un résultat à vérifier, plutôt qu’une dépendance cachée de toutes les actions de l’application.

### Sources

- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [Kiro Crew — SDK / API reference](https://kiro.dev/docs/crew/apps/sdk/) — Documentation consultée le 3 décembre 2026. Client HTTP de l’application et composants UI ; adaptateur fourni et testé sans installation dans le Crew utilisateur.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 07 — Vérifier un parcours complet et ses échecs

Le contrôle couvre le cœur métier, les réponses HTTP, les routes App Kit et le parcours de la page autonome. Un adaptateur testé hors de Crew ne prouve pas encore son installation et son usage dans une instance réelle.

### Narration

Nous avons séparé les fonctions pour pouvoir vérifier le parcours de plusieurs façons. Les tests du cœur contrôlent les règles du rapport. Les tests du service regardent les états, les empreintes et les fichiers. Les tests HTTP vérifient que le client reçoit les réponses prévues. Enfin, la page autonome permet de voir ce qui arrive réellement à la personne devant le formulaire.

Le scénario normal commence avec les données fournies. Prévisualiser affiche les deux publications retenues, avec leurs bonnes versions et leurs sources. Enregistrer produit un brouillon dont le contenu est égal au rapport. Nous conservons le résultat du test et la liste des fichiers créés dans le dossier temporaire. Cette preuve est plus utile qu’une capture où seul le mot succès apparaît.

Le deuxième scénario modifie les données après la prévisualisation. Le bouton doit être désactivé dans la page. Un appel direct avec l’ancienne empreinte doit encore être refusé par le service. Nous vérifions ainsi deux responsabilités complémentaires. Si seule la première fonctionne, le parcours est confortable mais le backend dépend trop de la bonne volonté de son client.

Le troisième scénario présente une entrée invalide. L’erreur doit être lisible, le rapport précédent ne doit pas être annoncé comme le résultat de la nouvelle entrée et aucun brouillon nouveau ne doit apparaître. Un écran peut conserver une zone de texte pour aider à corriger, mais il doit indiquer clairement quel résultat reste valable et lequel ne l’est plus.

Nous vérifions aussi l’adaptateur App Kit par des requêtes de test et un contexte temporaire. Cela contrôle les chemins des routes et la manière dont elles utilisent le dossier de données. Le code de l’hôte accepte une description structurée des routes ; notre adaptateur reste petit. Ce test n’équivaut pas au chargement du composant dans toutes les versions de Crew, et le compte rendu garde cette limite explicite.

Quand un essai échoue, nous suivons la frontière atteinte. Aucun appel n’apparaît côté serveur : regardons la page ou son adresse. La requête arrive mais ses données sont refusées : lisons le contrat et le message. Le calcul réussit mais le fichier manque : examinons la cible et l’écriture. Cette méthode évite de changer le modèle quand la fonction en cause n’en utilise aucun.

Le paquet garde donc les commandes de test, leurs résultats et un parcours manuel facultatif. Pour un vrai pilote Crew, une personne ajoutera la version de l’hôte, l’installation, l’activation et les observations dans cette surface. Les preuves existantes donnent un point de départ reproductible ; elles ne doivent pas être renommées validation complète du produit pour remplir une case.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Kiro Crew — SDK / API reference](https://kiro.dev/docs/crew/apps/sdk/) — Documentation consultée le 3 décembre 2026. Client HTTP de l’application et composants UI ; adaptateur fourni et testé sans installation dans le Crew utilisateur.
- [Python — http.server](https://docs.python.org/3/library/http.server.html) — Documentation consultée le 3 décembre 2026. Serveur de démonstration limité à la machine locale, pas une architecture de production partagée.

## 08 — Livrer une petite capacité que quelqu’un peut reprendre

Le paquet rassemble code, contrat, commandes, données fictives et résultats. Le guide distingue l’essai autonome, le test des routes et le pilote Crew facultatif. Désactiver l’app et conserver ses données font partie du relais.

### Narration

Une application devient utile quand une autre personne peut la lancer, retrouver ses résultats et comprendre ses limites. Notre livraison contient donc plus que les fichiers d’interface. Elle garde le contrat, les données fictives, les tests et un guide de reprise. Le destinataire doit pouvoir vérifier une action sans reconstituer la conversation qui a conduit à l’écrire.

Le premier parcours du guide reste autonome. On démarre le petit serveur local fourni, puis on ouvre son adresse dans le navigateur. L’écoute est limitée à la machine locale. Ce serveur ne fournit pas un système d’authentification destiné à un usage partagé de production. Il permet de comprendre et de vérifier les opérations sans installer l’application dans une instance de travail.

Le deuxième parcours examine le paquet App Kit. On lit le manifest, les routes et les opérations de fichiers, puis on suit la procédure d’installation de la version Crew utilisée. L’activation fait partie d’un essai facultatif sur une instance adaptée. Le compte rendu doit dire ce qui a été réellement observé dans cette instance, au lieu de recopier le résultat de la version autonome.

Avant d’étendre l’application, nous demandons qui utilisera la nouvelle fonction et quel résultat doit changer. Ajouter une synthèse, un bot ou un envoi demande des critères et des contrôles supplémentaires. Nous pouvons le faire progressivement. Il n’est pas nécessaire de transformer d’emblée le rapport de deux lignes en une plateforme complète avec tous les mécanismes de l’écosystème.

Le relais prévoit aussi l’arrêt. Nous notons comment fermer le serveur autonome ou désactiver l’application, où se trouvent les brouillons et comment les exporter. Désactiver une surface ne signifie pas supprimer ses données. Si une future version ajoute des tâches récurrentes, leur arrêt devra être traité séparément, comme nous l’avons vu dans le cours trois cent quatre.

Pour l’exercice, vous pouvez ajouter au rapport un total des publications retenues. Commencez par écrire un exemple attendu et sa règle, puis faites évoluer le cœur et ses tests. Vérifiez que les deux surfaces utilisent toujours le même service. Vous pouvez aussi modifier le texte d’une erreur et constater que cela ne demande aucun appel de modèle. Le guide propose ces changements sans publication externe.

Nous avons construit une capacité modeste mais complète : une entrée, une opération, une réponse et un effet de fichier vérifiable. Elle montre comment une surface Crew peut rester ouverte sur un cœur portable. La formation suivante élargira le regard vers le service d’inférence partagé qui pourrait alimenter la synthèse, avec ses utilisateurs, ses ressources et ses responsabilités d’exploitation.

### Sources

- [Kiro Crew — Build your first app](https://kiro.dev/docs/crew/apps/build-first-app/) — Documentation consultée le 3 décembre 2026. Structure d’un paquet d’application et essai local ; publication dans un registre distincte de l’exercice.
- [Kiro Crew — Apps](https://kiro.dev/docs/crew/apps/) — Documentation consultée le 3 décembre 2026. Une app peut rassembler UI, backend, outils et assets ; installation et activation sont distinctes.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## Exercices facultatifs

### Le bouton Enregistrer est désactivé après une modification. Quel contrôle reste nécessaire ?

Le backend doit vérifier lui-même les données et l’empreinte.

Les deux contrôles servent des responsabilités différentes.

### Une demande porte la bonne empreinte. Qu’est-ce que cela démontre ici ?

Les données correspondent à l’empreinte attendue ; les droits restent une autre question.

Le hachage vérifie la cohérence de contenu dans le contrat.

### La route App Kit répond dans un test isolé. Quelle étape reste à qualifier pour un pilote Crew ?

Le chargement, l’activation et le parcours dans la version Crew retenue.

Le test de route et l’usage dans l’hôte sont deux périmètres.

### Quel choix facilite le remplacement de la surface ?

Garder le cœur métier indépendant et tester son contrat.

Les adaptateurs peuvent changer autour de ce cœur.

## Glossaire

- **Backend** : Partie du service qui contrôle et réalise les opérations derrière l’interface.
- **Adaptateur** : Petit composant qui traduit un contrat vers les conventions d’un environnement.
- **SHA-256** : Fonction de hachage utilisée ici pour comparer des entrées ; pas une autorisation.
- **SDK** : Software Development Kit : outils et interfaces d’intégration proposés aux développeurs.
- **HTTP** : Hypertext Transfer Protocol : protocole de demandes et de réponses utilisé par le service.
- **Contrat** : Entrées, sorties, erreurs et comportements attendus à une frontière.

## Registre des sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [Kiro Crew — Apps](https://kiro.dev/docs/crew/apps/) — Documentation consultée le 3 décembre 2026. Une app peut rassembler UI, backend, outils et assets ; installation et activation sont distinctes.
- [Kiro Crew — Manifest reference](https://kiro.dev/docs/crew/apps/manifest/) — Documentation consultée le 3 décembre 2026. Contributions, backend et permissions ; seule permissions.api est indiquée comme contrôlée dans cette section, les autres marqueurs restent déclaratifs.
- [Kiro Crew — Build your first app](https://kiro.dev/docs/crew/apps/build-first-app/) — Documentation consultée le 3 décembre 2026. Structure d’un paquet d’application et essai local ; publication dans un registre distincte de l’exercice.
- [Kiro Crew — SDK / API reference](https://kiro.dev/docs/crew/apps/sdk/) — Documentation consultée le 3 décembre 2026. Client HTTP de l’application et composants UI ; adaptateur fourni et testé sans installation dans le Crew utilisateur.
- [Python — http.server](https://docs.python.org/3/library/http.server.html) — Documentation consultée le 3 décembre 2026. Serveur de démonstration limité à la machine locale, pas une architecture de production partagée.
- [Python — hashlib](https://docs.python.org/3/library/hashlib.html) — Documentation consultée le 3 décembre 2026. Empreinte SHA-256 des données du laboratoire ; cohérence distincte de l’authentification et de l’approbation.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
