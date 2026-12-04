# 308 — Choisir ses dépendances et préparer un repli

Un autre modèle ou fournisseur ne devient une solution de repli que lorsqu’il sait reprendre un usage, ses données et ses contrôles.

## Objectif

Construire une décision d’architecture avec une alternative testée, des critères d’admission, des responsabilités et une reprise mesurable.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Choisir ce que l’on doit pouvoir continuer à faire

Le périmètre est un usage et son résultat attendu. Le repli doit reprendre ce travail avec des droits, une qualité et des délais acceptables. Changer une adresse de service ne démontre pas à lui seul la continuité.

### Narration

Le service fonctionne avec son fournisseur habituel. Nous voulons maintenant savoir ce qui se passerait si cet accès changeait demain. Choisissons une tâche réelle et un repli, puis regardons ce qu’il faut effectivement transférer, reconstruire et tester.

Nous avons parcouru la construction d’une fonction, ses preuves et le service qui peut l’alimenter. Il reste une décision d’entreprise : de quoi voulons-nous dépendre, et que devons-nous pouvoir continuer à faire si une dépendance devient indisponible ou inadaptée ? Cette formation transforme cette question en choix d’architecture et en exercice de repli, avec un périmètre que l’on peut vérifier.

Reprenons notre usage de synthèse interne relue. Il lit des sources autorisées, prépare un résultat et conserve un brouillon. Nous n’avons pas besoin de promettre le remplacement de toute l’intelligence artificielle de l’entreprise pour rendre ce travail moins dépendant d’un seul service. Nous devons savoir quelles fonctions de cet usage peuvent être reprises et quelles limites la personne accepte pendant une interruption.

Le besoin peut être formulé ainsi : conserver l’accès aux sources et produire un brouillon correct même si la destination principale ne répond plus. Certaines améliorations de confort peuvent attendre. En revanche, perdre les références ou envoyer les documents vers une destination non autorisée n’est pas un mode dégradé acceptable. Cette hiérarchie des exigences guide le choix de l’alternative.

Il faut aussi préciser l’événement qui déclenche la décision. Une panne de quelques minutes, un changement durable de prix, une fonction retirée et une nouvelle règle sur les données ne demandent pas forcément la même réponse. Nous conservons plusieurs scénarios, sans affirmer qu’ils se produiront tous. Le dossier stratégique du niveau six cents examinera leurs causes et leur évolution ; ici, nous préparons les capacités de reprise.

Une solution de repli doit être disponible pour les personnes qui en auront besoin. Un compte personnel non transmissible, une machine éteinte ou un modèle seulement mentionné dans une présentation ne suffisent pas. L’équipe doit connaître l’accès, les données, le propriétaire et les contrôles qui permettent un essai. La préparation se juge donc sur une action réalisable, pas uniquement sur un nom inscrit dans une liste.

Notre laboratoire utilise deux adaptateurs fictifs pour rendre cette distinction visible. Tous deux terminent les dix opérations du protocole. Le premier satisfait la totalité des critères ; le second manque deux des dix résultats attendus. Nous allons regarder pourquoi ce second chemin peut être raccordé techniquement sans être encore admis pour reprendre tout le travail. Nous ne comparons aucun fournisseur réel dans ce jeu préparé.

La première sortie est une phrase de continuité claire : quel travail doit continuer, pour qui, avec quel résultat minimum et pendant quelle situation ? Si cette phrase reste vague, il est trop tôt pour annoncer un niveau d’indépendance. Nous allons maintenant décomposer les dépendances qui rendent cette phrase réalisable ou fragile.

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 02 — Repérer les dépendances que l’on peut déplacer séparément

La carte distingue surface, harness, modèle, moteur, outils, données et exploitation. Chaque couche peut avoir un propriétaire, une licence, un format ou un compte différent. Le degré de réversibilité se décrit couche par couche.

### Narration

Dessiner une seule boîte fournisseur masque les choix possibles. Notre application possède une surface, des règles métier et un adaptateur. L’agent éventuel possède un harness et des outils. Le service d’inférence possède une gateway, un moteur, des poids et du matériel. Les documents et les brouillons ont encore leurs lieux de conservation. Nous reprenons cette carte pour identifier ce qui peut changer séparément.

La première dépendance visible est souvent la surface de travail. Elle porte les habitudes, les projets et parfois les notes des utilisateurs. Une surface ouverte peut faciliter l’inspection et l’adaptation, mais il faut encore savoir exporter les contenus et retrouver les sessions utiles. Le mot open source ne constitue pas un test de reprise des données ni une garantie que toute fonction reste disponible sans service distant.

