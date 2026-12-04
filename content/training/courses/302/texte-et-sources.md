# 302 — Tester, revoir et déboguer avec des agents

Le rapport de versions sert à construire des contrôles complémentaires : cas discriminants, propriétés, revue du diff et diagnostic d’une erreur.

## Objectif

Préparer des contrôles qui trouvent des erreurs différentes, diagnostiquer un écart et relier une correction aux preuves qui la soutiennent.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Deux tests verts peuvent laisser passer trois erreurs différentes

Le laboratoire compare quatre variantes préparées du sélecteur. Toutes passent deux cas simples : une publication seule et un brouillon seul.

Avec six cas discriminants, la variante correcte passe 6/6 ; garder la première occurrence passe 3/6 ; filtrer avant les doublons passe 5/6 ; inverser le tri passe 5/6. Ce sont des exécutions locales, pas un benchmark d’agents.

### Narration

L’agent livre un changement et ses tests passent. Une petite erreur subsiste pourtant. Pour la trouver, nous allons organiser des vérifications qui cherchent des défauts différents : exécuter des cas, relire le diff et essayer un contre-exemple.

Les fondations nous ont appris à exécuter des tests. La formation sur le SDD a relié ces tests aux critères de la feature. Nous allons maintenant examiner la qualité du filet de contrôle lui-même. La question est simple : quelles erreurs plausibles notre vérification laisserait-elle passer, même si tous ses voyants étaient verts ?

Nous reprenons le rapport de versions. Le besoin est déjà décidé : chaque identifiant conserve sa dernière occurrence, puis les états publiés sont sélectionnés et les identifiants sont triés. Le laboratoire prépare quatre variantes de cette sélection. Elles ne viennent pas de quatre modèles : elles sont écrites pour isoler des erreurs que nous pouvons comprendre et reproduire.

Le premier contrôle contient seulement deux cas. Une entrée publiée doit rester visible. Une entrée en brouillon doit être absente. La variante correcte réussit les deux. Mais une variante qui garde la première occurrence les réussit aussi. Une autre qui filtre trop tôt les brouillons les réussit également, tout comme une variante qui inverse l’ordre de tri.

Ces deux réussites sont réelles, mais leur portée est petite. Aucune entrée ne contient un doublon et aucun résultat ne contient deux identifiants à ordonner. Les tests n’ont donc pas encore posé les situations qui distinguent les quatre programmes. Ajouter un autre identifiant publié tout seul ne changerait pas cette faiblesse.

Nous complétons la grille avec six cas : publication, brouillon, remplacement, retrait, publication après brouillon et tri de deux identifiants distincts. La variante correcte passe les six. Garder la première occurrence n’en passe que trois. Filtrer avant de résoudre les occurrences en passe cinq, et le tri inversé en passe cinq. Les échecs apparaissent sur des règles différentes.

Ces nombres viennent de l’exécution du programme fourni. Ils ne mesurent ni un taux de bugs général ni l’efficacité d’un produit d’IA. Ils montrent pourquoi choisir les bons cas apporte plus d’information que multiplier des exemples qui suivent tous le même chemin. Nous allons ouvrir les cas qui font cette différence avant de parler de revue et de diagnostic.

Les erreurs préparées conservent volontairement beaucoup de comportement correct. C’est ce qui les rend instructives. Un programme qui échouerait immédiatement sur toute entrée serait facile à écarter. Une faute située dans un ordre de traitement ou dans un champ oublié demande un cas plus attentif. Le test doit aller jusqu’à cette décision au lieu de s’arrêter à une sortie simplement plausible.

Dans votre travail avec Kiro Crew, le même principe aide à formuler une demande de test utile. Au lieu de demander seulement davantage de tests, cherchez les décisions qui pourraient être mal interprétées. Demandez un cas pour chacune, puis vérifiez que le contrôle échouerait effectivement sur l’erreur visée. Nous garderons cette question tout au long du cours : quelle faute ce contrôle peut-il réellement révéler ?

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 02 — Tester les décisions, y compris les valeurs et les effets

