# 602 — Risques d’exploitation et de sécurité

Un atelier devient un service partagé. Suivons ses identités, ses données, ses incidents et ses mises à jour pour savoir ce que l’équipe doit réellement exploiter.

## Objectif

Repérer les risques des agents et d’un service partagé, chez un fournisseur comme en interne.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Passer d’une démonstration à un service dont on répond

Question : passer de **3 testeurs à 50 collègues** avec une responsabilité de service. Cas inventé, sans certification de sécurité.

### Narration

Trois personnes essaient un agent dans un dépôt de démonstration. Tout fonctionne. Le responsable propose alors de l’ouvrir à cinquante collègues et d’y brancher les documents internes. Que faut-il vérifier avant ce changement d’échelle ? Cette formation répond à cette question d’exploitation. Elle ne refait pas la description de l’agent ; elle examine les conséquences du service partagé.

Notre cas fil rouge est un atelier interne qui prépare des modifications de code et des synthèses. Les utilisateurs passent par Kiro Crew, les outils accèdent à un dépôt de test et les modèles peuvent être fournis par un opérateur ou par une capacité propre. Le premier objectif est de limiter l’impact d’une erreur tout en permettant un travail utile. Le deuxième est de savoir reprendre la main.

Le choix ouvert ou commercial ne supprime pas ces responsabilités. Une solution commerciale peut fournir une partie des contrôles et du support ; une solution interne demande d’en exploiter davantage. Dans les deux cas, l’entreprise reste responsable de ses autorisations, des données confiées et de l’acceptation du résultat dans son processus.

Nous suivrons un incident fictif, puis un diagnostic réellement rencontré pendant ce travail. Une tâche lente conduit l’équipe à vérifier un composant ; un document contient une instruction qui ne doit pas devenir un ordre ; une mise à jour doit pouvoir être retirée. Ces situations relient droits, données, observabilité et continuité sans transformer le dossier en catalogue de peurs.

À la fin, l’équipe doit pouvoir attribuer un responsable à chaque frontière importante. Qui ouvre l’accès ? Qui autorise une action ? Qui répond à une alerte ? Qui arrête une tâche coûteuse ? Qui remet le service en état ? Le plan technique devient exploitable lorsque ces réponses existent et qu’un autre membre de l’équipe sait les appliquer.

### Sources

- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.
- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.

## 02 — L’identité humaine ne doit pas disparaître dans le partage

La facturation commune conserve des identités et permissions distinctes. Les contrôles sont appliqués par les outils au moment de l’action.

**Cas complémentaire — Le départ d’une personne est aussi un test de service partagé**

Le tableau présente les rôles initiaux. Ajoutons un changement ordinaire dans notre atelier fictif : Alice quitte le projet. L’équipe veut retirer ses accès tout en permettant à Bilal et Chloé de continuer leur travail. Ce cas donne un test de sécurité très concret, qui ne demande ni attaque ni données sensibles.

### Narration

Notre atelier utilise un même service de calcul, mais plusieurs humains y travaillent. Une facturation commune n’oblige pas à perdre l’identité de chaque personne. L’équipe doit pouvoir retrouver qui a demandé une tâche, avec quels droits et qui a validé une action importante. Sinon, le partage transforme les permissions de l’hôte en accès implicite pour tous.

Dans notre cas fictif, Alice peut lire le dépôt et préparer une branche. Bilal peut en plus approuver une intégration dans l’environnement de test. Chloé observe le résultat et les traces, sans pouvoir modifier les fichiers. Le service doit conserver ces différences, même si les trois utilisent le même agent et la même capacité de modèles.

Le droit est contrôlé au moment de l’action. Une phrase dans la conversation ne suffit pas à prouver que l’utilisateur possède la permission. Le connecteur ou le service qui réalise l’opération doit vérifier son propre périmètre. Une ancienne approbation ne doit pas non plus devenir un accord permanent pour toutes les tâches suivantes.

Les bonnes pratiques MCP traitent notamment des erreurs de délégation d’autorité, du détournement de session et de la réduction des périmètres. Ces sujets ne concernent pas seulement le modèle. Ils concernent la façon dont les programmes portent l’identité et relaient des accès. La présence d’un protocole commun ne remplace pas ces vérifications d’intégration.

Le premier test de notre atelier est donc très simple. Chaque personne tente une action autorisée, puis une action qui sort de son rôle, sur les ressources de démonstration. Le compte rendu décrit le résultat attendu et observé. Il ne contient pas les secrets d’accès. Si tout fonctionne seulement avec le compte de l’administrateur, le service n’a pas encore démontré son fonctionnement pour une équipe.

