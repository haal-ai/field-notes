# 306 — Piloter un service interne d’inférence

Passer d’un modèle lancé à un service dont on connaît les usages, les accès, la qualité, les dépenses et la reprise.

## Objectif

Préparer un pilote exploitable sur GPU internes ou loués, sans confondre démonstration technique et service qualifié.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Définir le service avant de choisir la machine

Le pilote vise un usage nommé, des utilisateurs identifiés et des critères de qualité. Trois prérequis organisent la décision : un responsable et un budget ; des données et licences utilisables ; une responsabilité d’exploitation avec arrêt et repli.

### Narration

Nous voulons tester un service interne d’inférence, mais nous n’avons pas encore de serveur GPU. Plutôt que d’acheter avant de savoir, préparons un pilote : les tâches, les données permises, la capacité louée et les mesures qui permettront de décider de la suite.

Nous savons relier une application à un backend. Il reste à donner à ce backend un service d’inférence que plusieurs usages pourront appeler. La question de cette formation est concrète : comment tester cette possibilité sans acheter d’abord une plateforme complète, et sans présenter une réponse obtenue une fois comme une capacité déjà exploitable pour toute l’entreprise ?

Choisissons un premier usage : préparer une synthèse interne à partir d’un corpus de démonstration autorisé. Nous nommons les personnes qui la liront et les erreurs qu’elles ne peuvent accepter. Le pilote ne cherche pas encore à remplacer tous les assistants de développement ni tous les modèles disponibles. Un périmètre limité permet de comprendre les résultats et de décider du prochain investissement.

Trois prérequis doivent exister avant la location ou l’installation. Le premier est un mandat : un responsable de l’usage, un responsable de décision et une borne de budget. Il faut savoir qui peut prolonger l’essai, changer sa portée ou l’arrêter. Une machine disponible sans destinataire ni décision attendue produit facilement une démonstration intéressante qui ne débouche sur aucun service.

Le deuxième concerne les données et les droits. Nous devons pouvoir utiliser le corpus dans l’environnement choisi et exploiter le modèle selon sa licence. Open weights signifie que les poids sont accessibles sous certaines conditions ; cela ne supprime pas l’examen de ces conditions. Le pilote commence avec des données choisies pour lesquelles les autorisations sont claires, puis élargit son périmètre si cela est justifié.

Le troisième prérequis est une responsabilité d’exploitation. Quelqu’un doit savoir démarrer, surveiller et arrêter les ressources, traiter un échec et répondre aux utilisateurs. Cette responsabilité peut être légère pendant un essai limité, mais elle doit être explicite. Le service interne devient lui aussi une dépendance ; sa maîtrise ne vient pas uniquement de l’endroit où se trouvent les machines.

Le protocole repose sur ces trois conditions et prévoit une piste de ressources louées chez Google. L’équipe doit encore qualifier cette piste sur son usage réel. Aucune capacité GPU n’a été commandée pour créer le cours. Le laboratoire prépare les contrats et les décisions avec des réponses fictives, puis le guide indique quelles observations ajouter sur un vrai moteur. Le choix reste ouvert tant que ces observations manquent.

La première sortie du pilote est donc une fiche d’usage, des critères et des responsables. Ce travail n’est pas une formalité séparée de la technique : il donne un sens aux mesures qui vont suivre. Un délai de dix secondes peut être acceptable pour un rapport et inutilisable pour une interaction courte. Il faut connaître le travail avant de qualifier son service.

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 02 — Savoir quel composant porte chaque responsabilité

La chaîne proposée relie client, gateway, moteur d’inférence, révision du modèle et matériel. LiteLLM peut servir de gateway ; vLLM ou SGLang exécute le modèle. La compatibilité d’API doit être testée sur les fonctions utilisées.

### Narration

Suivons maintenant une demande de synthèse. Le client peut être notre application, un agent ou un script de test. Il contacte une gateway, c’est-à-dire une passerelle de service. Celle-ci identifie l’usage, applique ses règles et choisit une destination autorisée. Le moteur d’inférence reçoit ensuite une requête qu’il transforme en calcul sur le modèle et le matériel disponibles.