Un test de doublon doit examiner la version et la source retenues. Un test de retrait doit placer un brouillon après une publication du même identifiant.

Le contrôle d’une sauvegarde vérifie aussi l’ancien fichier et les fichiers temporaires après une erreur.

### Narration

Un test discriminant met le programme devant un choix qui compte pour l’usage. Pour les doublons, deux entrées strictement identiques ne suffisent pas. Une implémentation qui garde la première ou la dernière produirait le même résultat. Nous changeons donc la version et la référence de la seconde occurrence pour rendre le choix observable.

Dans notre exemple, erre un passe de la version un point zéro à la version un point un. La référence passe elle aussi d’un premier document à sa révision. Le test compare l’entrée retenue entière, avec ses champs. Un contrôle limité au nombre de lignes ou au seul identifiant pourrait accepter une ancienne version avec la mauvaise source.

Pour le retrait, nous plaçons d’abord une publication puis un brouillon du même identifiant. Le résultat attendu est vide pour cet identifiant. C’est le cas qui expose le filtre anticipé. Nous testons aussi l’ordre inverse, brouillon puis publication, pour vérifier que nous n’avons pas remplacé une erreur par une règle qui exclurait tout identifiant ayant un jour été brouillon.

Pour le tri, il faut au moins deux identifiants distincts fournis dans un ordre contraire à celui attendu. Le test vérifie l’ordre final explicitement. Il ne faut pas transformer les deux listes en ensembles avant de comparer, car cette transformation supprimerait précisément l’information que le critère demande de contrôler.

La sauvegarde ajoute un autre type d’observation. Nous créons un ancien rapport dans un dossier temporaire, puis envoyons une entrée invalide. Nous attendons une erreur et nous relisons le fichier. Son contenu doit être conservé. Nous vérifions aussi qu’un fichier temporaire n’a pas été abandonné par ce chemin. Le test nettoie ensuite son dossier de démonstration.

Ces contrôles restent ciblés. Ils ne prouvent pas la résistance à une coupure d’alimentation, à toutes les écritures concurrentes ou à des contenus arbitraires. Ils vérifient les effets définis pour ce petit programme. Si un usage ajoute une autre situation importante, nous devons ajouter sa règle et le contrôle correspondant plutôt que donner à nos résultats une portée qu’ils n’ont pas.

Pour préparer votre propre grille, associez chaque test à une erreur plausible. Dernière occurrence mal comprise, ordre perdu, référence dépassée ou ancien fichier effacé sont quatre erreurs différentes. Cette liste se discute avec les personnes qui connaissent le besoin. L’agent peut aider à trouver des cas ; le sens du résultat attendu doit rester lisible dans le test lui-même.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Kiro — Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/) — Documentation consultée le 3 décembre 2026. Comportement observé, comportement attendu et comportement à préserver lors d’une correction.

## 03 — Les propriétés ajoutent des questions, pas une vérité automatique

Propriétés du cas : les entrées restent inchangées ; deux rendus des mêmes données donnent le même texte ; dupliquer la dernière occurrence identique ne change pas le résultat.

La permutation arbitraire des entrées n’est pas une propriété valide ici, car l’ordre des doublons porte une décision métier.

### Narration

Les exemples vérifient des situations précises. Une propriété exprime une relation qui doit rester vraie pour un ensemble d’entrées dans un périmètre défini. Elle peut aider à explorer davantage de cas, à condition de vérifier d’abord que la relation correspond réellement au besoin. Une propriété fausse peut condamner une implémentation correcte.

Notre sélection doit laisser les données d’entrée inchangées. Nous conservons une représentation des entrées avant l’appel, lançons la fonction puis comparons leur état. Le programme peut construire ses propres structures pour calculer le résultat. Ce que nous contrôlons est l’effet observable sur les données qui appartenaient à l’appelant.