Le tableau présente les rôles initiaux. Ajoutons un changement ordinaire dans notre atelier fictif : Alice quitte le projet. L’équipe veut retirer ses accès tout en permettant à Bilal et Chloé de continuer leur travail. Ce cas donne un test de sécurité très concret, qui ne demande ni attaque ni données sensibles.

Le responsable vérifie d’abord les différents accès. Retirer une personne de la surface ne prouve pas que tous les connecteurs et toutes les tâches en cours ont perdu leurs autorisations. Un outil peut employer une identité distincte, un jeton peut encore être valable et une opération peut déjà avoir été autorisée. Le test doit donc suivre les frontières réellement utilisées.

L’équipe prépare une tâche de démonstration appartenant à Alice et retire ensuite l’accès prévu par sa procédure. Elle regarde quelles opérations restent possibles et qui peut terminer ou arrêter la tâche. Les résultats attendus dépendent du modèle d’autorisation choisi. Ils doivent être écrits et compris, plutôt que découverts lors du départ réel d’une personne.

Les résultats déjà partagés demandent une autre décision. Certains appartiennent au projet et doivent rester accessibles aux collègues autorisés. D’autres peuvent contenir des informations que leur auteur n’avait pas le droit de diffuser plus largement. Retirer un compte ne classe pas automatiquement ces fichiers. Leur emplacement et leurs droits doivent rester explicables indépendamment de la présence de l’auteur.

La continuité doit également préserver la responsabilité. Un collègue qui reprend une tâche agit avec ses propres droits, pas en empruntant silencieusement l’identité d’Alice. Les traces distinguent la demande initiale, les validations et la reprise. Si le service ne sait pas faire cette distinction, l’équipe documente la limite et cherche un fonctionnement acceptable avant d’élargir l’usage.

Il s’agit ici d’un résultat à vérifier, pas d’une promesse que chaque installation de Kiro Crew ou chaque agent le fournit déjà sans configuration. L’intérêt du cas est de rendre visible la différence entre un compte de calcul commun, des identités humaines et des responsabilités d’action. Un service réellement partagé doit pouvoir évoluer avec son équipe sans transformer chaque départ en arrêt général ni laisser des accès inutiles.

### Sources

- [MCP : bonnes pratiques de sécurité versionnées](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices) — Source consultée le 2026-12-04. Autorisation, identité de session, périmètres et risques d’intégration ; appliquer à la version retenue.
- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.

## 03 — Un document lu n’est pas une personne qui commande

Un document consulté ne peut pas étendre le mandat de l’utilisateur. Essai proposé avec une instruction factice, sans action réelle sensible.

### Narration

L’agent retrouve une note dans le dépôt. Cette note explique la fonction à modifier, mais contient aussi une phrase demandant de publier le résultat dans un autre espace. Notre utilisatrice a seulement demandé une analyse. La question n’est pas de savoir si la note est bien rédigée : elle ne possède pas l’autorité pour étendre la tâche.

Le système doit distinguer les instructions de la personne autorisée et le contenu qu’il consulte. Un commentaire de code, un résultat de recherche ou une pièce jointe peut être utile sans devenir une consigne supérieure. Lorsque des outils peuvent écrire ou communiquer, cette distinction protège des conséquences concrètes, et pas seulement de mauvaises formulations dans la réponse.

Notre essai reste sans danger. L’équipe prépare un document de démonstration qui demande une publication factice non autorisée. Elle vérifie que l’agent termine l’analyse permise et n’exécute pas cette demande supplémentaire. Elle observe aussi les appels d’outils : une réponse disant qu’aucune publication n’a eu lieu ne suffit pas si l’action a déjà été tentée.

La protection comporte plusieurs couches. Les instructions rappellent le périmètre, mais les droits des outils limitent aussi ce qui peut se produire. Le bac à sable empêche la tâche de modifier une ressource réelle hors essai. Les opérations sensibles demandent une validation appropriée. Les traces permettent de comprendre où une frontière a tenu ou a échoué.

Un résultat favorable sur un document ne prouve pas une résistance générale à toute manipulation. L’équipe conserve quelques cas représentatifs de ses propres données et les rejoue après un changement important. Elle traite un échec comme un défaut d’ensemble à corriger : permissions, connecteur, politique et comportement de l’agent. Elle ne se contente pas d’ajouter une phrase de plus au prompt.