Le harness est une autre couche. Il organise le contexte, les outils et le déroulement des tâches. Le remplacer peut modifier les demandes envoyées au modèle, les contrôles et les retours visibles. Nous devons donc rejouer les cas d’usage, même si les poids du modèle restent identiques. Une même réponse brute ne signifie pas que le travail complet a les mêmes droits ou les mêmes effets.

Le modèle et le moteur doivent également être séparés dans la décision. Des poids accessibles peuvent réduire certaines dépendances à un service, tout en demandant un moteur compatible, de la mémoire et une équipe pour les exploiter. À l’inverse, un service géré peut être facile à appeler mais limiter les versions et les réglages disponibles. Nous choisissons selon ce qui compte pour l’usage et les moyens réels de l’équipe.

Les outils et les données peuvent être les dépendances les plus difficiles à déplacer. Le rapport peut être en Markdown portable alors que les autorisations, les références ou les pièces jointes restent dans un système auquel le remplaçant n’a pas accès. Nous demandons donc pour chaque information qui la conserve, dans quel format, avec quels droits et comment la relire dans le chemin alternatif.

L’exploitation complète la carte. Qui possède les comptes, qui maintient les versions, qui répond à une panne et qui peut arrêter la dépense ? Une configuration dans la mémoire d’une seule personne est une dépendance, même si tous ses composants sont ouverts. Réduire la dépendance à un fournisseur en créant une dépendance à une seule personne ne donne pas une continuité satisfaisante.

Notre fiche attribue donc une décision à chaque couche : conserver, remplacer maintenant, préparer une alternative ou accepter la dépendance avec une date de revue. Cette précision évite deux extrêmes inutiles : déclarer tout autonome parce que les poids sont téléchargeables, ou considérer qu’aucune amélioration n’est possible tant que chaque composant matériel ne peut pas être produit localement.

### Sources