Le rendu doit également être répétable. Avec les mêmes entrées et les mêmes règles, nous attendons le même texte. Une date courante ajoutée sans paramètre explicite rendrait cette comparaison instable. Si une date fait partie du besoin, nous pouvons la fournir dans l’entrée du test et décider de son format. La stabilité n’interdit pas toute date ; elle demande de maîtriser la dépendance qui la produit.

Une autre relation utile porte sur la dernière occurrence. Si nous ajoutons à la fin une copie strictement identique de la dernière entrée d’un identifiant, l’état final de cet identifiant ne change pas. Nous pouvons construire de petits jeux de données pour vérifier cette relation. Il faut conserver identiques tous les champs qui influencent le résultat, pas seulement la version.

Attention à une propriété tentante mais fausse : réordonner toute la liste ne devrait rien changer. C’est vrai pour certains traitements d’ensembles ; ce n’est pas vrai dans notre contrat de dernière occurrence. Échanger une publication et son brouillon change l’état final. Une suite de tests qui imposerait l’invariance sous toute permutation ferait donc modifier le programme dans le mauvais sens.

Cette limite explique pourquoi générer beaucoup de données ne suffit pas. Le mécanisme de génération et l’oracle, c’est-à-dire la règle qui décide si la sortie est correcte, doivent être examinés. Si l’oracle recopie exactement le même algorithme fautif que le programme testé, il peut confirmer la même erreur sur des milliers de cas.

La répétabilité du texte ne rend pas toute opération autour du programme idempotente. Réécrire le même contenu peut être sans conséquence dans notre fichier de test, alors qu’envoyer deux fois une notification produit deux messages. La propriété doit nommer l’opération et son effet. Nous retrouverons cette différence dans le cours sur les bots et les déclenchements récurrents.