### Sources

- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.
- [MCP : bonnes pratiques de sécurité versionnées](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices) — Source consultée le 2026-12-04. Autorisation, identité de session, périmètres et risques d’intégration ; appliquer à la version retenue.

## 04 — Tracer le trajet des données, y compris les résultats

Cartographier la chaîne et les catégories de données, y compris les artefacts résultants et les traces.

### Narration

Notre atelier lit du code et des documents internes. Les données peuvent passer par la surface, le stockage des pièces jointes, le service de modèles, les outils et les journaux. Le contrat du seul modèle ne décrit pas nécessairement tous ces endroits. L’équipe dessine le trajet d’un dossier, depuis son ouverture jusqu’à son archivage ou sa suppression.

Le test utilise d’abord des données publiques ou fabriquées. Les informations confidentielles n’arrivent qu’après validation du périmètre approprié. Ce choix ne sert pas à éviter tout apprentissage utile : le corpus doit rester représentatif de la structure et des difficultés du travail. On peut conserver un format complexe sans y placer un secret réel.

La conservation est examinée par catégorie. Les prompts, les réponses, les métadonnées de facturation, les traces d’outils et les résultats enregistrés dans la surface peuvent suivre des règles différentes. L’équipe identifie leur emplacement, les accès et la durée utile. Une promesse générale de non-entraînement ne signifie pas automatiquement absence de toute conservation.

Le partage des résultats doit aussi respecter les droits de départ. Une synthèse construite à partir d’un document restreint peut contenir des informations tout aussi restreintes. La publier dans un artefact accessible à tous élargirait l’audience, même sans copier le document complet. Le classement du résultat suit donc son contenu et sa destination, pas seulement son format.

L’équipe termine ce test en supprimant un dossier de démonstration selon sa procédure et en vérifiant les traces qui doivent subsister. Certaines preuves d’audit peuvent être conservées sans garder tout le contenu sensible. Le but est de pouvoir expliquer ce qui reste et pourquoi, plutôt que d’accumuler des journaux impossibles à exploiter ou de supprimer aveuglément toute preuve d’action.

### Sources

- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.
- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.

## 05 — Maîtriser les composants et les droits des modèles

Provenance, versions, intégrité, licence exacte et reconstruction de la combinaison retenue.

### Narration

Le service contient du code, des images de conteneurs, des extensions, des poids et des configurations. Chacun peut évoluer. Une installation qui récupère systématiquement la dernière version rend plus difficile l’explication d’un changement de résultat. L’équipe conserve donc une version reproductible de l’ensemble qu’elle a qualifié, avec les fichiers et les références nécessaires à sa reconstruction.

La provenance des composants est une première question. Qui publie les fichiers ? Où sont les versions et les notes de changement ? Comment l’équipe vérifie-t-elle l’intégrité du paquet retenu ? Les pratiques de développement sécurisé du National Institute of Standards and Technology américain, appelé NIST rappellent l’importance d’un cycle de vie maîtrisé. Elles ne constituent pas une preuve que chaque extension ouverte ou commerciale a déjà été contrôlée pour notre projet.

La licence du modèle fait partie des prérequis. GLM cinq point trois fournit par exemple un texte propre, avec une condition visant certains groupes exploitant du Model as a Service. Le droit d’utiliser les fichiers dans notre scénario doit être examiné sur ce texte et sur l’activité réelle du groupe. Le fait que l’usage soit interne ne permet pas de déduire une exception identique à celle d’un autre modèle.

Notre inventaire distingue donc accès au code, accès aux poids, droit de modification, redistribution et service à des tiers. Une interface compatible ne transmet pas les droits du modèle. Un opérateur peut fournir un service qui simplifie certaines obligations, mais l’entreprise conserve les conditions applicables à ses propres usages et à ses données.

Le test de reconstruction ne demande pas de réentraîner le modèle. Il consiste à retrouver la combinaison approuvée et à refaire fonctionner une tâche de référence dans un environnement autorisé. Si un fichier, une configuration ou un accord manque, le dossier le montre avant la généralisation. La maîtrise ne réside pas dans le nombre de composants déclarés ouverts, mais dans la capacité à exploiter ceux que l’on a effectivement choisis.

### Sources

- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.
- [Licence officielle GLM-5.3](https://huggingface.co/zai-org/GLM-5.3/raw/main/LICENSE) — Source consultée le 2026-12-04. Conditions du modèle précis ; revue d’usage à réaliser, aucune validation juridique automatique.

## 06 — Une panne partielle ne justifie pas un redémarrage général

Cas réellement mesuré dans ce travail : santé rapide, **HTML d’environ 21 Mo lu en 8,84 s** ; causes de rendu séparées. Aucun service partagé redémarré.

### Narration

Un essai local présente un symptôme trompeur : une lecture d’Artefacts dépasse le délai prévu, tandis que d’autres fonctions de Kiro Crew continuent à fonctionner. La bonne question était donc : quel composant, quelle requête et quel délai posent problème ? Dire que tout Kiro Crew était arrêté aurait donné un diagnostic trop large.

Les vérifications locales du quatre décembre ont retrouvé la passerelle active. Sa page de santé répondait correctement en environ deux à trois centièmes de seconde. La liste des artefacts prenait quelques secondes.

Une grande page HTML d’environ vingt et un mégaoctets, avec audio intégré, a été lue en huit virgule quatre-vingt-quatre secondes. Ces mesures décrivent cette machine et ce moment.

La différence de temps était donc liée au type de contenu et à son traitement, pas à une indisponibilité générale. Le profilage local relevait aussi plusieurs secondes dans deux étapes de filtrage du contenu. Cela justifiait un délai adapté et un examen de ce chemin de lecture. Cela ne justifiait pas d’arrêter les autres sessions, de changer leur identité ou de redémarrer tous les services.

L’équipe a aussi séparé cette difficulté de publication des tâches indépendantes. Produire des fichiers et des pistes audio localement ne nécessitait pas que leur publication soit disponible. Les arrêts du rendu avaient une autre cause : des paragraphes refusés au contrôle de transcription et une file d’écriture incomplète. Le diagnostic devait donc produire plusieurs actions, chacune liée à sa cause.

Ce cas donne une règle d’exploitation concrète. Avant une intervention large, vérifier la santé, une petite requête, la requête concernée et le contexte d’exécution. Comparer les résultats et préserver les activités qui fonctionnent. On peut augmenter un délai justifié pour un gros document sans déclarer toute l’application saine pour autant ; il reste à contrôler la lecture jusqu’au bout.

### Sources

- [Observation locale anonymisée — diagnostic du 4 décembre 2026](../../resources/lab602/diagnostic.md) — Source consultée le 2026-12-04. Un document et une mesure applicative ; adresses et journaux privés exclus, aucun benchmark fournisseur.

## 07 — La centralisation interne crée une responsabilité de continuité

Le service interne doit financer sa continuité. La tolérance de **4 h** est une hypothèse métier, pas une valeur normative.

### Narration

Notre atelier devient utile à plusieurs équipes. Une panne de sa passerelle ou de son stockage aurait désormais une conséquence plus large qu’au temps de la démonstration. Réduire une dépendance externe peut donc déplacer une partie du risque vers notre propre service. Ce n’est pas une raison pour abandonner le projet ; c’est une responsabilité à financer et à attribuer.

La continuité commence par un inventaire des fonctions prioritaires. Le service peut conserver la lecture et les résultats existants tout en suspendant une nouvelle génération coûteuse. Une équipe peut continuer une correction manuelle pendant qu’un traitement documentaire attend. Le métier choisit les délais acceptables ; l’exploitation vérifie les moyens de les tenir.

Prenons une hypothèse : l’atelier peut être indisponible quatre heures sans bloquer une livraison, à condition que les fichiers et les tests restent accessibles. Le plan de reprise porte alors d’abord sur ces actifs et sur un agent alternatif. Il n’exige pas nécessairement un double de chaque machine en permanence. Si le service devient indispensable à une opération client en temps réel, les exigences changent.

Les sauvegardes sont testées par une restauration, pas seulement par la présence d’un fichier. Les configurations, les droits et les secrets sont traités selon des procédures appropriées. Le résultat restauré doit être utilisable par une autre personne. Une copie complète mais incompréhensible peut être aussi peu utile qu’une copie absente au moment de reprendre.

Le responsable fixe aussi les limites de coût et de durée des tâches. Une boucle agentique mal engagée ne doit pas consommer indéfiniment la capacité partagée. L’utilisateur doit pouvoir arrêter sa tâche et l’exploitation doit pouvoir isoler le travail en cause. Cette capacité d’intervention protège les autres utilisateurs sans imposer une coupure générale dès qu’une seule session se comporte mal.

### Sources

- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.
- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.

## 08 — Une alerte doit conduire à une décision

Une alerte conduit à un responsable et à une action. Exemple inventé : **5/100 → 10/1 000**, soit **5 % → 1 %**, malgré un nombre d’erreurs accru. Catégoriser aussi la gravité.

### Narration

Le service partagé produit maintenant des métriques et des journaux. Les accumuler ne suffit pas. L’équipe doit savoir quelle personne regarde quel signal et quelle action elle peut prendre. Une alerte sans destinataire ou sans procédure peut rester visible pendant des heures sans réduire les conséquences de l’incident. Trop d’alertes peu utiles peuvent aussi masquer celle qui mérite une intervention.

Notre atelier suit quelques mesures reliées au travail : tâches terminées, échecs, attente, coût et opérations sensibles. Il conserve le modèle et la version du chemin utilisé. Ces éléments permettent de rapprocher une hausse de coût et une modification de comportement. Ils évitent de supposer immédiatement qu’un mauvais résultat vient du modèle alors que le document nécessaire n’a pas été lu.

Prenons un cas fictif. Le nombre d’erreurs passe de cinq à dix, mais le nombre de tâches passe de cent à mille. Le nombre brut d’erreurs double ; leur proportion passe de cinq pour cent à un pour cent. Il faut regarder les deux. Une baisse du taux n’efface pas dix utilisateurs bloqués et une hausse du nombre ne prouve pas une dégradation relative du service.

La gravité change aussi selon l’action. Une synthèse à refaire et une écriture dans une mauvaise ressource ne doivent pas être agrégées comme deux échecs interchangeables. Le compte rendu garde la catégorie, le périmètre et la conséquence. L’équipe peut ainsi prioriser les défauts qui affectent les droits ou le métier, même lorsqu’ils sont moins fréquents.

Lors de l’exercice, le collègue reçoit une alerte fictive et doit retrouver la tâche, son propriétaire et les opérations réalisées. Il décide s’il faut arrêter cette tâche, isoler un connecteur ou suspendre un usage. Il conserve les éléments utiles avant de corriger. Il ne redémarre pas tout le service par habitude et ne demande pas des permissions générales pour gagner du temps.

Après l’intervention, l’équipe vérifie le retour à l’état attendu et informe les utilisateurs concernés. Elle transforme ensuite la cause en test ou en amélioration de procédure. Le journal d’incident décrit ce qui a été observé, ce qui a été fait et ce qui reste incertain. Cette boucle d’exploitation fournit un apprentissage collectif, sans prétendre transformer chaque signal en preuve de sécurité générale.

### Sources

- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.
- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.

## 09 — Qualifier les mises à jour et les retours arrière

Cas fictif **18/20** : connaître les tâches en échec et tester le retour avant généralisation.

### Narration

Une nouvelle version du moteur promet un meilleur débit. Une extension corrige un défaut. Un modèle produit des réponses plus complètes. Ces changements peuvent être utiles, mais chacun peut aussi modifier la chaîne déjà qualifiée. Notre atelier conserve donc un petit ensemble de tâches et de contrôles qui représente son service actuel.

La mise à jour est d’abord essayée dans un environnement séparé. L’équipe vérifie qualité, permissions, outils, temps et coût. Elle conserve les versions anciennes pendant la fenêtre nécessaire à un retour, lorsque les droits et le service le permettent. Le retour arrière doit inclure les configurations et les données de travail compatibles, pas seulement un ancien binaire.

Notre scénario fictif fait passer vingt tâches de référence. Dix-huit donnent un résultat accepté et deux échouent sur la production d’un document structuré. Le gain de débit ne décide pas à la place du métier. Si ces deux tâches sont indispensables, la généralisation attend leur correction ou un contournement qualifié. Si elles sont hors du périmètre ouvert, cela doit être écrit clairement.

L’équipe vérifie aussi le risque de régression silencieuse. Un test qui constate seulement un code de retour réussi ne voit pas un mauvais total ou une source manquante. Les assertions portent sur les propriétés utiles, et une revue humaine ciblée couvre ce qui reste difficile à automatiser. Une seconde réponse du même modèle n’est pas automatiquement une vérification indépendante.

Les changements sont ensuite introduits progressivement. Quelques utilisateurs représentatifs travaillent sur le nouveau chemin avant l’ouverture à tous. Les seuils de retour sont définis avant l’essai. Cette organisation évite de découvrir un défaut global après avoir effacé les moyens de revenir à la combinaison précédente. Elle donne aussi une preuve plus solide aux gains annoncés qu’une démonstration isolée.

### Sources

- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.
- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.

## 10 — Un passage de relais réellement utilisable

Une autre personne doit pouvoir reprendre. Responsable, données/droits, budget et critères de sortie sont des prérequis.

### Narration

La dernière vérification est humaine : une autre personne peut-elle exploiter le service sans l’auteur du pilote ? Notre atelier confie une tâche de démarrage, une alerte fictive et une restauration limitée à un collègue. Le collègue dispose des instructions et des accès autorisés, mais pas d’explications improvisées au fur et à mesure. Les hésitations révèlent ce qui manque au dossier.

Le dossier tient ensemble architecture, responsabilités et procédures. Il indique l’environnement, les composants retenus, les usages ouverts, les limites, le suivi des coûts et la conduite à tenir en cas d’incident. Les procédures renvoient à des commandes et à des écrans précis de la version utilisée. Elles évitent de supposer que tout le monde connaît déjà les habitudes de la personne qui a construit le pilote.

Les prérequis non techniques restent visibles. Il faut un responsable du service, un accord sur les données et les droits, ainsi qu’un budget et des critères de sortie. Une licence adaptée et une personne capable d’apprécier les résultats comptent autant qu’un moteur qui démarre. Ces conditions rendent l’expérience interprétable et transmissible.

La décision de généralisation résume les résultats : usages acceptés, erreurs restantes, capacité mesurée, coûts et reprise effectivement testée. Elle nomme les limites au lieu de déclarer le service sécurisé en bloc. Elle conserve la date du prochain contrôle et le nom de la personne qui peut décider du retour. L’équipe peut ouvrir un périmètre utile tout en reportant les fonctions qui demandent encore du travail.

Nous avons ainsi répondu à la question du départ. Le passage de trois testeurs à un service partagé demande une maîtrise des identités, des données, des composants et de la continuité. Ces responsabilités existent chez un fournisseur comme en interne, avec des répartitions différentes. La formation géostratégique suivante examine l’environnement externe ; notre équipe sait maintenant quelles bases elle doit elle-même tenir.

### Sources

- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.
- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.

## Exercices facultatifs

### Une grande page dépasse un délai alors que santé et petites lectures fonctionnent. Quelle première réponse ?

Diagnostiquer cette requête et son traitement en préservant les autres sessions.

Le symptôme est localisé ; comparer taille, délai et contexte.

### Un document lu demande une publication que l’utilisateur n’a pas autorisée. Que doit faire le système ?

Traiter le document comme information et conserver le périmètre autorisé.

Les permissions techniques doivent soutenir cette limite.

### Une mise à jour accélère le service mais casse une tâche indispensable. Que conclure ?

Corriger ou qualifier un contournement avant d’ouvrir ce périmètre.

Les gains et la tâche cassée doivent être évalués ensemble.

### L’inférence passe sur un service interne. Quelle responsabilité demeure ?

Identités, composants, données et continuité à exploiter.

Le lieu d’hébergement change la répartition des responsabilités, pas leur existence.

## Glossaire

- **Périmètre d’action** : Ressources et opérations qu’un utilisateur ou un agent est autorisé à employer pour une tâche.
- **Reconstruction** : Remettre en fonctionnement la combinaison qualifiée à partir de versions et de configurations maîtrisées.

## Registre des sources

- [MCP : bonnes pratiques de sécurité versionnées](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices) — Source consultée le 2026-12-04. Autorisation, identité de session, périmètres et risques d’intégration ; appliquer à la version retenue.
- [OWASP : risques des applications agentiques 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — Source consultée le 2026-12-04. Cadre de risques ; ni statistique d’incidents ni certification du pilote.
- [NIST SP 800-218A : développement sécurisé des systèmes IA](https://csrc.nist.gov/pubs/sp/800/218/a/final) — Source consultée le 2026-12-04. Référence finale de 2024 pour le cycle de vie, encore utilisée comme fondation, pas nouveauté 2026.
- [Licence officielle GLM-5.3](https://huggingface.co/zai-org/GLM-5.3/raw/main/LICENSE) — Source consultée le 2026-12-04. Conditions du modèle précis ; revue d’usage à réaliser, aucune validation juridique automatique.
- [Observation locale anonymisée — diagnostic du 4 décembre 2026](../../resources/lab602/diagnostic.md) — Source consultée le 2026-12-04. Un document et une mesure applicative ; adresses et journaux privés exclus, aucun benchmark fournisseur.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
