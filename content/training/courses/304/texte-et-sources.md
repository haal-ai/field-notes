# 304 — Bots, schedules et coordination de travaux

Le rapport de versions devient une responsabilité récurrente : décider quand travailler, garder l’état, éviter les doublons et rendre l’arrêt vérifiable.

## Objectif

Définir un bot borné, ses déclenchements, ses preuves et sa reprise, puis préparer un essai sans confondre activité et résultat utile.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Confier une responsabilité, avec un résultat et une limite

Mission proposée : préparer un brouillon quotidien du rapport alpha à partir de sources autorisées et connues. Le bot ne publie pas de message externe dans le pilote.

Le besoin précise le destinataire, la période, le résultat accepté, les ressources et les conditions d’arrêt.

### Narration

Un rapport doit être produit chaque matin. Le premier essai fonctionne, puis une interruption survient et le bot publie deux fois le même résultat. Suivons ce travail dans le temps pour décider ce qu’un bot doit retenir, reprendre et vérifier.

Les agents du niveau deux cents savaient conduire une tâche. Nous allons maintenant lui donner une durée et des reprises. Le rapport de versions peut devenir un travail quotidien : examiner les sources autorisées, relever les changements et préparer un brouillon pour la personne responsable. C’est une responsabilité récurrente, avec un résultat attendu et un propriétaire.

Dans Kiro Crew, un bot est un agent persistant qui peut coordonner des travaux et les reprendre. Il garde son propre fil de conversation, son espace de travail et sa mémoire selon les fonctions du produit. Le mot persistant ne signifie pas qu’il travaille utilement en permanence ; il signifie notamment que le travail et son état peuvent dépasser un échange ponctuel.

Notre mission d’essai sera volontairement précise. Chaque jour retenu, le bot prépare un brouillon du rapport alpha à partir d’un petit corpus de démonstration. Il conserve les références et les erreurs rencontrées. Le pilote ne lui demande aucune publication dans une messagerie ni aucune modification d’un dépôt d’entreprise.

Nous définissons le résultat accepté avant l’horaire. Le brouillon doit indiquer les versions retenues, leurs références et les limites de lecture. S’il manque une source nécessaire, il doit garder ce point visible. Une simple phrase disant qu’il a vérifié les nouveautés ne permettrait pas de reprendre le travail ni de contrôler la qualité du rapport.

Nous définissons aussi le propriétaire. Une personne ou une équipe doit pouvoir revoir le but, comprendre un échec et arrêter le service. Un bot créé sans responsable peut continuer à consommer du temps ou à produire des rapports que personne ne lit. La question pratique est donc autant qui utilise le résultat que à quelle fréquence le calcul se lance.

Le laboratoire rejoue les états de ce workflow avec un petit programme déterministe. Aucun bot Kiro Crew, worker ou schedule réel n’est créé pour produire ses résultats. Cette séparation permet d’ouvrir les cas de doublon et d’interruption sans envoyer de message ni lancer de modèle. L’exercice facultatif donnera ensuite les repères pour un pilote manuel dans Kiro Crew.

Nous choisissons une seule personne destinataire pour commencer. Elle pourra dire si le rapport arrive au bon moment et s’il lui évite réellement une recherche. Si le résultat ne sert encore à personne, répéter le calcul ne résoudra pas ce manque. Cette petite décision donne aussi un interlocuteur clair en cas de question ou d’échec.

Nous allons suivre le même travail dans le temps : son cadre, son déclenchement, sa coordination, ses preuves et son arrêt. Les notions de contexte et de contrôle sont déjà posées. Ici, nous les appliquons à une responsabilité qui peut se réveiller plusieurs fois, recevoir un résultat tardif et devoir reprendre après un échec.

### Sources

- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Kiro Crew — Set up a bot](https://kiro.dev/docs/crew/bots/quickstart/) — Documentation consultée le 3 décembre 2026. Création, objectif et premiers réglages ; exercice à réaliser sur un bot de démonstration isolé.

## 02 — Configurer le bot avant de lui donner une activité récurrente

Le cadre précise données accessibles, outils, moteur, droits et emplacement des preuves. La mémoire d’un nouveau bot ne reprend pas automatiquement l’historique des chats ordinaires.

Vérifier le mode de permissions réel : la documentation consultée indique Trust comme mode initial des nouveaux bots. Un workspace séparé n’est pas à lui seul une frontière d’accès aux fichiers.

### Narration

Avant de définir un réveil, préparons le cadre du bot. Nous lui donnons un nom de démonstration, un but court et un espace de travail adapté. Le corpus contient seulement les fichiers choisis pour l’essai. Nous notons le moteur et le modèle utilisés, afin de savoir quelle combinaison produit les résultats que nous examinerons.

Un nouveau bot possède son propre contexte. La documentation actuelle précise qu’il démarre avec une mémoire distincte et ne reprend pas automatiquement tout l’historique des chats ordinaires. Il faut donc fournir le brief utile, les règles du rapport et les références nécessaires. Un but disant fais comme dans notre ancienne discussion serait insuffisant pour un travail transmissible.

Dans notre exemple, le cadre nomme le dossier de données de test et le dossier de brouillons. Il dit que les sources sont lues, que les erreurs sont conservées et qu’aucun message externe n’est attendu. Le contrôle doit être cohérent avec ces limites dans le harness et les outils réels. Une phrase dans le but ne remplace pas l’application de droits.

Vérifions particulièrement le mode de permissions affiché. La documentation consultée indique que les nouveaux bots commencent en mode Trust, sous les politiques de sécurité du produit. Pour un essai guidé, il faut donc choisir et contrôler le mode approprié au périmètre, plutôt que supposer que chaque action attendra forcément une approbation manuelle.

L’espace de travail ou le worktree séparé aide à organiser les changements. Il ne constitue pas à lui seul une isolation d’accès à tout le système de fichiers. Le pilote doit regarder ce que le moteur peut effectivement lire et modifier. Les vérifications de cible étudiées dans la formation deux cent six restent pertinentes pour cette installation.

Nous préparons également le lieu des preuves : données d’entrée, version du corpus, brouillon et petit journal de contrôle. Les paramètres du bot n’ont pas besoin d’embarquer tous ces contenus dans une seule longue instruction. Ils doivent permettre de retrouver les supports et d’identifier la prochaine action sans dépendre d’un souvenir implicite.

Le profil doit rester assez lisible pour un remplaçant. Il doit pouvoir retrouver les fichiers nécessaires, voir les actions prévues et comprendre où le brouillon est rangé. Une capacité ne doit pas dépendre d’une clé ou d’un chemin recopié dans une conversation ancienne sans explication de son rôle et de sa portée.

Une fois ce cadre relu, nous pouvons choisir un déclenchement. Nous commencerons par une exécution manuelle sur les données de test, puis nous envisagerons la récurrence. Ce passage progressif permet de vérifier que le rapport intéresse réellement son destinataire et que le chemin fonctionne, avant de répéter automatiquement la même tâche plusieurs jours de suite.

### Sources

- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Kiro Crew — Manage bots](https://kiro.dev/docs/crew/bots/manage-bots/) — Documentation consultée le 3 décembre 2026. Réglages, permissions, horaires et gestion des sessions ; vérifier les valeurs réellement affichées.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 03 — Heartbeat, schedule et check-in ne demandent pas le même travail

Un schedule personnalisé porte une tâche et un horaire. Heartbeat réveille le bot pour avancer vers son but. Les check-ins de buts ont encore leurs propres réglages.

Fermer le chat ne désactive pas une activité planifiée. Le fonctionnement dépend notamment du gateway, du service de modèle et des outils nécessaires.

### Narration

Une fois le cadre prêt, nous choisissons pourquoi le bot se réveille. Un schedule personnalisé demande un travail défini à une date ou à un intervalle. Dans notre cas, ce pourrait être préparer le brouillon quotidien du rapport. Nous savons alors quel résultat attendre de ce déclenchement et comment constater qu’il manque.

Heartbeat a un autre rôle. Il réveille le bot pour examiner ce qui pourrait faire avancer son but. Le travail choisi peut donc dépendre de l’état du projet. Ce mécanisme n’est pas équivalent à une tâche précise dont on attend exactement la même forme de résultat à chaque heure donnée.

Les check-ins de buts peuvent suivre des jalons ou préparer une revue périodique. Dans la documentation actuelle de Kiro Crew, les réglages de schedules et ceux des buts se trouvent dans des parties distinctes du profil. Pour arrêter une activité, il faut donc savoir lequel de ces mécanismes la déclenche réellement, au lieu de ne regarder qu’une seule liste.

Pour le rapport alpha, nous préférons commencer par un déclenchement manuel, puis un schedule explicite si le besoin quotidien est confirmé. Ce choix n’affirme pas que Heartbeat serait moins bon en général. Il relie simplement le mécanisme à un résultat connu, ce qui facilite l’essai, la mesure et le traitement d’un échec.

L’heure doit être définie avec son fuseau. Un horaire local peut se répéter ou ne pas exister lors d’un changement d’heure. Le laboratoire montre deux instants distincts d’octobre deux mille vingt-six qui s’affichent tous deux à deux heures trente à Paris, avec des décalages différents. La politique de déclenchement doit décider ce que cela signifie pour le travail attendu.

Fermer l’onglet du bot ne désactive pas les tâches planifiées. Elles peuvent continuer pendant que le gateway Kiro Crew fonctionne, avec les services et les ressources nécessaires. À l’inverse, éteindre la machine hôte ou perdre une dépendance peut empêcher le travail. Nous devons regarder l’exécution réelle et le traitement des occurrences manquées dans l’installation retenue.

Prenons un rythme hypothétique toutes les quinze minutes pendant une journée complète. Il peut représenter quatre-vingt-seize réveils, contre vingt-quatre pour un rythme horaire. Ce sont des comptes de déclenchements possibles, avant les workers, les reprises et les réveils éventuellement ignorés. Ils ne donnent pas un prix ni un nombre de résultats utiles. Le destinataire doit nous aider à choisir si cette fréquence apporte assez d’information nouvelle.

Le bon rythme se décide avec le destinataire. Si une source change une fois par semaine, une vérification très fréquente peut produire surtout des exécutions sans information nouvelle. Nous pouvons commencer petit et mesurer les changements utiles. L’objectif est une responsabilité fiable et exploitable, pas un maximum de réveils ou de messages.

### Sources

- [Kiro Crew — Scheduling](https://kiro.dev/docs/crew/features/cron/) — Documentation consultée le 3 décembre 2026. Tâches planifiées et exécution sous un gateway actif ; aucun schedule activé pour la formation.
- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Kiro Crew — Manage bots](https://kiro.dev/docs/crew/bots/manage-bots/) — Documentation consultée le 3 décembre 2026. Réglages, permissions, horaires et gestion des sessions ; vérifier les valeurs réellement affichées.

## 04 — Un worker reçoit un travail délimité et rend des faits

Le conductor peut confier des travaux à des workers. Le brief précise les entrées, la mission, les droits et la forme du retour.

Les travaux indépendants peuvent être séparés ; les étapes qui consomment un résultat doivent attendre ce résultat. Le conducteur conserve la vue d’ensemble et les limites du workflow.

### Narration

Un bot Kiro Crew peut traiter directement un petit travail ou coordonner des workers dans des sessions distinctes. Le bot qui organise l’ensemble est souvent appelé conductor. Nous allons garder ces termes, car ils permettent de lire la documentation et les vues du produit. Ils désignent des rôles de travail, pas des garanties de qualité automatiques.

Pour notre rapport, un premier travail pourrait examiner les publications et un autre vérifier la fraîcheur des références. Ils peuvent être séparés si leurs entrées sont disponibles et si leur coordination est claire. La rédaction finale doit ensuite attendre les informations dont elle dépend. La décomposition doit suivre ces dépendances, plutôt que chercher à tout faire en parallèle.

Chaque brief indique les données à utiliser et le résultat attendu. Le worker chargé des références reçoit les identifiants, les documents de test et les critères de validité. Il doit retourner les lectures réussies, les refus et les points non résolus. Il ne doit pas inventer une validation pour permettre au conductor de terminer son rapport.

Le retour nomme aussi les fichiers produits ou modifiés. Une ligne disant travail terminé ne suffit pas si personne ne sait où se trouve la preuve. Le conductor rapproche les retours du but initial et des critères. Il peut demander une précision, compléter un contrôle ou présenter une limite à la personne responsable.

Partager un workspace facilite l’accès aux mêmes supports, mais demande de décider qui écrit quoi. Deux workers qui modifient simultanément le même rapport peuvent écraser leurs changements. Pour l’exercice, nous préférons des résultats séparés puis un assemblage explicite. Une intégration réelle devra vérifier les mécanismes de travail et de résolution proposés par sa version.

Le budget doit couvrir aussi la coordination. Les lectures, les appels de modèles et les reprises des workers font partie du travail global. Si chaque étape reçoit un budget neuf sans tenir compte de celui du parent, le délai et la dépense peuvent dépasser l’intention. Nous choisissons donc une borne de pilote et une règle d’arrêt pour l’ensemble.

Le laboratoire ne lance aucun de ces agents. Il rejoue les retours et les états qui rendent cette coordination observable. C’est une première vérification du contrat. Un pilote réel ajoutera le comportement du modèle, la qualité des briefs et les chemins d’outils, tout en gardant les mêmes exigences sur les résultats, les erreurs et la reprise.

### Sources

- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 05 — L’état doit permettre de reprendre sans réinventer l’histoire

L’état de démonstration distingue en attente, en cours, échec, brouillon prêt et interrompu. Il conserve une identité de travail et un numéro de tentative.

Une nouvelle conversation ou un redémarrage ne prouve pas qu’un travail précédent n’a produit aucun effet.

### Narration

Un travail récurrent a besoin d’un état qui ne dépende pas seulement du dernier message affiché. Pour notre rapport, nous distinguons en attente, en cours, en échec, brouillon prêt et interrompu. Chaque état répond à une question concrète : faut-il démarrer, attendre, reprendre, relire ou traiter une interruption ?

Nous donnons aussi une identité au travail attendu. Dans l’exercice, elle désigne le rapport du jour pour le projet alpha. Une tentative possède son propre numéro. Cette distinction permet de comprendre qu’une reprise après échec appartient au même travail utile, tout en correspondant à une nouvelle exécution qui peut recevoir des retours différents.

Le dossier conserve la version des entrées utilisées. Un brouillon produit avec un ancien corpus ne devient pas automatiquement le rapport de nouvelles données apparues ensuite. Si nous demandons une nouvelle édition, nous devons lui donner une identité ou une règle de mise à jour appropriée. Sinon, le mécanisme de déduplication pourrait supprimer une reprise que nous voulions réellement effectuer.

L’état conserve les actions déjà observées. Si un brouillon existe, une interruption ultérieure ne le fait pas disparaître par définition. Si le retour d’une sauvegarde manque, l’issue peut rester inconnue jusqu’à vérification. Nous ne transformons pas un état ambigu en absence d’effet pour faciliter la relance.

Le laboratoire enregistre un état dans un fichier temporaire, le relit et vérifie que les informations nécessaires sont conservées. Cette petite expérience montre la continuité d’un registre, pas la fiabilité d’une base de données de production. Une vraie installation devra traiter ses écritures, ses sauvegardes et ses pannes selon les garanties retenues.

La mémoire de l’agent peut aider à retrouver des intentions ou des décisions. Le registre d’exécution garde les faits du travail : tentative, entrée, résultat et état. Nous évitons d’utiliser un résumé libre comme seul compteur de ce qui a été fait. Les deux supports se complètent lorsqu’ils ont un rôle défini et des références cohérentes.

Un état inconnu peut être une conclusion utile. Si un retour s’est perdu et que la ressource ne peut pas être vérifiée immédiatement, nous conservons cette incertitude. Relancer automatiquement pour obtenir une réponse plus propre peut créer un effet supplémentaire. Le registre doit aider à prendre cette décision, pas seulement afficher une réussite ou un échec simplifiés.

Pour reprendre, la première action est donc de lire l’état et de vérifier les ressources concernées. Le conductor peut ensuite choisir une nouvelle tentative ou présenter le résultat déjà prêt. Ce chemin réduit les actions répétées et rend le service plus facile à transmettre à quelqu’un qui n’a pas suivi les réveils précédents.

### Sources

- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Kiro Crew — Scheduling](https://kiro.dev/docs/crew/features/cron/) — Documentation consultée le 3 décembre 2026. Tâches planifiées et exécution sous un gateway actif ; aucun schedule activé pour la formation.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 06 — Un second réveil ne doit pas forcément créer un second rapport

Dans le rejeu, deux réveils pendant la même tentative sont regroupés. Après un brouillon prêt, un réveil identique ne le produit pas une deuxième fois.

Après échec, une nouvelle tentative est possible ; un retour tardif de l’ancienne tentative est conservé comme tardif et ne remplace pas le résultat courant.

### Narration

Un événement peut arriver plusieurs fois. Une personne peut aussi lancer manuellement un travail déjà déclenché par l’horaire. Pour notre besoin quotidien, nous ne voulons pas que chaque signal crée automatiquement un nouveau rapport identique. Le bot doit décider si ce signal représente un travail nouveau ou une demande déjà prise en compte.

Le premier scénario du laboratoire reçoit un réveil, puis un second avant la fin. La première tentative est déjà en cours. Le deuxième signal est regroupé avec ce travail au lieu de créer une autre tentative. Lorsque le résultat arrive, un seul brouillon est enregistré. Un nouveau réveil de même identité après cette réussite ne crée pas non plus un deuxième brouillon.

Cette propriété se définit au niveau du travail et de ses effets. Produire deux fois le même texte ne suffit pas si le système envoie ensuite deux notifications ou crée deux entrées dans un registre. Dans notre pilote, aucune notification externe n’est envoyée. Une future publication aurait besoin de sa propre règle de déduplication et d’un contrôle du résultat réel.

Le deuxième scénario commence par un échec. La reprise démarre une tentative numéro deux. Un résultat de la tentative numéro un arrive ensuite avec du retard. Le registre reconnaît cette ancienne identité et ne la prend pas pour l’achèvement de la tentative courante. Il garde le fait qu’un retour tardif a été reçu, afin de rendre le diagnostic possible.

Ce contrôle protège le sens du workflow, mais ne résout pas toutes les pannes possibles. Si un service externe a déjà reçu une écriture dont la réponse s’est perdue, l’application peut devoir vérifier ce service ou utiliser un mécanisme de déduplication prévu pour lui. Notre petit numéro de tentative n’annule pas magiquement les effets déjà produits ailleurs.

La règle peut changer selon le besoin. Un rapport quotidien peut regrouper les réveils du jour, tandis qu’une demande explicite de nouvelle édition doit être traitée comme un autre travail. Nous devons écrire cette décision, notamment lorsque les données d’entrée changent. La bonne identité dépend de ce qui rend un résultat distinct et utile pour le destinataire.

Le journal du rejeu garde la décision prise pour chaque réveil : démarrer, regrouper, ignorer un travail déjà prêt ou rester en pause. Nous pouvons ainsi expliquer pourquoi trois signaux n’ont produit qu’un brouillon. Le nombre de réveils et le nombre de résultats utiles décrivent deux choses différentes.

Pour le pilote Kiro Crew, préparons donc les doublons comme de vrais cas de test. Un déclenchement pendant l’exécution, un autre après réussite et une reprise après échec ne sont pas la même situation. Le résultat attendu doit être défini pour chacun, puis vérifié dans les sessions, les fichiers et les notifications effectivement utilisés.

### Sources

- [Kiro Crew — Scheduling](https://kiro.dev/docs/crew/features/cron/) — Documentation consultée le 3 décembre 2026. Tâches planifiées et exécution sous un gateway actif ; aucun schedule activé pour la formation.
- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 07 — Arrêter les réveils futurs et traiter le travail en cours

L’arrêt couvre plusieurs éléments : désactiver les déclenchements futurs, interrompre ou laisser finir le travail courant selon la règle choisie, puis vérifier les résultats tardifs et les effets déjà produits.

Fresh start n’est pas un bouton universel d’arrêt des workers et schedules. Le pilote doit vérifier les contrôles réellement utilisés.

### Narration

Un service récurrent doit avoir un arrêt compréhensible. Mettre un schedule en pause empêche ses futurs déclenchements selon le produit, mais ne dit pas nécessairement ce qui arrive à un worker déjà lancé. Fermer un chat agit encore sur autre chose. Nous séparons ces actions pour éviter qu’un indicateur disparu donne une fausse impression d’arrêt complet.

La première décision concerne les réveils futurs. Nous repérons le mécanisme actif : schedule personnalisé, Heartbeat ou check-in de but. Dans Kiro Crew, leurs réglages peuvent se trouver dans des vues distinctes du profil et de la planification. Nous notons lesquels ont été désactivés et nous vérifions qu’ils ne déclenchent plus le travail attendu.

La deuxième décision concerne l’exécution courante. Selon l’opération et les fonctions disponibles, nous pouvons demander une interruption ou attendre un point de fin défini. Dans les deux cas, nous conservons l’état : ce qui a été lu, ce qui a été écrit et ce qui reste inconnu. Une demande d’arrêt envoyée ne suffit pas à décrire l’issue de toutes les opérations.

Le troisième scénario du laboratoire met les futurs réveils en pause puis interrompt la tentative courante. Un résultat arrive malgré cela. Le registre ne le transforme pas en nouveau brouillon validé : il le garde comme retour tardif à examiner. Aucun message externe n’est envoyé. Le scénario vérifie cette décision de workflow, sans prétendre arrêter un vrai moteur de modèle.

La documentation de Kiro Crew distingue aussi Fresh start. Cette action repart avec un contexte de conversation frais selon les règles du produit. Elle n’est pas une façon de supprimer toute mémoire, tous les buts, tous les workers et tous les horaires. Pour notre arrêt, nous utilisons donc les contrôles correspondant aux ressources concernées et nous observons leurs états.

Une fois l’arrêt demandé, nous vérifions les effets durables. Le dernier brouillon existe-t-il encore ? Un fichier partiel doit-il être conservé pour diagnostic ? Une publication extérieure a-t-elle déjà eu lieu ? Le pilote doit répondre à ces questions avec des faits, surtout si plusieurs personnes partagent la responsabilité du bot.

Le plan de relais peut tenir dans une courte liste de ressources : déclenchements actifs, sessions en cours, fichiers produits et éventuels effets externes. Pour chacune, nous notons le contrôle utilisé et l’état observé. Une personne qui reprend le service peut ainsi distinguer ce qui est déjà arrêté de ce qui demande encore une vérification.

Nous préparons enfin la reprise éventuelle. Elle relira le registre et les résultats existants avant de créer une nouvelle tentative. Cette continuité évite de reconstruire le travail depuis un simple souvenir de conversation. Le responsable peut alors décider de reprendre, de changer le cadre ou de clôturer le service avec ses limites connues.

### Sources

- [Kiro Crew — Manage bots](https://kiro.dev/docs/crew/bots/manage-bots/) — Documentation consultée le 3 décembre 2026. Réglages, permissions, horaires et gestion des sessions ; vérifier les valeurs réellement affichées.
- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Kiro Crew — Scheduling](https://kiro.dev/docs/crew/features/cron/) — Documentation consultée le 3 décembre 2026. Tâches planifiées et exécution sous un gateway actif ; aucun schedule activé pour la formation.

## 08 — Tester petit, puis décider du rythme utile

Exercice facultatif : rejouer les scénarios locaux, puis préparer un bot de démonstration et une exécution manuelle dans Kiro Crew.

Les cas couvrent succès, doublon, échec, retour tardif, interruption et fuseau horaire. La récurrence n’est activée qu’après avoir qualifié le chemin retenu.

### Narration

Nous pouvons maintenant préparer un pilote que quelqu’un d’autre pourra reprendre. Le dossier contient le but, les sources de démonstration, les critères du brouillon et les cas d’arrêt. La première étape est de rejouer le petit programme local pour comprendre les états, sans avoir à installer ou activer une nouvelle activité dans votre Crew.

L’exécution montre trois scénarios. Le chemin normal regroupe les réveils identiques et produit un seul brouillon. Le chemin d’échec démarre une seconde tentative et écarte le retour tardif de la première. Le chemin d’arrêt garde la tentative interrompue sans produire un brouillon supplémentaire. Les résultats sont fournis pour que vous puissiez comparer votre lecture aux événements enregistrés.

Le laboratoire affiche aussi deux instants qui correspondent à la même heure locale lors du passage à l’heure d’hiver à Paris. Les décalages horaires les distinguent. Cet exemple ne décide pas pour vous de la politique d’exécution ; il montre pourquoi un horaire affiché seul peut être insuffisant pour identifier un travail et expliquer un doublon.

Pour poursuivre dans Kiro Crew, utilisez un bot de démonstration séparé. Depuis Bots, suivez le parcours de création documenté, ouvrez son profil et vérifiez le but, les données, le moteur, les permissions et les mécanismes de réveil. Gardez les activités récurrentes désactivées tant que l’exécution manuelle et les contrôles nécessaires n’ont pas été examinés.

Confiez ensuite une tâche limitée sur le corpus de test. Retrouvez sa session, son brouillon et ses retours d’erreur. Vérifiez le comportement d’un arrêt avec les outils disponibles dans cette version. Si vous ajoutez une récurrence pour votre essai, notez l’horaire, le fuseau, le mécanisme utilisé et la façon de le désactiver après le test.

Le compte rendu sépare ce qui a été simulé de ce qui a été observé dans Kiro Crew. Un registre local réussi ne prouve pas que le gateway reprend après une panne. Une session terminée ne prouve pas que le destinataire utilise le rapport. Ces questions peuvent être mesurées progressivement avec le pilote et les personnes concernées.

Nous avons ainsi transformé une tâche répétée en responsabilité bornée, avec des états et des preuves. La formation suivante utilisera ce cadre pour construire une petite application : une surface pour examiner le travail, un backend pour les opérations et des interfaces qui restent explicites. Le bot et l’application pourront alors servir un besoin commun sans confondre leur rôle ni leurs droits.

### Sources

- [Kiro Crew — Set up a bot](https://kiro.dev/docs/crew/bots/quickstart/) — Documentation consultée le 3 décembre 2026. Création, objectif et premiers réglages ; exercice à réaliser sur un bot de démonstration isolé.
- [Kiro Crew — Manage bots](https://kiro.dev/docs/crew/bots/manage-bots/) — Documentation consultée le 3 décembre 2026. Réglages, permissions, horaires et gestion des sessions ; vérifier les valeurs réellement affichées.
- [Kiro Crew — Scheduling](https://kiro.dev/docs/crew/features/cron/) — Documentation consultée le 3 décembre 2026. Tâches planifiées et exécution sous un gateway actif ; aucun schedule activé pour la formation.

## Exercices facultatifs

### Deux réveils concernent le même rapport pendant une tentative déjà en cours. La politique veut une seule édition. Quel comportement correspond à ce besoin ?

Regrouper le second réveil avec le travail en cours.

Le signal ne représente pas ici une nouvelle édition.

### La tentative 2 est en cours lorsqu’un résultat de tentative 1 arrive. Que vérifier ?

L’identité et l’état du travail avant d’utiliser ce retour.

Le retour tardif ne doit pas être confondu avec le résultat attendu.

### Le chat est fermé. Peut-on conclure qu’un schedule ne se déclenchera plus ?

Il faut vérifier le mécanisme planifié et son état dans l’installation.

Le contrôle porte sur le mécanisme réel, pas seulement sur la vue.

### Le bot a un worktree séparé. Qu’est-ce que cela démontre à lui seul ?

Qu’il dispose d’un espace de changements distinct ; les droits restent à vérifier.

Organisation et contrôle d’accès sont deux propriétés distinctes.

## Glossaire

- **Bot** : Agent persistant chargé d’un but et pouvant coordonner des travaux selon ses capacités.
- **Conductor** : Rôle qui organise le travail et rapproche les retours du but et des critères.
- **Worker** : Session recevant un travail délimité et retournant son résultat.
- **Schedule** : Déclenchement d’une tâche à une date ou à un intervalle défini.
- **Heartbeat** : Réveil du bot pour examiner comment avancer vers son but.
- **Idempotence** : Propriété définie sur une opération : la répéter ne produit pas d’effet supplémentaire dans le périmètre prévu.

## Registre des sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Kiro Crew — How bots work](https://kiro.dev/docs/crew/bots/how-bots-work/) — Documentation consultée le 3 décembre 2026. Conductor, contexte persistant, workers et déclenchements ; les simulations du cours ne sont pas des exécutions d’agent.
- [Kiro Crew — Scheduling](https://kiro.dev/docs/crew/features/cron/) — Documentation consultée le 3 décembre 2026. Tâches planifiées et exécution sous un gateway actif ; aucun schedule activé pour la formation.
- [Kiro Crew — Set up a bot](https://kiro.dev/docs/crew/bots/quickstart/) — Documentation consultée le 3 décembre 2026. Création, objectif et premiers réglages ; exercice à réaliser sur un bot de démonstration isolé.
- [Kiro Crew — Manage bots](https://kiro.dev/docs/crew/bots/manage-bots/) — Documentation consultée le 3 décembre 2026. Réglages, permissions, horaires et gestion des sessions ; vérifier les valeurs réellement affichées.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