Nous combinons donc de petites sorties attendues écrites à la main et des relations justifiées par le contrat. L’agent peut proposer une propriété, mais la revue doit demander pourquoi elle serait vraie, quels changements elle autorise et quel contre-exemple la ferait échouer. Ce travail donne un sens aux essais supplémentaires au lieu de confondre leur volume avec une garantie générale.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Kiro — Specs](https://kiro.dev/docs/specs/) — Documentation consultée le 3 décembre 2026. Repères actuels requirements, design et tasks ; distinguer fonctions du harness et surface Crew.

## 04 — La revue du diff pose des questions que les tests n’ont pas posées

Les tests et la revue apportent des preuves complémentaires. La revue examine notamment l’étendue du changement, les dépendances ajoutées, la gestion des erreurs et le lien avec les critères.

Une seconde réponse de modèle n’est pas automatiquement une validation indépendante. Les remarques doivent pointer vers des faits vérifiables.

### Narration

Les tests ont exercé les situations prévues. La revue du diff ouvre une autre question : qu’avons-nous réellement changé pour obtenir ce comportement ? Un agent peut ajouter une solution qui passe les tests tout en élargissant fortement le chantier, en introduisant une dépendance inutile ou en modifiant un fichier qui ne faisait pas partie de la tâche.

Nous commençons par l’étendue de la modification. Les fichiers touchés correspondent-ils à la sélection, au rendu, à la sauvegarde et à leurs tests ? Si un fichier de configuration globale a changé, nous cherchons la raison. Le nombre de lignes n’est pas un verdict en soi ; il sert à repérer les endroits où le changement mérite une explication.

Nous regardons ensuite les frontières. Le code commence-t-il à télécharger les références alors que le besoin demandait seulement de les afficher ? Ajoute-t-il un service de modèle pour un traitement déterministe ? Écrit-il le rapport avant d’avoir validé toutes les entrées ? Ces questions peuvent révéler un écart de périmètre même si les cas heureux restent verts.

La gestion des erreurs mérite une lecture précise. Une capture trop large d’exception peut transformer un document invalide en rapport vide présenté comme réussi. Une erreur masquée peut aussi empêcher l’utilisateur de corriger son entrée. Le contrôle doit distinguer aucune publication disponible et données impossibles à traiter, car ces deux situations appellent des actions différentes.

Nous pouvons demander une revue à un agent avec une mission ciblée : examiner la règle des doublons, les effets de fichier et les cas non couverts. Le retour utile cite l’endroit du code, décrit une situation qui poserait problème et propose un moyen de la vérifier. Une phrase comme semble robuste ou plusieurs agents sont d’accord donne beaucoup moins de prise à la décision.

Le deuxième agent peut partager le même modèle, le même contexte incomplet ou la même mauvaise hypothèse que le premier. Nous conservons donc des contrôles qui ne dépendent pas seulement de l’opinion d’un modèle : tests exécutables, comparaison du diff, validation des données et observation des fichiers. La diversité des moyens de contrôle compte davantage qu’un simple nombre de voix favorables.

Le relecteur garde enfin le droit de conclure qu’un point reste inconnu. Si le comportement concurrent n’a pas été testé, il ne devient pas validé parce que le rapport de revue l’a oublié. Nous relions chaque conclusion à son support et nous gardons les limites visibles. Cette discipline préparera un diagnostic plus rapide lorsqu’un vrai écart apparaîtra malgré les premiers contrôles.

### Sources

- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 05 — Avant de corriger, reproduire l’écart et trouver sa frontière

Le diagnostic conserve l’entrée, la version du code, la commande, le résultat observé et le résultat attendu.

Il cherche ensuite la frontière de l’erreur : lecture, validation, sélection, rendu ou sauvegarde. Une réponse finale d’agent ne remplace pas ces faits.

### Narration

Supposons maintenant qu’un rapport conserve une publication qui aurait dû disparaître. Le premier réflexe utile est de reproduire le cas dans un environnement contrôlé. Nous gardons le fichier d’entrée exact, la version du programme et la commande exécutée. Sinon, deux personnes peuvent parler de résultats différents tout en croyant tester le même problème.

Nous réduisons ensuite l’entrée au cas qui conserve l’écart. Une publication suivie d’un brouillon du même identifiant suffit à exposer notre variante fautive. Retirer les autres publications rend le résultat plus facile à suivre. Cette réduction conserve le mécanisme de l’erreur ; elle ne doit pas enlever précisément la condition qui la déclenche.

Puis nous séparons les frontières du programme. La lecture a-t-elle produit les deux objets attendus ? La validation les accepte-t-elle selon les états prévus ? La sélection conserve-t-elle encore la publication ? Le rendu ne fait-il qu’afficher ce qu’il reçoit ? En observant ces étapes, nous pouvons trouver le premier endroit où l’état diverge du résultat attendu.

Dans notre variante, la sélection est déjà incorrecte avant le rendu. Le filtre initial a supprimé le brouillon qui portait le retrait. Le diagnostic peut donc formuler une cause précise : la résolution des dernières occurrences ne voit pas tous les événements. Réécrire le composant d’affichage ou changer le message d’erreur ne traitera pas cette cause.

Une autre erreur pourrait apparaître à une autre frontière. Si la sélection est correcte mais que l’utilisateur ouvre un ancien fichier, il faut examiner la cible de sauvegarde et la référence rendue par l’application. Le même symptôme, rapport incorrect, ne désigne pas toujours la même cause. C’est pourquoi nous suivons les données au lieu d’attribuer trop tôt tout problème au modèle.

L’agent peut aider à proposer des hypothèses et des points d’observation. Nous lui demandons de conserver les faits qui les confirment ou les contredisent. L’objectif n’est pas d’obtenir une histoire convaincante après coup, mais une situation que l’équipe puisse rejouer et une cause qui explique effectivement la différence observée.

Une reproduction utile conserve aussi le résultat attendu avant de modifier le programme. Si nous décidons après chaque sortie que cette sortie était probablement correcte, nous perdons le point de comparaison. Le diagnostic peut conduire à revoir le besoin, mais cette décision doit être séparée du constat de ce que la version testée produit effectivement.

Une fois la cause isolée, nous préparons un test qui échoue sur cette version et exprime le comportement voulu. Le test doit rester lisible sans le diagnostic oral. Il devient la preuve de régression que nous voulons voir passer après la correction. Nous allons maintenant suivre cette correction sans élargir inutilement le changement à tout le programme.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Kiro — Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/) — Documentation consultée le 3 décembre 2026. Comportement observé, comportement attendu et comportement à préserver lors d’une correction.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.