LiteLLM est un exemple de passerelle que nous pouvons placer dans cette chaîne. Il propose des interfaces vers différents services, dont un moteur vLLM auto-hébergé. Il ne remplace pas le moteur qui charge les poids et exécute le modèle sur les accélérateurs. Si nous cherchons pourquoi la génération attend son GPU, changer seulement la page de la gateway ne fournit pas davantage de mémoire au moteur.

Nous séparons donc les versions à conserver. Il y a celle du client et de son contrat, celle de la gateway et de sa configuration, celle du moteur, puis la révision exacte des poids et du tokenizer. Les réglages de génération et le chat template participent aussi au comportement. Écrire simplement modèle ouvert dans le compte rendu ne permettrait pas de reproduire un résultat ni de comprendre un changement.

Une interface compatible avec une API courante peut réduire le travail de raccordement. Elle ne garantit pas que toutes les fonctions du client se comportent de la même façon. Nous devons tester celles dont notre usage dépend : format des messages, sortie structurée, éventuels appels d’outils, streaming et erreurs. Un client qui ne fait que générer du texte n’exige pas le même contrat qu’un agent qui attend des appels d’outils précis.

Pour le premier pilote, nous pouvons choisir un seul chemin explicite : une application, une passerelle et un moteur. Les variantes sont ajoutées quand elles répondent à une question utile. Cette simplicité aide à attribuer un problème. Un refus de clé, une file d’attente du moteur et une réponse de mauvaise qualité sont trois observations différentes, même si l’utilisateur dit dans les trois cas que le service ne marche pas.

Le laboratoire remplace la génération par deux petits adaptateurs déterministes. Ils renvoient des résultats connus et des erreurs contrôlées. Nous vérifions les autorisations de projet, les limites d’usage et une route de repli. Aucun de ces résultats ne mesure la qualité ou la vitesse d’un vrai modèle. Il prépare le contrat et le registre que nous réutiliserons lors du test réel.

Nous gardons ainsi une frontière lisible entre accès au service et exécution du modèle. Cette carte permettra aussi de louer une partie de la chaîne sans tout abandonner au fournisseur. Pour savoir ce que nous gardons et ce que nous louons, il faut maintenant examiner les options d’hébergement avec assez de précision.

### Sources