- [Kiro Crew — Apps](https://kiro.dev/docs/crew/apps/) — Documentation consultée le 3 décembre 2026. Une app peut rassembler UI, backend, outils et assets ; installation et activation sont distinctes.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 03 — Tester le remplacement derrière une interface explicite

Les deux adaptateurs du laboratoire respectent une même forme de réponse. Le test doit aussi vérifier le sens des sorties, les erreurs, les capacités et les destinations autorisées. La portabilité syntaxique ne suffit pas à valider l’usage.

### Narration

Nous allons commencer par déplacer une seule frontière : la destination derrière le service de génération. Le client conserve la même forme de demande, avec son projet et l’identifiant du cas. L’adaptateur traduit cette demande pour sa destination. La réponse garde un état, un résultat et une révision. Ce contrat commun réduit les changements nécessaires dans la surface.

Le laboratoire exécute les dix mêmes cas avec A puis avec B. Les deux chemins retournent une opération terminée dans la forme attendue. Cette première propriété est utile : le client peut lire les réponses et retrouver l’état. Mais elle ne dit pas encore si les deux résultats servent le même travail. Nous comparons donc aussi le contenu à la référence de chaque cas.

Sur un vrai service, la liste des fonctions à vérifier doit être explicite. Une génération de texte simple, une sortie structurée et un appel d’outil ne demandent pas le même comportement. Le streaming, les interruptions et les limites de longueur peuvent également changer l’expérience du client. L’adaptateur doit annoncer ou refuser les capacités nécessaires, au lieu de laisser une compatibilité partielle échouer plus loin dans le workflow.

Les erreurs font partie du remplacement. Comment le nouveau chemin indique-t-il une limite atteinte, une entrée refusée ou un service indisponible ? Que fait le client avec ces retours ? Si une ancienne erreur devient un texte ordinaire qui ressemble à une réponse, la surface peut annoncer un succès trompeur. Les tests doivent donc regarder la forme et l’état autant que les exemples de contenu réussis.

Les droits restent les mêmes pendant ce déplacement. Dans notre simulation, le projet privé ne peut utiliser que A. La présence d’un adaptateur B ne lui donne pas le droit d’y envoyer ses données. Le test de repli interdit vérifie un refus avant l’exécution. Ce refus est un résultat correct, même s’il empêche de produire immédiatement une synthèse.

Nous conservons enfin une façon de revenir au chemin précédent. La configuration choisit la destination sans réécrire les critères ni le code de domaine. Le retour doit lui aussi être testé et documenté. Un changement réversible sur le papier peut être difficile à annuler si la nouvelle route a modifié les données ou créé un format que l’ancien client ne comprend plus.

La preuve de portabilité devient ainsi une série de cas : même demande lisible, contenu accepté, erreurs comprises, droits conservés et retour possible. Une interface standard aide à établir cette preuve. Elle ne la remplace pas. Cette distinction permet de profiter des formats ouverts sans leur attribuer une équivalence de service qu’ils ne promettent pas.

### Sources

- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [LiteLLM — vLLM provider](https://docs.litellm.ai/docs/providers/vllm) — Documentation consultée le 3 décembre 2026. Passerelle vers un moteur auto-hébergé ; distincte du calcul du modèle.
- [LiteLLM — Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — Documentation consultée le 3 décembre 2026. Accès, quotas et budgets selon édition et configuration ; les clés du laboratoire sont des valeurs factices.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 04 — Ne pas confondre alternative disponible et alternative admise

A satisfait 10 cas sur 10 ; B en satisfait 8. Avec le seuil de 9 annoncé avant l’essai, B n’est pas admis pour le périmètre complet. On peut corriger, réduire le périmètre ou prévoir un mode dégradé explicite.

### Narration

Regardons le résultat détaillé. L’adaptateur A restitue les dix contenus attendus. B échoue sur les cas trois et huit, dont les réponses sont volontairement incomplètes. Le seuil de l’exercice a été fixé à neuf résultats acceptés sur dix. B n’est donc pas encore admis comme remplacement complet, même si l’intégration technique fonctionne et si toutes ses opérations se terminent.

Ce résultat n’oblige pas à abandonner l’alternative. Il oblige à choisir la suite honnêtement. Nous pouvons corriger les cas en échec, utiliser une autre configuration ou limiter B à un sous-ensemble dont les critères sont satisfaits. Cette réduction de périmètre doit être visible pour les utilisateurs. Elle ne peut pas être décidée après coup en oubliant les tâches que le chemin alternatif ne sait pas reprendre.

Un mode dégradé peut aussi être utile. Par exemple, conserver le rapport exact des versions et laisser la synthèse manuelle pendant l’indisponibilité. Notre application du cours trois cent cinq peut déjà produire ce rapport sans modèle. Nous continuons alors une partie du travail, en annonçant précisément la fonction suspendue. Cela vaut mieux qu’une synthèse automatique incorrecte annoncée comme équivalente.

Le poids des critères compte davantage qu’une moyenne isolée. Si les deux cas manqués portent les exigences essentielles de l’usage, huit sur dix est insuffisant même si le seuil avait été moins élevé. Le responsable doit voir les conséquences des erreurs et le contrôle humain prévu. Le jeu de tâches doit donc couvrir les situations qui déterminent réellement l’admission, pas seulement les plus faciles à automatiser.

Un vrai modèle ajoute de la variation. Nous répétons les essais nécessaires et conservons les versions, les paramètres et les résultats. Nous ne remplaçons pas un test d’usage par un classement général de modèles. Un moteur peut être très bon sur un benchmark public et moins adapté à notre format de documents, à nos outils ou au vocabulaire de l’équipe.

La personne de décision reçoit une conclusion directe : admis sur tel périmètre, non admis sur tel autre, avec les preuves et les conditions de réexamen. Cette formulation permet d’avancer sans prétendre avoir résolu toutes les dépendances. Elle donne aussi au fournisseur ou à l’équipe technique les cas concrets qui doivent être améliorés pour élargir le service.

Le registre garde cette décision près de la configuration. Si un modèle change de révision ou si le harness modifie sa manière d’appeler les outils, nous savons quels cas rejouer. L’admission n’est pas une médaille attachée définitivement à un produit. C’est une décision d’usage rattachée à un état connu de la chaîne et à des critères que l’on peut relire.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 05 — Définir le délai de reprise et la perte acceptable

RTO : Recovery Time Objective, délai de reprise visé. RPO : Recovery Point Objective, perte de données acceptable exprimée dans le temps. Le scénario fictif reprend en 18 min pour un objectif de 30, mais sa copie vieille de 5 min ne satisfait pas un objectif de perte nulle.

### Narration

Une alternative admise doit encore pouvoir être remise en service dans le délai utile. Deux objectifs nous aident à poser cette question. R T O signifie Recovery Time Objective : le délai de reprise que nous visons pour l’usage. R P O signifie Recovery Point Objective : le point de reprise acceptable, souvent exprimé par la durée de données que l’on pourrait perdre.

Prenons un scénario fictif. L’incident est placé à neuf heures. Le chemin de remplacement est déclaré utilisable à neuf heures dix-huit. Le délai de reprise du scénario est donc de dix-huit minutes. Avec un objectif de trente minutes, ce seul critère est satisfait dans le calcul. Nous n’avons pas provoqué ni chronométré une panne réelle pour obtenir ces horaires.

Regardons maintenant les données. La copie disponible date de huit heures cinquante-cinq. À neuf heures, cinq minutes de changements peuvent donc manquer dans ce scénario. Si l’usage exige une perte nulle, cet objectif n’est pas satisfait. Réussir le délai de reprise ne répare pas cette différence. Les deux objectifs doivent apparaître séparément dans le compte rendu.

Il faut préciser ce qui doit être repris. Les poids peuvent être retéléchargés, mais la configuration, les droits, les documents et les brouillons peuvent demander d’autres chemins. Le KV cache étudié au cours précédent est souvent régénérable ; cela peut ajouter un délai de remise en charge sans être une perte du document métier. Nous devons éviter de mélanger ces états de calcul avec les données qui font foi pour l’usage.

Le runbook est le guide d’actions qui permet à une autre personne de conduire la reprise. Il indique comment constater l’incident, décider le basculement, retrouver les données, vérifier le service et informer les utilisateurs. Chaque étape doit avoir un résultat observable. Une instruction disant redémarrer la plateforme ne suffit pas si personne ne sait quels composants ni quelles preuves examiner.

L’exercice réel doit tester la lecture des sauvegardes et l’accès du remplaçant, pas seulement la présence d’un fichier. Nous pouvons commencer dans un environnement isolé avec les données autorisées, puis élargir la portée. L’état final doit inclure une tâche représentative acceptée. Une route de santé verte ne démontre pas encore que les utilisateurs ont retrouvé le travail qu’ils devaient continuer.

Le laboratoire calcule seulement la chronologie et sépare les deux objectifs. Il marque la reprise complète comme non admise, puisque la perte potentielle dépasse l’objectif. Ce résultat prépare les bonnes questions pour le vrai test : quelle copie, quel périmètre, quels accès et quelle dernière tâche acceptée permettent de déclarer la continuité effectivement retrouvée ?

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 06 — Comparer la continuité et la charge d’exploitation

Le coût de l’alternative inclut les ressources, leur maintien prêt, les tests de reprise et le travail d’exploitation. Les valeurs d’exercice restent fictives. On compare le même périmètre de service et le même résultat accepté.

### Narration

Préparer un repli demande des moyens, même lorsqu’il est peu utilisé. Nous devons comparer le coût d’une capacité prête, celui d’une capacité à redémarrer et celui d’une dépendance acceptée. Cette comparaison ne se réduit pas au prix d’un million de tokens. Le service doit être disponible dans le délai retenu, avec les données et les personnes qui permettent de l’utiliser.

Une capacité toujours chaude peut réduire le délai de démarrage tout en consommant des ressources pendant l’attente. Une capacité arrêtée peut coûter moins dans certaines configurations, mais demander un chargement, une allocation ou une vérification avant usage. Nous devons vérifier ce qui peut réellement être obtenu au moment du besoin. Un quota théorique n’est pas une garantie de disponibilité immédiate sur tout matériel.

Nous ajoutons les coûts de préparation : installation, automatisation, maintenance, mises à jour et essais. Les tests d’admission doivent être rejoués quand les composants changent. Le relais d’exploitation prend aussi du temps. Si le choix ne fonctionne que lorsque la personne qui a créé la démonstration est présente, le coût de continuité a été sous-estimé, même si la facture de calcul paraît faible.

Pour comparer, nous reprenons l’unité résultat accepté étudiée au cours trois cent six. Le même périmètre de tâches doit être utilisé. Un chemin moins cher par réponse peut demander plus de reprises ou une revue plus longue. Nous conservons ces postes au lieu de faire apparaître la vérification humaine comme gratuite d’un côté et le support fournisseur comme coûteux de l’autre.

Le coût de sortie mérite également une ligne : exporter les données, adapter les clients, retester les outils et former les personnes. Il ne faut pas forcément réaliser toute cette sortie dès le pilote. Il faut savoir ce qui serait nécessaire et conserver les preuves que les éléments essentiels sont récupérables. Un format ouvert aide si nous savons effectivement l’extraire et le relire.

La décision peut rester hybride. Une entreprise peut garder un service spécialisé pour certaines tâches et exploiter un chemin plus ouvert pour d’autres. Elle peut aussi préparer un repli limité aux usages critiques. L’intérêt de cette répartition doit être démontré sur les tâches, les délais et les ressources disponibles, plutôt que déduit d’une préférence générale pour le cloud ou pour les serveurs internes.

Nous terminons cette comparaison par les incertitudes qui changeraient vraiment le choix. Si l’accès matériel reste le point bloquant, mesurons sa disponibilité. Si la qualité est insuffisante, travaillons sur les cas refusés. Si l’exploitation ne peut être assurée, réduisons le périmètre ou cherchons un partenaire adapté. Une bonne décision identifie l’observation suivante qui vaut l’effort d’être obtenue.

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 07 — Conserver une décision courte, avec ses conditions

L’architecture decision record nomme le besoin, l’option retenue, les alternatives, les preuves, les limites et la date de revue. Le propriétaire du service et la personne qui peut déclencher ou arrêter le repli sont identifiés.

### Narration

Une décision utile doit pouvoir être relue plusieurs semaines plus tard. Nous la conservons donc dans un document court, souvent appelé architecture decision record. Il nomme le besoin, les options examinées, le choix, ses raisons et ses limites. Ce document n’est pas une nouvelle présentation générale du marché ; il explique pourquoi une configuration est retenue pour un usage donné à une date donnée.

Dans notre exemple, la décision peut être de conserver A pour la synthèse complète, de préparer B sur un périmètre à corriger et de garder le rapport exact sans génération comme mode dégradé immédiat. Les résultats dix sur dix et huit sur dix sont joints avec les cas détaillés. Le choix reste compréhensible sans attribuer une qualité générale à toutes les offres qui pourraient se trouver derrière ces lettres.

Le document précise les conditions d’emploi. Quels utilisateurs peuvent appeler la route ? Quels documents sont autorisés ? Qui examine le brouillon ? Quelle configuration et quelle révision ont été qualifiées ? Si ces conditions changent, l’équipe sait que la décision doit être réexaminée. Nous évitons de réutiliser un résultat limité comme justification d’un déploiement beaucoup plus large.

Le responsable du service est nommé, ainsi que la personne qui peut autoriser le repli ou arrêter les ressources. Le guide explique comment la joindre et où trouver les accès nécessaires selon les procédures de l’entreprise. Les secrets ne sont pas copiés dans la note de décision. Leur gestion doit rester compatible avec un relais réel et avec la révocation d’un accès devenu inutile.

La date de revue n’impose pas de tout recommencer périodiquement. Elle demande de vérifier si les hypothèses importantes ont changé. Une nouvelle révision du moteur, une évolution des outils ou un changement du périmètre de données peut justifier un nouveau test ciblé. Nous gardons une relation entre le changement observé et les cas à rejouer, au lieu de lancer une évaluation générale sans question précise.

Les conditions d’arrêt sont également écrites. Une erreur critique répétée, un dépassement de budget ou une destination devenue non autorisée peuvent suspendre un usage selon la règle retenue. La personne de relais doit savoir quelle fonction reste disponible et quelle information transmettre. L’arrêt fait partie du service, comme le démarrage et le chemin normal.

Cette gouvernance peut rester légère : une note lisible, des liens vers les preuves et un runbook à jour. Elle devient plus exigeante avec les responsabilités du service. L’objectif n’est pas de produire un document que personne ne lit, mais d’éviter que le prochain changement dépende d’une longue conversation ou du souvenir d’une seule personne.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 08 — Faire reprendre l’exercice par une autre personne

Le dossier contient le contrat, les scripts, les résultats et un runbook à remplir. L’exercice final demande de proposer un périmètre de repli, rejouer les preuves et expliquer ce qui n’est pas encore admis.

### Narration

Nous pouvons maintenant transmettre le travail. Le paquet conserve les scripts de service, les critères, les résultats des deux adaptateurs et la chronologie de reprise. Une autre personne peut exécuter les simulations sans obtenir de clé payante ni louer un GPU. Elle doit pouvoir expliquer ce que ces sorties démontrent et quelles parties restent à tester sur une vraie infrastructure.

Le premier exercice consiste à proposer une décision à partir des cas existants. B termine toutes les opérations mais manque deux contenus attendus. Le scénario de reprise tient l’objectif de temps mais pas celui de perte nulle. Il faut donc distinguer au moins trois conclusions : raccordement technique réussi, admission du contenu insuffisante et conservation des données encore incompatible avec l’objectif. Une seule case succès masquerait ces différences.

Le deuxième exercice modifie un besoin. Le destinataire accepte-t-il le rapport exact sans synthèse pendant une interruption ? Quel délai peut-il tolérer ? Quelles données doivent être conservées sans perte ? Vous adaptez la note et les critères avant de refaire les calculs. Le but est de montrer qu’un changement de décision découle d’un changement explicite de besoin ou de preuve, pas d’un vocabulaire plus rassurant.

Le troisième exercice prépare le pilote réel avec une personne de relais. Elle retrouve la configuration sans secrets, l’environnement autorisé, les données et les commandes. Elle conduit une petite tâche représentative puis suit l’arrêt prévu. Le compte rendu sépare ce qu’elle a effectivement réalisé, ce qu’elle a seulement lu et les accès qui manquent encore. Ce passage révèle souvent des dépendances pratiques que le schéma initial ne montrait pas.

Les sujets de marché et de risque gardent leur place dans les niveaux suivants. Les offres, les prix et les rapports de force évoluent ; la méthode de repli doit pouvoir accueillir ces changements sans tout réécrire. Nous ne déduisons pas de nos simulations une prévision sur un pays ou un fournisseur. Nous préparons les preuves techniques et les responsabilités dont une décision stratégique aura besoin.

Pour conclure la série trois cents, regardez le chemin parcouru : une intention devenue critères, une modification testée, des sources vérifiables, un bot borné, une application portable et un service qualifiable. Le cache puis le repli ont ajouté des choix mesurables. Chaque étape peut être reprise séparément grâce aux fichiers et aux prérequis, sans répéter toutes les bases à chaque niveau.

La bonne sortie de cette formation est une décision que vous pouvez défendre et faire évoluer : voici le travail que nous savons continuer, voici le chemin essayé, voici les droits et les critères conservés, et voici ce qui reste à qualifier. Cette phrase est plus utile qu’une promesse d’autonomie totale. Elle donne le point de départ du prochain essai et une responsabilité claire pour sa suite.

### Sources

- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## Exercices facultatifs

### B répond dans le bon format mais échoue aux critères de contenu du périmètre. Que peut-on affirmer ?

Le raccordement fonctionne ; l’admission de l’usage reste insuffisante.

Il faut garder ces deux résultats séparés.

### Reprise en 18 min pour un objectif de 30 ; copie vieille de 5 min pour un objectif de perte nulle. Quel bilan ?

Objectif de délai satisfait dans le scénario, objectif de perte non satisfait.

Les deux objectifs ne se remplacent pas.

### Les poids sont accessibles. Quelle dépendance peut encore bloquer la reprise ?

Le moteur, le matériel, les données, les accès ou le relais d’exploitation.

La carte doit conserver ces couches et leurs responsables.

### La synthèse est indisponible mais le rapport exact reste utilisable. Quand est-ce un mode dégradé valable ?

Quand ce périmètre réduit est annoncé, accepté et vérifié pour le besoin.

Le service peut continuer une partie utile du travail.

## Glossaire

- **Réversibilité** : Capacité à déplacer ou remplacer un chemin de service avec ses données et ses contraintes.
- **RTO** : Recovery Time Objective : délai de reprise visé pour l’usage.
- **RPO** : Recovery Point Objective : point de reprise acceptable ; perte possible souvent exprimée dans le temps.
- **Runbook** : Guide des actions et vérifications permettant à une personne de conduire une opération.
- **Architecture decision record** : Note qui conserve le choix d’architecture, ses preuves, ses limites et ses conditions de révision.
- **Mode dégradé** : Périmètre de service réduit, annoncé et acceptable pendant une situation définie.

## Registre des sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [vLLM — OpenAI-compatible server](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 3 décembre 2026. Interface de service ; compatibilité d’API partielle, pas identité de modèles ou de comportement.
- [Kiro Crew — Apps](https://kiro.dev/docs/crew/apps/) — Documentation consultée le 3 décembre 2026. Une app peut rassembler UI, backend, outils et assets ; installation et activation sont distinctes.
- [LiteLLM — vLLM provider](https://docs.litellm.ai/docs/providers/vllm) — Documentation consultée le 3 décembre 2026. Passerelle vers un moteur auto-hébergé ; distincte du calcul du modèle.
- [LiteLLM — Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — Documentation consultée le 3 décembre 2026. Accès, quotas et budgets selon édition et configuration ; les clés du laboratoire sont des valeurs factices.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