## 06 — Vérifier le bug corrigé et les comportements à préserver

La correction résout les occurrences avant de filtrer. Le test de retrait passe ensuite, avec les cas déjà retenus.

Le paquet de correction doit montrer le changement, le contrôle du bug et les vérifications de non-régression pertinentes.

### Narration

Nous avons une cause et un test de retrait. La correction consiste à traiter toutes les occurrences pour construire l’état final, puis à filtrer cet état. Le changement suit la règle de la spec. Il n’exige pas de changer le format du rapport, le nom des identifiants ou la manière dont la personne lance le programme.

Nous lançons d’abord le cas qui échouait. Il doit maintenant exclure la publication retirée. Ce succès est nécessaire, mais il ne suffit pas. Une correction qui supprimerait tous les doublons pourrait réussir ce retrait et perdre les mises à jour publiées. Nous rejouons donc les situations qui partagent la décision modifiée.

Le remplacement d’une version publiée par une autre doit conserver la nouvelle. Un brouillon suivi d’une publication doit faire apparaître la publication finale. Deux identifiants distincts doivent rester présents dans le bon ordre. Les entrées invalides doivent toujours produire le traitement décidé. Ces contrôles suivent les relations de la modification, plutôt qu’une liste d’essais sans rapport avec elle.

Le laboratoire conserve une suite d’acceptation plus large, avec les cas de fichier, les champs manquants et l’absence de modification des entrées. Nous l’exécutons sur la version proposée. Les résultats restent associés à cette version. Si un ajustement ultérieur change le code après les tests, il faut vérifier à nouveau les contrôles que cet ajustement peut affecter.

Relisons aussi le diff final. L’agent a-t-il corrigé le code ou seulement modifié les attentes du test pour faire disparaître l’échec ? Un changement d’attendu peut être légitime si la décision métier a changé et a été relue. Sinon, il retire le signal qui révélait le problème. Le lien avec la spec nous aide à distinguer ces deux situations.

Nous vérifions les effets de sauvegarde dans un dossier temporaire. Une entrée correcte produit le rapport attendu ; une entrée invalide laisse l’ancien contenu en place. Ce contrôle ne dépend pas d’une phrase finale de l’agent. Il observe le programme et le fichier que l’utilisateur retrouvera réellement après l’exécution.

La taille de la correction suit la cause identifiée. Une réécriture complète peut parfois être nécessaire, mais elle introduit de nouvelles décisions à examiner. Pour notre erreur de filtre, déplacer la résolution des occurrences est plus facile à relier au cas qui échouait. Nous demandons une justification de l’étendue choisie, plutôt qu’une préférence automatique pour un diff petit ou grand.

La proposition de correction peut maintenant être transmise avec le cas reproduit, la cause, le diff et les contrôles passés. Nous conservons aussi ce qui n’a pas été vérifié. Cette proposition est plus utile qu’un simple bug fixé, car elle donne au relecteur les moyens d’évaluer la portée du changement et de reprendre le travail sans refaire toute l’enquête.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Kiro — Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/) — Documentation consultée le 3 décembre 2026. Comportement observé, comportement attendu et comportement à préserver lors d’une correction.

## 07 — Organiser les rôles pour éviter des erreurs communes

La production, la revue et l’acceptation sont des responsabilités distinctes. Elles peuvent utiliser des agents, mais doivent partager des critères stables et des preuves accessibles.

Les tests ne doivent pas dépendre de services externes inutiles au cas. Les opérations réelles ont besoin d’un cadre d’essai adapté.

### Narration