- [LiteLLM — vLLM provider](https://docs.litellm.ai/docs/providers/vllm) — Documentation consultée le 3 décembre 2026. Passerelle vers un moteur auto-hébergé ; distincte du calcul du modèle.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.

## 03 — Sans GPU interne, qualifier une capacité louée

Deux voies sont à examiner avec Google : une offre de modèle déjà servie et le déploiement d’un moteur dans un conteneur sur ressources louées. Un contrat de conteneur disponible ne vaut pas validation d’un modèle particulier ni garantie de quota GPU.

### Narration

L’absence de GPU interne ne bloque pas la préparation du pilote. Elle oblige à choisir où s’exécutera le moteur. Nous pouvons examiner une capacité louée, chez Google ou un autre fournisseur adapté. Le but du pilote reste le même : savoir si notre chaîne réalise les tâches retenues avec les qualités attendues, dans un environnement dont les conditions sont connues.

Il faut distinguer deux offres. La première fournit un modèle déjà servi par le fournisseur. Nous consommons alors une interface et ses conditions. La seconde permet de déployer notre moteur et les poids retenus sur des ressources louées, par exemple dans un conteneur. Ces deux chemins ne donnent pas les mêmes réglages, les mêmes responsabilités ni les mêmes possibilités de déplacement ultérieur.

La documentation Google consultée décrit l’utilisation d’un conteneur personnalisé pour l’inférence, avec notamment son image et ses routes de prédiction et de santé. Cette capacité donne une piste concrète pour un essai. Elle ne signifie pas que n’importe quel modèle, n’importe quelle image et n’importe quelle région sont automatiquement acceptés et disponibles avec notre compte.

Notre réunion avec le fournisseur doit donc suivre une fiche précise. Quel produit héberge ce conteneur aujourd’hui ? Quels GPU et quelle capacité mémoire pouvons-nous réellement obtenir, dans quelle région et avec quel quota ? Qui fournit et maintient l’image du moteur ? Comment sont stockés les poids et comment vérifions-nous qu’ils sont chargés avant d’ouvrir l’usage ?

Nous demandons aussi si le modèle choisi peut être hébergé dans ces conditions. Un nom comme GLM ne suffit pas : il faut une révision, un format de poids, une licence et un support par le moteur. La mémoire nécessaire comprend plus que les poids. Le contexte, les requêtes simultanées et les buffers doivent entrer dans le dimensionnement étudié au niveau deux cents.

Le contrat d’exploitation précise ensuite l’identité de service, les accès réseau, les journaux, les volumes persistants et le traitement des données. Nous vérifions comment arrêter ou supprimer les ressources et quels postes peuvent continuer à être facturés. Louer un GPU pour quelques heures ne garantit pas que tous les autres composants disparaissent avec le processus du modèle.

La sortie attendue de cette étape est une configuration réalisable et un devis ou une estimation rattachée à cette configuration. Tant que les accès, le quota et l’image ne sont pas confirmés, nous conservons la piste comme option à qualifier. Cela n’empêche pas d’avancer sur les tests, les critères et les clients ; cela évite simplement de dater un déploiement à partir d’une disponibilité supposée.

### Sources

- [Google Cloud — custom container for inference](https://cloud.google.com/vertex-ai/docs/predictions/use-custom-container) — Documentation consultée le 3 décembre 2026. Contrat du conteneur et endpoint ; vérifier région, quotas, image et support du modèle choisi avec Google. Aucun GPU loué dans ce cours.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.

## 04 — Associer chaque demande à un usage autorisé

La gateway doit relier identité, projet, destinations permises et limite d’usage. Dans le laboratoire, les clés sont fictives. Une destination de repli doit être autorisée pour les données concernées avant la première tentative.

### Narration

Une fois le chemin choisi, nous devons savoir qui l’appelle et pour quel usage. Une clé copiée entre toutes les applications rend difficile l’attribution des erreurs et des consommations. Le pilote donne donc une identité de service à chaque application ou groupe d’usage pertinent. Les personnes et les outils qui administrent ces accès ont également des responsabilités définies.

LiteLLM propose des virtual keys et des mécanismes de suivi et de budget selon l’édition et la configuration. Notre cours n’affirme pas que tous les contrôles possibles sont actifs par défaut. Le guide demande de choisir ceux que le pilote utilisera, puis de vérifier leur comportement : clé inconnue, projet non autorisé, limite atteinte et destination indisponible.

Dans le laboratoire, deux clés de démonstration portent deux politiques. La première peut traiter les cas alpha avec les adaptateurs A ou B. La seconde représente un projet privé qui ne peut aller que vers A. Demander un repli vers B pour ce projet est refusé avant l’exécution. Ces valeurs ne sont pas des secrets ; elles rendent les décisions de routage inspectables dans un petit programme.

Cette règle protège une intention importante : une panne ne doit pas élargir discrètement le périmètre des données. Si une destination externe n’est pas autorisée, la gateway doit refuser ou proposer une autre action prévue. Réussir à obtenir une réponse ne justifie pas de traverser une frontière que le propriétaire de l’usage n’a pas acceptée.

Nous définissons aussi ce que compte une limite. Dans notre simulation, elle porte sur un nombre d’opérations admises, pas sur des euros ni sur des tokens réels. Sur un service réel, il faut vérifier l’unité, le moment du contrôle, les requêtes concurrentes et le délai des compteurs. Un tableau de suivi a posteriori n’est pas nécessairement un plafond bloquant à l’instant exact où une dépense apparaît.

Le journal du pilote conserve les informations nécessaires au diagnostic et à l’attribution : identifiant de demande, usage, destination, état, délai et volumes pertinents. Il n’a pas besoin de recopier par défaut tous les prompts et toutes les réponses contenant des documents internes. Si ces contenus sont nécessaires à une évaluation, leur sélection, leur accès et leur durée de conservation doivent être décidés.

Nous testons enfin la révocation ou la désactivation de l’accès de démonstration. La personne responsable doit pouvoir arrêter un usage sans casser les autres. Cette capacité est utile autant pour un incident que pour une fin d’essai. Elle rend la ressource partagée plus maîtrisable avant que plusieurs équipes commencent à en dépendre au quotidien.

### Sources

- [LiteLLM — Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — Documentation consultée le 3 décembre 2026. Accès, quotas et budgets selon édition et configuration ; les clés du laboratoire sont des valeurs factices.
- [LiteLLM — vLLM provider](https://docs.litellm.ai/docs/providers/vllm) — Documentation consultée le 3 décembre 2026. Passerelle vers un moteur auto-hébergé ; distincte du calcul du modèle.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 05 — Admettre un service sur des tâches, pas sur une réponse réussie

Le contrat doit réussir et le résultat doit satisfaire les critères. Dans les dix cas fictifs, A donne dix résultats acceptés ; B en donne huit, bien que ses dix opérations se terminent. Le seuil proposé pour l’exercice est neuf sur dix.

### Narration

Le chemin répond, mais sert-il réellement le travail prévu ? Nous reprenons ici les méthodes d’évaluation du niveau deux cents pour les appliquer à une décision de service. Le pilote conserve des tâches représentatives, des critères et les résultats détaillés. Il doit permettre de voir pourquoi une réponse est acceptée ou refusée, et pas seulement d’afficher un score global.

Le laboratoire contient dix cas inventés avec un résultat attendu exact. L’adaptateur A restitue les dix résultats attendus. L’adaptateur B renvoie une réponse complète au sens du protocole pour chaque cas, mais deux contenus sont volontairement incomplets. Il obtient donc dix opérations terminées et huit résultats acceptés. Aucun modèle réel n’a produit ces écarts ; nous les avons préparés pour séparer disponibilité et qualité utile.

Fixons pour l’exercice un seuil de neuf résultats acceptés sur dix. A le franchit dans ce jeu fictif ; B ne le franchit pas sur le périmètre complet. Nous n’abaissons pas le seuil après avoir vu les sorties uniquement pour déclarer le remplacement réussi. Nous examinons les deux échecs et décidons si le moteur peut être corrigé, si l’usage doit être réduit ou si une autre destination est nécessaire.

Un vrai pilote demandera des tâches moins artificielles et plusieurs essais lorsque les sorties varient. Il faudra garder la révision du modèle, le prompt, les réglages et la configuration du service. Les critères peuvent inclure des vérifications automatiques et une revue métier. Leur coût fait partie de l’essai : une réponse bon marché qui demande une longue correction humaine n’a pas forcément le meilleur coût par résultat utile.

Nous vérifions également les cas qui doivent être refusés ou signalés comme incomplets. Si les documents ne permettent pas de répondre, inventer une conclusion fluide n’est pas un succès. Si l’usage comporte des outils, leurs cibles et leurs effets demandent des contrôles propres. Le service ne doit pas être qualifié sur une génération de texte simple puis utilisé sans nouvel examen pour des actions plus larges.

Le compte rendu garde la distribution des erreurs, pas seulement la moyenne. Huit réussites sur dix peuvent cacher les deux seules tâches critiques du périmètre. À l’inverse, un petit défaut de présentation peut être facile à traiter. Les critères doivent refléter les conséquences de l’erreur et les conditions du travail réel, avec des exemples que les utilisateurs reconnaissent.

Cette étape donne une première décision de portée. Nous pouvons admettre un service pour une synthèse relue et le laisser non admis pour une modification automatique. La qualification suit un usage, une configuration et un niveau de responsabilité. Elle ne transforme pas un nom de modèle en garantie générale valable pour toutes les équipes et toutes les tâches.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 06 — Mesurer le chemin complet et le coût de son résultat utile

Le pilote mesure attente, début de réponse, durée complète et qualité sous un trafic défini. L’estimation de coût inclut les ressources louées ou amorties, l’exploitation, les reprises et la vérification des résultats.

### Narration

La qualité obtenue à une seule demande ne suffit pas quand plusieurs personnes partagent le service. Nous devons soumettre un trafic qui ressemble au besoin attendu et observer le chemin complet. Les mesures étudiées dans le cours deux cent sept nous aident à séparer attente, début de réponse, génération et durée jusqu’au résultat exploitable.

Nous écrivons d’abord le scénario de charge. Combien d’utilisateurs, combien de demandes, quelles longueurs d’entrée et de sortie, quelle simultanéité et quelle fenêtre horaire ? Un client qui attend chaque fin avant d’envoyer la suite ne reproduit pas dix personnes qui démarrent ensemble. Le protocole de pilote doit conserver ces différences, sinon deux configurations peuvent sembler comparables alors qu’elles ne reçoivent pas le même travail.

Le premier test réel reste petit, pour vérifier les compteurs et les erreurs. Nous augmentons ensuite progressivement jusqu’au périmètre retenu, en conservant la qualité. Une configuration peut accepter plus de requêtes tout en dépassant le délai utile. Elle peut aussi répondre vite mais tronquer davantage les sorties. Le nombre de requêtes terminées ne doit donc pas être séparé du contenu et des limites atteintes.

Les tableaux du laboratoire ne donnent pas de débit GPU. Pour préparer la décision de coût, nous pouvons utiliser un exemple arithmétique explicitement inventé : cent vingt unités de coût sur une période, pour quatre-vingts résultats acceptés, donnent une unité et demie par résultat accepté. Si nous comptons cent réponses reçues à la place, le ratio devient plus flatteur et ne décrit plus le même service.

Sur le pilote réel, le numérateur doit préciser ses postes. Une ressource louée peut être payée même lorsqu’elle attend. Les volumes, les transferts, l’observation, l’exploitation et les reprises peuvent ajouter un coût. Les licences ou abonnements éventuels sont encore des postes distincts. Il faut éviter de comparer une facture complète à un seul prix de token pris dans une grille publique.

La disponibilité et le coût doivent aussi être regardés dans le temps. Un service bon marché quand il est rempli peut être coûteux pendant les périodes creuses. Une interruption programmée peut convenir à une expérimentation de journée, mais pas à des utilisateurs répartis sur plusieurs fuseaux. Nous choisissons un engagement adapté au besoin au lieu de promettre d’emblée une disponibilité permanente.

La sortie est une fiche de mesure avec le trafic, les délais, les erreurs, les résultats acceptés et les postes de coût. Elle conserve les conditions de l’essai pour qu’une autre personne puisse le reprendre. Cette fiche permet de dimensionner l’étape suivante ; elle ne prétend pas prédire tout le coût d’une généralisation à partir d’un seul après-midi de test.

### Sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 07 — Préparer la panne et la fin de l’essai

La santé du processus ne démontre pas à elle seule que le modèle est prêt à servir. Le pilote décrit démarrage, readiness, arrêt, accès aux preuves et conduite à tenir en cas d’indisponibilité.

### Narration

Un service est une capacité que quelqu’un peut retrouver demain. Nous devons donc examiner son démarrage et sa panne, pas seulement sa réponse pendant une démonstration. Le guide conserve les étapes pour charger la configuration, les poids et le moteur, vérifier leur état puis ouvrir l’accès aux clients autorisés.

Le processus peut être vivant avant que le modèle soit chargé et prêt. Le contrôle de santé et le contrôle de disponibilité pour l’usage doivent donc être compris dans la configuration retenue. La documentation du conteneur Google prévoit notamment une route de santé ; le pilote doit vérifier ce qu’elle teste réellement dans notre image et à quel moment le trafic est accepté.

Dans la simulation, un service marqué non prêt refuse la demande avant de produire un résultat. Ce test contrôle un état du contrat, pas le chargement d’un vrai modèle. Sur le moteur réel, nous observerons le premier démarrage, le délai de chargement, une petite requête de vérification et les erreurs visibles dans les journaux. Ces observations complètent le résultat déterministe au lieu de le remplacer par une promesse.

La personne de relais doit savoir quoi faire lorsqu’une destination tombe. Si le repli est autorisé et qualifié pour cet usage, elle peut le sélectionner selon la procédure retenue. Sinon, le service doit annoncer l’indisponibilité ou proposer un mode dégradé explicite. Une route de secours non testée peut déplacer l’erreur vers un résultat incorrect ou vers un environnement non autorisé pour les données.

Nous gardons aussi ce qui permet de reconstruire le service : versions, configuration sans secrets, scripts de lancement, références de poids et critères d’acceptation. Les secrets suivent leur propre gestion et leur propre procédure de rétablissement. Une sauvegarde qui ne peut être relue ou un fichier de configuration dépendant d’un chemin personnel ne suffisent pas à transmettre l’exploitation.

La fin du pilote est une opération prévue. Nous désactivons les accès, arrêtons les ressources et vérifions celles qui continuent à exister, notamment le stockage. Nous conservons les preuves utiles dans le lieu décidé, puis traitons les données temporaires selon la règle retenue. Le budget et le propriétaire ne doivent pas disparaître de la discussion dès que la démonstration est terminée.

Cette préparation ne demande pas de construire une organisation de production complète pour dix cas. Elle demande de rendre les actions essentielles réalisables par une autre personne. Nous pouvons alors prolonger l’essai sereinement, avec une liste claire de ce qui a été testé, de ce qui reste manuel et de ce qu’il faudrait renforcer avant de servir davantage d’utilisateurs.

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Google Cloud — custom container for inference](https://cloud.google.com/vertex-ai/docs/predictions/use-custom-container) — Documentation consultée le 3 décembre 2026. Contrat du conteneur et endpoint ; vérifier région, quotas, image et support du modèle choisi avec Google. Aucun GPU loué dans ce cours.
- [LiteLLM — Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — Documentation consultée le 3 décembre 2026. Accès, quotas et budgets selon édition et configuration ; les clés du laboratoire sont des valeurs factices.

## 08 — Terminer avec une décision que l’on peut défendre

La fiche de pilote sépare faits observés, calculs inventés et points à confirmer. La décision peut être poursuivre sur un périmètre limité, corriger, louer une autre capacité ou arrêter. Le guide donne les étapes facultatives d’un essai réel.

### Narration

Rassemblons maintenant les sorties. Nous avons un usage, des responsables, une carte du service, une politique d’accès et un protocole de qualité et de charge. Le dossier doit permettre à une personne qui n’a pas suivi les essais de comprendre pourquoi nous proposons une suite, et dans quelles conditions cette proposition reste valable.

Le laboratoire exécute d’abord les contrôles de contrat. Il vérifie une clé inconnue, un mauvais projet, un repli interdit, une limite atteinte et un service non prêt. Il montre ensuite la différence entre les dix opérations terminées et les résultats acceptés. Les fichiers de résultat conservent les cas détaillés. Aucun chiffre n’y est présenté comme un benchmark de moteurs ou de modèles réellement déployés.

Le parcours facultatif remplace progressivement les réponses fictives par une destination réelle. On commence avec des données autorisées et une seule application, puis on rejoue les critères. On conserve les versions et les observations de démarrage avant d’augmenter le trafic. Les commandes de création d’une capacité payante ne sont pas exécutées par le cours ; le guide les laisse à la procédure de pilote retenue par l’équipe.

Si nous passons par Google, la première action est la revue de faisabilité avec la fiche fournie : offre actuelle, modèle précis, conteneur, matériel disponible, région, accès, coûts et arrêt. La réponse doit être rattachée au compte et au périmètre de l’entreprise. Une page de catalogue générale est une source utile, mais elle ne garantit pas le quota ni les conditions de notre futur essai.

La décision ne se limite pas à oui ou non pour toute l’entreprise. Nous pouvons poursuivre la synthèse relue avec une petite équipe, garder certains usages sur leur service actuel et refuser encore les actions automatiques. Cette progression donne des preuves de qualité et d’exploitation sans attendre une autonomie totale sur chaque couche matérielle et logicielle.

Nous notons aussi ce qui ferait changer la décision : une erreur critique, un délai incompatible, un coût par résultat trop élevé ou une configuration réellement disponible ailleurs. La date de revue et le responsable évitent que le pilote reste indéfiniment en mode provisoire. Une expérience arrêtée peut être utile si elle produit une conclusion claire et des ressources correctement fermées.

Nous avons ainsi transformé l’idée de service interne en essai transmissible. La suite va approfondir un levier de capacité : déplacer une partie du KV cache hors de la mémoire GPU. Ce levier peut aider certains usages, mais il introduit des transferts et des choix de stockage. Nous allons les chiffrer avant de les confondre avec une accélération automatique du service.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## Exercices facultatifs

### La gateway accepte une clé mais le moteur n’a pas chargé les poids. Quelle conclusion convient ?

Le service complet n’est pas encore prêt pour l’usage.

Accès et disponibilité du calcul sont deux conditions différentes.

### Une page Google décrit les conteneurs personnalisés. Quelle étape reste nécessaire pour notre modèle ?

Confirmer révision, image, licence, matériel, région et quota du pilote.

Le contrat général doit devenir une configuration réalisable.

### B termine 10 opérations, mais 8 résultats satisfont les critères. Le seuil annoncé est 9. Que décider ?

Ne pas admettre B pour le périmètre complet à ce stade.

Corriger ou réduire explicitement le périmètre reste possible.

### La destination principale tombe pour des données privées. B n’est pas autorisée. Que faire ?

Refuser ce repli et utiliser la conduite prévue pour cette indisponibilité.

Le repli doit rester dans les droits et la qualification de l’usage.

## Glossaire

- **Gateway** : Passerelle qui reçoit les demandes et applique le routage et les contrôles configurés.
- **Moteur d’inférence** : Logiciel qui charge et exécute le modèle sur le matériel disponible.
- **Readiness** : État indiquant que le service peut accepter le travail prévu, selon les contrôles configurés.
- **Open weights** : Poids accessibles sous une licence à examiner ; ne signifie pas absence de conditions.
- **Virtual key** : Identité d’accès gérée par une passerelle ; portée et limites dépendent de la configuration.
- **Résultat accepté** : Résultat qui satisfait les critères de l’usage, au-delà d’une opération terminée.

## Registre des sources

- [vLLM — Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 3 décembre 2026. Distinguer attente, début de réponse, génération et durée complète.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [SGLang — documentation](https://docs.sglang.ai/) — Documentation consultée le 3 décembre 2026. Moteur de service, modèles supportés et réglages à contrôler avant déploiement.
- [LiteLLM — vLLM provider](https://docs.litellm.ai/docs/providers/vllm) — Documentation consultée le 3 décembre 2026. Passerelle vers un moteur auto-hébergé ; distincte du calcul du modèle.
- [LiteLLM — Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — Documentation consultée le 3 décembre 2026. Accès, quotas et budgets selon édition et configuration ; les clés du laboratoire sont des valeurs factices.
- [Google Cloud — custom container for inference](https://cloud.google.com/vertex-ai/docs/predictions/use-custom-container) — Documentation consultée le 3 décembre 2026. Contrat du conteneur et endpoint ; vérifier région, quotas, image et support du modèle choisi avec Google. Aucun GPU loué dans ce cours.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
