# 505 — Protocoles et plateformes : que peut-on changer de fournisseur ?

Conserver le travail lorsque les fournisseurs changent : suivons la surface, l’agent, les outils et le modèle pour voir ce que les protocoles rendent réellement remplaçable.

## Objectif

Séparer interface, agent, outils, modèles et hébergement ; identifier ce que les protocoles rendent remplaçable.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Changer une pièce sans refaire tout le travail

Question : **que garde l’entreprise lorsqu’elle change un maillon ?** Un même dépôt et une même tâche servent à comparer les chemins.

### Narration

Notre équipe veut conserver sa façon de travailler tout en changeant d’agent ou de fournisseur de modèles. Elle a déjà ses dépôts, ses consignes, ses tests et ses outils internes. La question de cette formation est simple : qu’est-ce qu’elle pourra réellement garder, et quelle partie devra être adaptée ? Nous allons suivre une demande de maintenance de bout en bout.

Une ingénieure ouvre son espace de travail dans Kiro Crew. Elle demande de corriger un calcul puis de produire un compte rendu. L’agent lit le dépôt, appelle un outil de tests et utilise un service de modèles. Un deuxième agent peut ensuite relire le résultat. Ce trajet contient plusieurs frontières, et changer une frontière n’oblige pas toujours à changer toutes les autres.

Les protocoles interviennent à ces frontières. Nous avons déjà étudié leurs échanges techniques. Ici, nous examinons leur effet sur le marché : ils permettent à un éditeur de garder sa surface, à un agent de rejoindre plusieurs surfaces et à une entreprise de réutiliser ses intégrations. Ils réduisent une partie du coût de changement. Ils ne promettent pas une migration sans aucun travail.

Le fil conducteur sera un remplacement limité. Notre équipe conserve la surface et ses fichiers, remplace l’agent pour une tâche, puis essaie un autre service de modèles. À chaque étape, elle note ce qui reste utilisable, ce qui doit être traduit et ce qui perd une fonction. Ce tableau est plus utile qu’un slogan affirmant que toute la chaîne est ouverte.

Nous commencerons par séparer les couches. Puis nous regarderons ACP, MCP et AdeuxA du point de vue du choix de fournisseur. Nous terminerons par les actifs à conserver et par un exercice de remplacement. L’objectif n’est pas de collectionner les standards : il est de savoir où notre investissement peut survivre à la prochaine évolution du marché.

### Sources

- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.
- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.
- [Agent2Agent : documentation officielle](https://a2a-protocol.org/latest/) — Source consultée le 2026-12-04. Échange entre applications agentiques ; ne garantit pas la qualité du travail délégué.

## 02 — Le contrat change à chaque couche

Séparer **surface, agent, outils, service de modèles, hébergement**, puis placer données et permissions.

### Narration

Dessinons cinq cases : surface, agent, outils, service de modèles et hébergement. La surface présente les conversations et les résultats. L’agent organise le travail. Les outils accèdent au dépôt, aux tests ou aux documents. Le service fournit les réponses du modèle. L’hébergement fournit les machines et leur exploitation. Une même entreprise peut vendre plusieurs cases dans un seul produit.

Notre ingénieure ne demande pas à tout remplacer. Elle veut d’abord continuer à voir ses fichiers et ses artefacts dans la même surface. Cela laisse plusieurs choix d’agent derrière cette surface, à condition que l’intégration le permette. Le moteur d’inférence peut rester le même pendant ce premier changement. On évite ainsi de confondre un changement d’interface avec un changement complet de modèle.

La dépendance peut pourtant revenir par une fonction particulière. Une mémoire stockée uniquement dans un service, un outil disponible dans un seul produit ou un format de tâche non exportable peuvent devenir plus importants que le protocole de conversation. Le schéma doit donc montrer les données persistantes et les autorisations, pas seulement les flèches entre programmes.

Prenons un cas fictif : vingt outils internes sont déjà exposés à un agent. Si leur interface est portable, une autre intégration peut en reprendre une partie. Mais les règles d’accès et les résultats doivent encore être vérifiés. Un nouvel agent peut appeler les mêmes outils dans un autre ordre ou demander des arguments différents. L’interface commune économise une intégration ; elle ne dispense pas de tester le comportement.

Pour comparer deux offres, notre équipe demande donc une carte par couche. Quels composants sont ouverts ? Lesquels sont hébergés ? Qui conserve les traces ? Quels comptes sont nécessaires ? Le terme multimodèle répond seulement à une partie de ces questions. Une surface peut proposer dix modèles tout en gardant un contrôle exclusif sur les historiques, les quotas et le travail cloud.

### Sources

- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.
- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.

## 03 — ACP ouvre le choix de l’agent derrière la surface

ACP réduit le couplage surface–agent. JetBrains fournit un exemple actuel. Les fonctionnalités et versions doivent être qualifiées.

### Narration

ACP signifie Agent Client Protocol. Le protocole organise la communication entre une surface, par exemple un éditeur de code, et un agent de développement. Il vise à éviter que chaque éditeur écrive une intégration entièrement différente pour chaque agent. Ce découplage permet aux deux côtés d’évoluer séparément.

JetBrains en donne un exemple commercial concret. AI Assistant documente l’installation d’agents compatibles depuis un registre et l’ajout d’agents personnalisés. Sa documentation indique qu’une souscription au service JetBrains AI n’est pas nécessaire pour connecter ces agents ; les droits et comptes du fournisseur choisi restent une autre question. Les administrateurs peuvent restreindre ce qui est autorisé dans l’organisation.

Pour notre entreprise, l’intérêt est de garder l’environnement de développement que les ingénieurs connaissent. Un éditeur peut rester utile sans produire lui-même tous les modèles ou tous les agents. De son côté, un agent peut toucher les utilisateurs de plusieurs éditeurs. Le marché se déplace d’un choix tout ou rien vers des combinaisons plus nombreuses.

Il faut conserver le statut des fonctions. Au début de décembre deux mille vingt-six, la documentation ACP présente une version un et une version deux en preview. Elle indique aussi que le support complet des agents distants reste en développement. Une démonstration locale ne suffit donc pas à promettre la même expérience pour un agent cloud partagé, une reprise de session ou chaque outil du terminal.

Notre essai de remplacement reste borné. Nous ouvrons le même dépôt avec le même agent de référence, puis avec un deuxième agent compatible. Nous comparons la lecture des fichiers, le diff, les demandes de permission et les tests. Les fonctionnalités non disponibles sont notées. Le résultat attendu est une solution de repli utilisable sur cette tâche, pas une égalité parfaite de tous les produits.

### Sources

- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.
- [JetBrains AI Assistant : ACP](https://www.jetbrains.com/help/ai-assistant/acp.html) — Source consultée le 2026-12-04. IDE 2026.3, registre et agents personnalisés ; choix soumis aux règles de l’organisation.

## 04 — MCP rend les outils réutilisables

MCP permet de réutiliser des outils et des données ; les droits et le comportement restent à tester. **18/20 outils** est un exemple technique, pas un taux de migration complet.

### Narration

La surface sait maintenant dialoguer avec deux agents. Notre équipe veut garder son outil qui retrouve la règle de calcul dans les documents. MCP, pour Model Context Protocol, fournit une interface commune entre une application IA et des outils ou des données externes. La valeur de marché est de pouvoir exposer une capacité sans reconstruire une intégration propre à chaque application.

L’équipe garde donc la même recherche documentaire et change l’agent qui la demande. Les permissions ne doivent pas changer par accident. Le serveur vérifie toujours qui peut lire les documents. Les résultats restent associés à leur source et à leur date. Le nouveau client peut avoir besoin d’une configuration différente, mais l’outil métier ne doit pas être réécrit simplement parce que la surface a changé.

Cette séparation protège un investissement important. La connaissance de l’entreprise réside souvent dans les connecteurs, les règles de sélection et les données, pas dans la fenêtre de chat. Les rendre réutilisables ouvre plusieurs produits et plusieurs agents. Un intégrateur peut aussi vendre un connecteur ou une exploitation spécialisée sans devenir fournisseur de modèles.

Prenons nos vingt outils fictifs. Dix-huit sont utilisables dans la seconde intégration. Deux ont besoin d’une adaptation de leurs résultats. Le taux de reprise technique est alors de quatre-vingt-dix pour cent sur cet inventaire. Cela ne mesure pas quatre-vingt-dix pour cent du travail total de migration : un seul outil manquant peut être indispensable au processus. L’équipe garde donc aussi l’importance métier de chaque outil.

Le protocole ne constitue pas un label de confiance. Un outil mal configuré peut exposer trop de données et un client peut mal interpréter son résultat. La réponse consiste à appliquer les mêmes contrôles à chaque intégration, puis à vérifier les conséquences sur une tâche réelle. Nous réutilisons le connecteur, les tests et les droits ; nous ne supposons pas que toute nouvelle combinaison est automatiquement sûre.

### Sources

- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.

## 05 — A2A ouvre le choix d’un service agentique

A2A concerne une capacité agentique déléguée, ses états et ses résultats. Contrat, coût et acceptation restent séparés.

### Narration

L’agent de maintenance a terminé son travail. Notre équipe veut déléguer une analyse spécialisée à un autre service, sans connaître son organisation interne. AdeuxA signifie Agent to Agent. Le projet fournit un cadre d’échange entre applications agentiques : annoncer une capacité, confier une tâche, suivre son état et récupérer un résultat.

La valeur recherchée diffère de celle d’un outil simple. Un service agentique peut gérer plusieurs étapes, demander une précision ou produire des artefacts au fil du travail. Le client voit une capacité et un contrat d’échange. Il n’obtient pas nécessairement les prompts, la mémoire, les outils ni les poids qui ont produit le résultat.

Pour le marché, cela peut permettre à plusieurs spécialistes de rejoindre une même chaîne de travail. L’entreprise pourrait choisir un service de revue documentaire et un autre de préparation de tests. Mais une interface commune ne fixe pas le prix, les délais ou les droits sur les données. Ces conditions restent à négocier et à contrôler pour chaque service.

Notre exemple utilise une analyse fictive qui doit se terminer en trente minutes. Le service renvoie un identifiant de tâche et des états intermédiaires. Le client doit distinguer une demande reçue, une analyse en cours et un résultat accepté. Si la connexion se coupe, il évite de payer deux fois le même travail simplement parce qu’il l’a redemandé sans vérifier son état.

L’entreprise teste aussi ce qu’elle récupère. Un simple lien vers un résultat dans un compte tiers peut ne pas suffire pour ses archives. Elle veut le document, les références utiles et l’état final de la tâche dans un format conservable. AdeuxA aide à organiser l’échange ; la continuité dépend encore des garanties du service et des actifs réellement exportables.

### Sources

- [Agent2Agent : documentation officielle](https://a2a-protocol.org/latest/) — Source consultée le 2026-12-04. Échange entre applications agentiques ; ne garantit pas la qualité du travail délégué.

## 06 — Kiro Crew : conserver une surface de travail

Kiro Crew sert de surface de référence. Distinguer l’ouverture du projet, l’agent réellement intégré et le service d’inférence choisi.

### Narration

Nous revenons à notre point de départ. Kiro Crew peut jouer le rôle de surface de travail commune : conversations, fichiers, artefacts et accès aux agents. Le choix utile est de garder ces actifs au même endroit lorsque l’équipe essaie un autre agent. Nous parlons ici du projet ouvert utilisé dans ce parcours, pas d’une équivalence automatique avec toutes les offres commerciales portant le nom Kiro.

Notre architecture de choix distingue Kiro Crew, l’agent connecté et le service qui fournit le modèle. Un agent ouvert tel que Goose, OpenCode, Pi ou un client Codex adaptable peut occuper une partie de ce trajet selon les intégrations réellement disponibles. Le fait qu’un projet soit ouvert facilite son inspection et son adaptation. Il ne garantit pas que toutes les combinaisons aient déjà été intégrées et testées.

Goose s’inscrit dans l’écosystème de l’Agentic AI Foundation, dont on épelle l’abréviation a, a, i, èfe. Cette fondation soutient des projets et des standards ouverts. Pour notre équipe, l’occasion est de participer à des briques partagées plutôt que d’entretenir seule une intégration entièrement spécifique. La gouvernance ouverte n’est cependant pas un engagement de livraison pour une fonctionnalité précise de notre installation.

La surface doit rendre les responsabilités visibles. Quel agent traite la demande ? Quel modèle reçoit le contexte ? Où les outils s’exécutent-ils ? Qui peut autoriser une écriture ? Si un changement d’agent masque ces informations, il affaiblit le contrôle de l’équipe, même si les messages transitent bien par un protocole ouvert. Le parcours de validation fait donc partie de la valeur de la surface.

Notre résultat attendu reste modeste et utile : une ingénieure retrouve son dépôt, ses consignes et le résultat d’un test après un changement d’agent. Elle n’a pas à reconstruire tout son espace de travail. Les fonctions qui ne suivent pas sont identifiées. L’équipe sait alors où contribuer au projet ouvert et où garder une procédure de repli provisoire.

### Sources

- [Agentic AI Foundation](https://aaif.io/) — Source consultée le 2026-12-04. Écosystème et gouvernance ouverte, sans garantie de compatibilité de chaque produit.
- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.

## 07 — Le modèle et le service restent une autre frontière

Un client ouvert peut garder une dépendance au modèle et à ses fonctions. Exemple fictif : **8 tâches sur 10** qualifiées sans adaptation.

### Narration

Changer d’agent ne change pas nécessairement de laboratoire de modèles. Un agent peut être ouvert tout en utilisant par défaut un service propriétaire. À l’inverse, une surface commerciale peut offrir plusieurs laboratoires. Notre équipe doit donc écrire le nom du modèle effectivement utilisé et le chemin par lequel il est facturé, au lieu de déduire son indépendance du seul code du client.

Une API compatible facilite souvent le branchement, mais elle ne garantit pas les mêmes fonctions. Les appels d’outils, le format des réponses structurées, les images, le cache ou les mécanismes de raisonnement peuvent différer. Un agent qui repose sur une extension propre à un fournisseur demande une adaptation ou perd cette fonction sur un service plus simple.

Nous prenons un essai fictif de dix tâches. Huit passent sur le second service sans changement de code. Une nécessite une adaptation du format d’outil et une échoue encore. Dire que l’URL a été changée avec succès cacherait ces deux cas. L’équipe garde les dix résultats, les coûts et les reprises. Elle peut choisir le second chemin pour les huit tâches qualifiées sans prétendre avoir remplacé tout le service.

La continuité des données compte aussi. Un identifiant de fichier ou un historique stocké chez le premier fournisseur n’existe pas nécessairement chez le second. Le repli doit reconstruire le contexte autorisé à partir des actifs de l’entreprise. C’est pourquoi les documents, les consignes et les tests doivent rester récupérables indépendamment d’une conversation hébergée.

Le bénéfice est déjà concret lorsque cette séparation fonctionne pour une partie du travail. L’entreprise peut négocier un prix, contourner une indisponibilité ou choisir un modèle adapté à un usage. Elle garde les services plus intégrés là où ils apportent une valeur mesurée. La bonne politique combine des capacités utiles avec des sorties pratiquées, sans exiger une indépendance parfaite avant toute utilisation.

### Sources

- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.
- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.

## 08 — Mesurer le coût de changement

Un protocole peut réduire le coût de sortie sans l’annuler. Hypothèse : **12 jours contre 7**, qualification comprise.

**Cas complémentaire — Une migration sur le travail réellement conservé**

Pour rendre ce coût visible, suivons une petite migration fictive dans Kiro Crew. L’équipe conserve sa surface, son dépôt de démonstration et ses consignes. Elle remplace seulement l’agent qui prépare une modification. La première demande doit retrouver la fonction, créer un test et présenter un diff. La seconde doit reprendre le travail sans réinventer ce qui a déjà été accepté.

### Narration

Nous pouvons maintenant chiffrer le remplacement, sans le réduire au coût des tokens. Le budget comprend les intégrations à adapter, les évaluations à rejouer, les données à récupérer, les comptes à préparer et le temps de formation. Il comprend aussi une période où deux chemins doivent fonctionner en parallèle. Tous ces éléments peuvent dépasser le prix d’un mois de modèle.

Dans un exemple fictif, une intégration spécifique prend douze jours à remplacer. La voie fondée sur une interface commune demande trois jours d’adaptation et quatre jours de qualification. Le second chemin prend donc sept jours, pas zéro. Le gain de cinq jours est utile, mais il dépend de ce qui était réellement commun et de la qualité des tests déjà disponibles.

Cette économie peut se multiplier dans un portefeuille. Si trois surfaces et quatre agents devaient tous s’intégrer séparément, on pourrait avoir douze couples à entretenir. Une interface commune change la façon de répartir ce travail. Elle n’efface pas les tests de combinaison, les écarts de versions ni les options particulières ; elle réduit surtout la duplication des intégrations.

Les fournisseurs gardent des moyens de se différencier : expérience de travail, orchestration cloud, exploitation, qualité des modèles et support. Un standard ne rend pas les produits identiques. Il permet à l’entreprise de comparer ces apports sans perdre automatiquement ses propres actifs. La concurrence peut alors porter sur la valeur supplémentaire, plutôt que sur le coût de sortie accumulé.

Pour rendre ce coût visible, suivons une petite migration fictive dans Kiro Crew. L’équipe conserve sa surface, son dépôt de démonstration et ses consignes. Elle remplace seulement l’agent qui prépare une modification. La première demande doit retrouver la fonction, créer un test et présenter un diff. La seconde doit reprendre le travail sans réinventer ce qui a déjà été accepté.

Le dépôt et les consignes restent accessibles, mais l’état interne du premier agent n’est pas nécessairement transférable. Le second peut avoir besoin d’un résumé et des résultats de tests. Ce résumé est conservé comme un actif de travail. Il indique les décisions prises, les fichiers concernés et les points encore ouverts. Il évite de confondre l’export d’un historique avec la compréhension de ce qu’il reste à faire.

L’équipe rencontre ensuite un outil qui renvoie un format différent de celui attendu par le nouvel agent. Elle garde le connecteur métier et adapte la frontière, puis rejoue son test. Le temps d’adaptation entre dans le coût de changement. Si une fonction ne peut pas être reprise, elle ne la masque pas derrière une mention générale de compatibilité.

Une autre personne reprend enfin la tâche à partir des actifs conservés. Si elle doit demander à l’auteur ce que signifient les fichiers ou quel test lancer, le passage de relais est encore incomplet. Ce défaut peut être corrigé dans les instructions de travail ; il ne demande pas forcément de changer à nouveau de produit.

Cette expérience donne un résultat plus précis que le nombre d’agents proposés dans une liste. Elle montre quels usages survivent à un changement, quelle adaptation reste nécessaire et quels actifs l’entreprise doit mieux conserver. L’ouverture a alors une conséquence concrète sur le travail et le coût de sortie. Elle ne promet pas que tous les historiques, toutes les mémoires et tous les outils deviennent interchangeables.

Notre tableau de décision garde donc deux colonnes : ce que le produit apporte aujourd’hui et ce qu’il coûterait de le remplacer sur nos usages. Une offre très intégrée peut rester le meilleur choix pour un travail critique. L’équipe doit simplement connaître sa dépendance et préparer une réponse proportionnée. La portabilité devient un avantage observé, pas une promesse répétée dans un dossier.

### Sources

- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.
- [JetBrains AI Assistant : ACP](https://www.jetbrains.com/help/ai-assistant/acp.html) — Source consultée le 2026-12-04. IDE 2026.3, registre et agents personnalisés ; choix soumis aux règles de l’organisation.
- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.

## 09 — Versions, gouvernance et contributions

Conserver versions et tests. Distinguer noyau commun, extensions et preview. La contribution ouverte réduit certaines duplications mais conserve un travail de maintenance.

### Narration

Une entreprise peut investir dans un protocole ouvert sans se transformer en équipe de normalisation. Elle doit pourtant savoir qui décide des évolutions et comment les versions sont annoncées. Ce point devient concret lorsqu’une mise à jour de la surface arrive avant celle de l’agent. Les deux programmes restent fondés sur le même projet, mais ils ne parlent plus forcément les mêmes options.

Notre équipe tient donc un inventaire court. Pour chaque frontière, elle conserve la version, les fonctions utilisées et un test de référence. Elle distingue une fonction du noyau commun d’une extension particulière. Lorsque l’extension porte une activité indispensable, son absence sur le second chemin est un risque de migration à noter, même si les deux produits annoncent le même protocole.

Une preview reste une occasion d’apprentissage, avec une date de réexamen. Elle ne reçoit pas les mêmes engagements qu’une combinaison déjà exploitée et prise en charge. Notre ingénieure peut essayer une nouvelle reprise de session sur un dépôt de démonstration ; l’équipe attend des résultats et un support adaptés avant d’en faire une dépendance de production. Ce choix permet de suivre le marché sans confondre nouveauté et continuité acquise.

La contribution à un projet ouvert peut être très limitée : un cas de test, une correction de documentation ou une petite fonction d’export. L’IA peut aider à préparer ce travail. La revue, la maintenance et la responsabilité restent nécessaires. Ajouter rapidement une fonction ne prouve pas qu’elle sera facile à maintenir pendant plusieurs années, ni que le projet acceptera toutes les modifications proposées.

Prenons un dernier cas fictif. L’équipe a créé trois extensions dont une seule est reprise par le projet commun. Les deux autres restent à maintenir localement. Le bénéfice de l’ouverture demeure réel, mais le budget doit conserver cette charge. Chercher à réduire les extensions spécifiques sur les fonctions courantes est souvent plus durable que compter sur la facilité d’ajouter toujours une nouvelle adaptation.

L’entreprise peut ainsi participer tout en gardant un objectif métier clair. Elle contribue là où plusieurs équipes rencontrent le même besoin et conserve un responsable pour ses adaptations. Un standard ouvert devient une base de coopération. Il ne devient ni une garantie commerciale ni un substitut à la connaissance de sa propre chaîne.

### Sources

- [Agentic AI Foundation](https://aaif.io/) — Source consultée le 2026-12-04. Écosystème et gouvernance ouverte, sans garantie de compatibilité de chaque produit.
- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.
- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.

## 10 — Un exercice de remplacement utile

Exercice : changer un seul maillon, puis classer ce qui est réutilisé, adapté et absent. La 601 examine les changements commerciaux qui rendent cette capacité utile.

### Narration

Pour terminer, notre équipe organise un exercice limité sur un dépôt de démonstration. Elle conserve la surface, les fichiers et les tests. Elle utilise d’abord l’agent habituel, puis un deuxième agent compatible. Elle compare la tâche achevée, les permissions et les actifs conservés. Aucun accès de production n’est nécessaire pour ce premier essai.

Elle change ensuite le service de modèles sur les tâches compatibles. Le contexte est reconstruit depuis les fichiers autorisés. Les fonctions absentes sont notées avant de lancer les mesures. L’équipe évite de compenser discrètement une perte de capacité par un travail humain non compté. Si le repli demande une consigne ou un outil nouveau, cet effort reste dans le résultat.

Le compte rendu contient trois états : réutilisé sans changement, adapté, non disponible. Il associe chaque état à une conséquence de travail. Une fonction absente mais facultative ne bloque pas forcément le repli. Une seule permission indispensable manquante peut au contraire empêcher toute la tâche. Le résultat est lu avec les responsables du processus, pas seulement avec les développeurs de l’intégration.

Nous avons ainsi une réponse à la question initiale. ACP aide à changer l’agent derrière une surface. MCP aide à réutiliser des outils et des données. AdeuxA aide à joindre d’autres services agentiques. Ces protocoles ouvrent des choix à des endroits différents. Ils ne remplacent ni les contrats ni les évaluations du résultat.

Le prochain niveau utilisera cette carte pour examiner les risques de marché et de continuité. Notre équipe sait désormais où son investissement peut survivre à un changement de fournisseur et où elle reste engagée. C’est cette connaissance, entretenue par des essais courts, qui transforme l’ouverture technique en capacité de décision.

### Sources

- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.
- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.
- [Agent2Agent : documentation officielle](https://a2a-protocol.org/latest/) — Source consultée le 2026-12-04. Échange entre applications agentiques ; ne garantit pas la qualité du travail délégué.

## Exercices facultatifs

### L’entreprise conserve son IDE et change d’agent. Quelle frontière est principalement concernée ?

ACP.

ACP vise la communication entre surface et agent.

### Le second agent utilise le même outil MCP. Que faut-il encore vérifier ?

Droits, arguments et résultat sur la tâche.

Le nouvel assemblage peut se comporter autrement.

### Une migration demande 2 jours d’adaptation et 5 jours de qualification. Quel budget de temps retenir ?

7 jours.

Les deux postes s’additionnent dans cet exemple.

### Un service expose A2A. Quelle propriété n’est pas garantie par ce seul fait ?

La qualité métier et le prix de chaque travail.

Ces garanties dépendent de l’offre et de son évaluation.

## Glossaire

- **ACP** : Agent Client Protocol : communication entre une surface de travail et un agent.
- **MCP** : Model Context Protocol : connexion d’applications IA à des outils et des données.
- **A2A** : Agent2Agent : échange entre applications agentiques.
- **Portabilité** : Possibilité testée de reprendre un composant ou un travail dans un autre environnement.

## Registre des sources

- [Agent Client Protocol : introduction](https://agentclientprotocol.com/get-started/introduction) — Source consultée le 2026-12-04. v1 documentée ; v2 en preview. L’interopérabilité distante complète reste en développement.
- [JetBrains AI Assistant : ACP](https://www.jetbrains.com/help/ai-assistant/acp.html) — Source consultée le 2026-12-04. IDE 2026.3, registre et agents personnalisés ; choix soumis aux règles de l’organisation.
- [Model Context Protocol : introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) — Source consultée le 2026-12-04. Connexion aux outils et données, distincte d’une licence et d’une autorisation métier.
- [Agent2Agent : documentation officielle](https://a2a-protocol.org/latest/) — Source consultée le 2026-12-04. Échange entre applications agentiques ; ne garantit pas la qualité du travail délégué.
- [Agentic AI Foundation](https://aaif.io/) — Source consultée le 2026-12-04. Écosystème et gouvernance ouverte, sans garantie de compatibilité de chaque produit.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