Une équipe peut répartir la réalisation, la revue et l’acceptation. Le rôle de réalisation propose le changement. Le rôle de revue cherche ses écarts et ses effets oubliés. Le rôle d’acceptation vérifie que le besoin et les conditions de passage sont satisfaits. Les outils peuvent aider chacun, sans rendre ces responsabilités interchangeables.

Pour que cette répartition soit utile, les personnes ou les agents doivent voir le même contrat et la même version. Un relecteur qui examine une ancienne spec peut demander de défaire une correction juste. Un testeur qui exécute un autre fichier peut annoncer un échec déjà corrigé. Nous gardons donc des références simples vers le diff, les entrées et les résultats concernés.

Nous évitons de donner au créateur du changement le pouvoir implicite de redéfinir seul toutes les attentes. L’agent peut proposer de corriger un test, mais il doit expliquer quel besoin justifie cette correction. Les cas qui expriment un comportement important méritent une relecture lorsque leur sens change, même si la nouvelle suite est entièrement verte.

La séparation des données de test aide également. Les petites fixtures du laboratoire restent locales et rejouables. Un test unitaire de sélection n’a pas besoin de télécharger un vrai document, de consommer un modèle ou de publier un message à l’équipe. Ces dépendances ajouteraient des variations qui compliqueraient le diagnostic sans mieux vérifier la règle du doublon.

Les tests d’intégration ont une autre mission : vérifier les frontières réelles que les petites fonctions ne couvrent pas. Une application qui sauvegarde dans un service distant aura besoin d’un environnement d’essai, de droits limités et d’un contrôle du résultat réellement créé. Remplacer ce test par une fonction simulée peut être utile pour développer, mais ne valide pas à lui seul le service distant.

Les journaux doivent aider au diagnostic tout en gardant les données appropriées à leur usage. Un identifiant de cas, une version et un état peuvent suffire là où recopier un document entier ajouterait de l’exposition. Ce choix se fait avec les contraintes de l’équipe. Le cours ne suppose pas que tout le contexte de travail doive être conservé dans chaque trace.

Une revue peut déboucher sur un essai supplémentaire au lieu d’un avis immédiat. Si une remarque décrit un cas plausible mais que personne ne l’a exécuté, nous le marquons comme hypothèse à vérifier. Une fois le cas rejoué, son résultat peut devenir un fait du dossier. Cette distinction évite de transformer une suggestion de modèle en bug confirmé ou en garantie de correction.

Nous disposons ainsi d’une organisation qui relie chaque contrôle à sa mission. Les agents peuvent accélérer l’écriture des tests et la recherche d’hypothèses, tandis que les fichiers et les observations donnent un support commun. Le but pratique est de rendre une correction plus facile à vérifier, à transmettre et à reprendre, même si le modèle ou la surface change entre deux étapes.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 08 — Pratiquer une revue qui peut réellement refuser le changement

Exercice facultatif : commencer par les deux tests faibles, choisir une variante puis ajouter le cas qui expose son erreur. Rédiger ensuite un diagnostic court et contrôler la correction.

Les résultats doivent distinguer tests préparés, tests exécutés et comportement encore non vérifié.

### Narration

Le laboratoire permet maintenant de pratiquer tout le raisonnement. Commencez par les deux cas simples et regardez les quatre variantes réussir. Choisissez ensuite une faute à rechercher : mauvaise occurrence, retrait ignoré ou ordre inversé. Avant de lire les six cas complets, proposez vous-même l’entrée et la sortie qui devraient distinguer cette variante.

Exécutez ensuite la comparaison fournie. Regardez quel cas échoue et quelles valeurs diffèrent. Si le nombre de lignes est correct mais la version fausse, le diagnostic doit le dire précisément. Si une ligne retirée reste présente, cherchez l’ordre des opérations. Le message utile nomme une observation et la règle concernée.

Pour poursuivre avec Kiro Crew, ouvrez une copie du projet et donnez à votre agent le cas reproduit, le comportement attendu et le périmètre de correction. Demandez un changement limité et les contrôles qui permettront de l’examiner. Vous n’avez pas besoin de lui imposer notre code ; une autre implémentation peut respecter le même contrat.

Pendant la revue, examinez aussi les tests modifiés. Le cas qui exposait le bug est-il toujours présent ? Son attendu a-t-il changé pour une raison décidée ? Les comportements voisins passent-ils encore ? La commande a-t-elle été réellement exécutée sur les fichiers proposés ? Ces questions doivent pouvoir recevoir une réponse fondée sur le dossier, même si vous n’avez pas suivi la session de l’agent.

Sans appel de modèle, vous pouvez suivre le même parcours sur les variantes préparées. C’est une manière de travailler le diagnostic et la lecture de preuves avant de dépenser du temps sur l’intégration d’un agent. Le laboratoire ne mesure pas votre niveau professionnel ; il donne une situation concrète dans laquelle justifier une acceptation ou un refus.

Conservez un petit compte rendu : le cas, l’écart observé, la cause, la correction et les contrôles restants. Quelques phrases précises suffisent. Évitez les conclusions générales comme tout est sécurisé ou plus aucun bug possible. Le résultat utile est plus limité et plus solide : ce comportement a été reproduit, corrigé et vérifié dans ce périmètre.

La formation suivante ouvre une autre source fréquente d’erreurs : les informations que l’agent utilise pour travailler. Un programme peut être bien exécuté à partir d’une mauvaise documentation. Nous suivrons donc les documents, leurs versions, leur recherche et leurs références jusqu’au contexte et au résultat final. Les mêmes exigences de preuve s’appliqueront alors aux connaissances, et plus seulement au code modifié.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.

## Exercices facultatifs

### Une erreur garde la première occurrence au lieu de la dernière. Quel cas l’expose le mieux ?

Même identifiant, version et source modifiées dans la dernière occurrence.

Le choix incorrect devient visible dans les champs retenus.

### Une propriété exige que toute permutation des entrées conserve le résultat. Le contrat utilise la dernière occurrence. Que faire ?

Rejeter cette propriété générale : l’ordre des doublons peut changer l’état final.

Il faut justifier la relation par le besoin avant de l’imposer.

### La sélection retourne déjà une publication retirée avant le rendu. Où chercher la première cause ?

Dans la résolution des états et le filtrage de la sélection.

Le premier état incorrect se trouve déjà dans cette étape.

### Un agent écrit : tests ajoutés. Quelle preuve manque pour dire qu’ils ont passé sur le changement proposé ?

La commande et son résultat sur la version concernée.

Il faut relier les tests réellement lancés aux fichiers examinés.

## Glossaire

- **Test discriminant** : Cas dont l’attendu permet de distinguer des implémentations qui font des choix différents.
- **Oracle** : Règle ou référence utilisée pour décider si une sortie de test est correcte.
- **Propriété** : Relation attendue pour une famille d’entrées, à justifier par le contrat.
- **Fixture** : Petit jeu de données et état initial préparés pour rejouer un test.
- **Régression** : Comportement auparavant attendu ou vérifié qui cesse de fonctionner après un changement.
- **Test d’intégration** : Contrôle d’une interaction réelle entre composants, au-delà d’une fonction isolée.

## Registre des sources

- [Kiro Crew — Sessions](https://kiro.dev/docs/crew/chat/sessions/) — Documentation consultée le 3 décembre 2026. Projet, session et contexte ; repères dans l’interface.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Google SRE — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — Référence de fond ; consultée le 3 décembre 2026. Périmètres de mesure, erreurs et distribution des délais.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Kiro — Specs](https://kiro.dev/docs/specs/) — Documentation consultée le 3 décembre 2026. Repères actuels requirements, design et tasks ; distinguer fonctions du harness et surface Crew.
- [Kiro — Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs/) — Documentation consultée le 3 décembre 2026. Comportement observé, comportement attendu et comportement à préserver lors d’une correction.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
