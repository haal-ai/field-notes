# 105 — Faire une petite modification et la vérifier

Nous appliquons le brief à la fonction de total : écrire les cas manquants, comprendre leurs échecs, examiner deux fausses corrections, puis vérifier le changement final.

## Objectif

Relier un besoin à une modification limitée, à un diff et à des résultats de tests.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Le laboratoire et ce qui a réellement été exécuté

Le laboratoire contient cinq états : départ, nouveaux tests, deux propositions incorrectes et correction finale.

Les tests Python ont été exécutés sur ces fichiers. Les variantes sont préparées pour le cours ; elles ne sont pas attribuées à un modèle particulier.

### Narration

Cette fois, nous allons changer le code. Notre fonction accepte une quantité négative alors que la règle des ventes l’interdit. Le but paraît minuscule. Pourtant, il faut préserver le reste du calcul, trouver le bon endroit et prouver que le changement fonctionne.

La demande est prête et nous savons suivre une session. Passons au changement lui-même. Nous voulons refuser une quantité négative tout en conservant zéro, le calcul ordinaire et les autres comportements du brief. Le laboratoire fournit les fichiers pour suivre chaque étape.

Nous partons d’un état initial. Il contient la fonction et quatre tests existants. Un deuxième dossier ajoute les deux cas négatifs sans modifier la fonction. Nous pourrons ainsi voir ce qui manque avant de regarder la correction. Les commandes et leurs sorties sont fournies avec les fichiers.

Deux propositions incorrectes montrent ensuite des erreurs faciles à manquer. L’une refuse aussi la quantité zéro. L’autre vérifie seulement le signe du total final. Les deux réussissent cinq tests sur six, mais pas les mêmes cas. Ce point sera important pour juger les résultats dans la 106.

La version corrigée applique la règle sur chaque ligne et réussit les six tests du laboratoire. Nous allons regarder pourquoi ce résultat est attendu, et pas seulement afficher une série de cases vertes. Il faut relier les cas, la condition ajoutée et le besoin.

Vous pouvez examiner les fichiers sans lancer d’agent, ou refaire le travail dans votre copie avec Kiro Crew. Les tests Python montrés ont réellement été exécutés pour préparer le cours. Les propositions de code sont des variantes de l’exercice, pas une comparaison entre fournisseurs de modèles.

Pour suivre, gardez trois éléments ouverts : le brief, la fonction et les tests. La bibliothèque standard Python suffit pour exécuter les commandes ; il n’y a pas de paquet supplémentaire à installer. Avant de modifier quoi que ce soit, relisons le code et son contrat d’entrée afin que chaque résultat ait un sens clair.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 02 — Comprendre le calcul avant de changer sa règle

`total_centimes` multiplie chaque prix par sa quantité, puis additionne les montants. Avec 1000 × 3 et 250 × 2, le résultat est 3500 centimes.

Le contrat du laboratoire fournit des prix en centimes et des quantités entières. Le changement demandé concerne le signe des quantités.

### Narration

La fonction initiale est courte. Elle parcourt les lignes, multiplie price_centimes par quantity et additionne les montants. Le nom total_centimes indique l’unité du résultat. Il faut conserver cette unité dans les tests comme dans l’explication.

Prenons les deux lignes ordinaires du laboratoire. Mille centimes multipliés par trois donnent trois mille centimes. Deux cent cinquante centimes multipliés par deux donnent cinq cents centimes. La somme fait trois mille cinq cents centimes, soit trente-cinq euros. Le programme travaille ici sur les entiers en centimes.

La fonction ne contrôle pas les quantités. Avec une ligne à mille centimes et une quantité de moins deux, la simple multiplication produit moins deux mille centimes. C’est le comportement actuel à comparer à la nouvelle règle. Nous ne devons pas le décrire comme déjà corrigé parce que le brief demande une erreur.

Le contrat d’entrée précise les limites de l’exercice. Les montants et les quantités ont déjà la forme prévue. Nous n’allons pas ajouter une conversion des chaînes, une règle sur les prix ou une nouvelle façon d’arrondir. Ces sujets peuvent être importants dans un vrai logiciel, mais ce serait un autre changement à définir et à tester.

Lire la fonction avant de la modifier permet aussi de vérifier son interface. Les appelants reçoivent un entier. Le nom et le type de résultat restent les mêmes dans notre correction. L’apparition d’une erreur pour une quantité négative est le changement de comportement explicitement demandé.

Nous avons maintenant un résultat ordinaire calculé et un cas négatif compris. Avant d’ajouter nos nouveaux tests, exécutons les contrôles déjà présents. Leur succès va nous apprendre quelque chose d’utile, mais il faudra lire ce succès avec le bon périmètre.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 03 — Quatre tests verts, et pourtant un besoin manquant

L’état initial réussit ses quatre tests : total ordinaire, commande vide, quantité zéro et entrée non modifiée.

Ce résultat valide ces cas. Aucun de ces quatre tests ne demande encore de refuser une quantité négative.

### Narration

Les tests existants sont notre premier point de comparaison. Dans le dossier initial, la commande de la bibliothèque standard lance quatre tests. Vous pouvez lire leurs noms, leurs données et ce qu’ils attendent avant d’examiner le résultat.

Le calcul ordinaire doit donner trois mille cinq cents centimes. La commande vide doit donner zéro. Une ligne avec une quantité de zéro est acceptée. Enfin, l’appel ne doit pas modifier la liste ou ses dictionnaires. Ces quatre attentes portent sur des comportements différents.

L’exécution initiale réussit les quatre tests. C’est un vrai résultat sur les fichiers fournis. Il indique que ces quatre contrôles ne trouvent pas d’écart dans cet état. Il ne dit pas que tous les comportements souhaités par l’entreprise ont été couverts.

Aucun test ne fournit encore une quantité négative en attendant ValueError. Le besoin nouveau n’a donc pas de contrôle correspondant. Nous pouvons avoir un résultat de cent pour cent sur l’ancienne suite et continuer à manquer la règle qui motive la modification.

Ce point compte lorsque vous travaillez avec un agent. Demander de garder les tests verts est utile, mais pas suffisant pour un changement de comportement. L’agent doit aussi relier le nouveau besoin à de nouveaux cas, ou expliquer quels tests existants le couvrent réellement. Une phrase comme tous les tests passent n’est lisible qu’avec la liste des tests concernés.

Gardons donc le résultat initial comme une référence. Après la modification, nous voudrons toujours préserver ces quatre cas. Nous allons maintenant ajouter les cas qui manquent. Ils devront d’abord montrer l’écart sur la fonction actuelle, sinon nous ne saurons pas s’ils contrôlent vraiment la nouvelle règle.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 04 — Écrire un test qui peut contredire le code actuel

Deux nouveaux cas attendent `ValueError` : une quantité négative seule et une quantité négative dont le montant est annulé par une autre ligne.

Le deuxième cas empêche de remplacer la validation des lignes par un simple contrôle du total final.

### Narration

Un nouveau test doit pouvoir montrer ce qui manque au comportement actuel. S’il réussit quelle que soit la réponse de la fonction, il n’aide pas à vérifier la règle. Nous devons choisir les données et le résultat attendu à partir du brief.

Le premier nouveau cas fournit une quantité de moins deux. Le test attend ValueError. En Python, la bibliothèque de test permet d’indiquer qu’une erreur doit être levée pendant l’appel. On ne compare donc pas seulement une valeur de retour ; on vérifie aussi la manière dont la fonction refuse l’entrée.

Le second nouveau cas contient deux lignes. La première a une quantité de un, la seconde une quantité de moins un, avec le même prix. Leurs montants s’annulent. Pourtant, la règle interdit la quantité négative de la seconde ligne. Le test doit donc attendre une erreur même si le total arithmétique ferait zéro.

Pourquoi garder ces deux cas ? Le premier détecte l’absence simple de contrôle. Le second distingue une vérification par ligne d’une vérification placée seulement sur le résultat final. Il donne une information supplémentaire sur la règle, au lieu de répéter le même exemple avec un autre prix.

Nous conservons les quatre tests existants. Le nouveau fichier en contient donc six. Nous n’avons pas remplacé un contrôle gênant pour faire disparaître un résultat rouge. Nous avons ajouté les cas qui correspondent au nouveau besoin, puis nous allons regarder ce qu’ils disent du code actuel.

Avant de lancer, relisez aussi le test lui-même. Les données représentent-elles bien le cas annoncé ? L’assertion contrôle-t-elle l’appel voulu ? Un test est du code qui peut être mal écrit. La suite va nous aider à vérifier qu’il échoue pour la bonne raison, puis qu’il réussit après une correction adaptée.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 05 — Comprendre l’échec avant de corriger

Dans `avec-tests`, les six tests sont exécutés sur le code initial. Quatre réussissent ; les deux cas négatifs échouent parce que `ValueError` n’est pas levée.

Ce résultat confirme l’écart recherché. Une erreur de syntaxe ou une commande introuvable serait un autre problème.

### Narration

Nous lançons maintenant les six tests sur la fonction encore inchangée. Le dossier avec-tests contient précisément cet état : les nouveaux contrôles sont présents, mais la règle n’a pas encore été ajoutée au code.

Le résultat est quatre réussites et deux échecs. Les quatre cas existants restent corrects. Les deux nouveaux cas attendent une erreur qui n’est pas levée. L’exécution fournie montre ce résultat sur le code du laboratoire, avec les noms des tests concernés.

La raison de l’échec est importante. Nous voulons voir que la fonction accepte encore les quantités interdites par le brief. Si le test échouait parce que le fichier ne s’importe pas ou parce que la commande est absente, nous n’aurions pas encore vérifié cet écart de comportement.

Un résultat rouge attendu est donc une étape utile. Il relie le nouveau test au problème à résoudre. Cela ne veut pas dire que tout test rouge est bon, ni qu’il faut le faire disparaître de n’importe quelle façon. Il faut comprendre ce qu’il contrôle et ce qui rendra sa réussite pertinente.

L’agent peut résumer ce résultat, mais le journal reste la référence pour les faits d’exécution. Le compte rendu devrait dire quels tests échouent et pourquoi, plutôt que de présenter un chiffre seul. Si le résultat ne correspond pas au cas prévu, revenez au test ou au code avant de poursuivre.

Nous sommes maintenant prêts à examiner une correction. Pour rendre la revue utile, nous allons d’abord regarder une proposition qui paraît proche du besoin mais qui va trop loin. Les anciens tests, conservés dans la suite, vont nous aider à voir cette erreur.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 06 — Une correction trop large : refuser aussi zéro

La proposition `quantity <= 0` refuse les valeurs négatives, mais aussi zéro. Elle réussit cinq tests sur six ; le cas zéro échoue.

Le besoin porte sur les quantités strictement négatives. La bonne condition doit conserver zéro.

### Narration

La première proposition ajoute un contrôle sur la quantité, mais elle utilise inférieur ou égal à zéro. Cette condition refuse bien une valeur négative. Elle semble donc traiter le problème, jusqu’au moment où l’on regarde ce qu’elle refuse en plus.

Le cas zéro révèle l’erreur. Le brief autorise explicitement une quantité égale à zéro. Avec la condition proposée, la fonction lève pourtant une erreur. La modification a donc élargi la règle sans que cela soit demandé.

Les autres cas peuvent réussir. Le calcul ordinaire, la commande vide et les données non modifiées restent corrects. Les quantités négatives provoquent une erreur. Au total, cette proposition réussit cinq tests sur six dans l’exécution fournie. Le score est élevé, mais le comportement demandé n’est pas respecté.

Il ne faut pas supprimer le test zéro pour obtenir une suite verte. Le test porte une attente du brief. Si la règle métier changeait réellement, il faudrait mettre à jour le besoin et les contrôles ensemble. Ici, c’est la proposition qui est trop large.

La correction du point précis consiste à utiliser strictement inférieur à zéro. Cela conserve la distinction entre zéro et les valeurs négatives. Une petite différence dans la condition change un comportement visible ; c’est exactement le type de détail que le diff et les cas limites doivent rendre facile à examiner.

Vous trouverez cette variante dans le dossier proposition-incorrecte. Son nom décrit son rôle dans le cours : une erreur préparée pour apprendre à relire. Nous ne l’attribuons pas à un modèle particulier. Elle montre pourquoi le résultat global des tests doit être lu avec le nom du cas qui échoue.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.

## 07 — Une autre erreur : contrôler seulement le total

La variante `proposition-total` calcule d’abord la somme, puis rejette un total négatif. Elle laisse passer une ligne négative si une autre ligne l’annule.

Elle réussit aussi cinq tests sur six, mais échoue sur un autre cas. Le score seul ne permet pas de choisir entre les variantes.

### Narration

La deuxième proposition prend un autre chemin. Elle calcule le total, puis lève une erreur si ce total est négatif. Cela peut sembler suffisant lorsque l’on regarde seulement une commande avec une seule ligne négative.

La commande qui s’annule montre la limite. Une ligne vaut mille centimes avec une quantité de un. Une autre a le même prix avec une quantité de moins un. La somme fait zéro. Le contrôle final n’y voit donc pas un total négatif, alors que la deuxième ligne viole la règle.

La règle porte sur chaque quantité, pas sur le signe de la somme. Il faut donc examiner la quantité de chaque ligne avant d’accepter cette entrée. Cette différence est dans le besoin lui-même ; elle ne se résout pas en choisissant une formulation plus convaincante pour le compte rendu.

Cette seconde proposition réussit elle aussi cinq tests sur six dans le laboratoire. Elle conserve le cas zéro, mais échoue sur le cas où les montants s’annulent. Le même nombre de réussites cache donc une erreur différente de la proposition précédente.

Le choix ne doit pas se réduire à prendre la variante dont le score est le plus élevé, puisqu’elles ont ici le même score et qu’aucune ne satisfait les six cas. Il faut regarder le contrôle manquant et la conséquence pour l’usage prévu. Nous retrouverons cette idée dans l’évaluation de la 106.

La correction attendue va donc vérifier la quantité pendant le parcours des lignes. Elle pourra ensuite ajouter le montant au total. Regardons cette version et relions chaque partie du code à une attente du brief, plutôt que de juger sa qualité uniquement à sa longueur.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.

## 08 — Relier le code final à la règle demandée

La version corrigée parcourt les lignes. Avant d’ajouter un montant, elle refuse une quantité strictement négative en levant `ValueError`.

Le calcul reste en centimes ; zéro reste accepté ; la liste et les dictionnaires d’entrée ne sont pas modifiés.

### Narration

La version corrigée garde un total initial à zéro, puis parcourt les lignes. Cette forme rend le contrôle de chaque quantité visible avant l’addition du montant. Nous pouvons suivre la règle sans avoir à interpréter une transformation plus large du programme.

Le contrôle examine la quantité de la ligne. Si elle est strictement négative, la fonction lève ValueError. L’appel s’arrête avec cette erreur au lieu de produire un total comme si l’entrée était acceptable. Le type d’erreur correspond au brief du laboratoire.

Pour une quantité égale à zéro, le contrôle ne déclenche pas d’erreur. Le montant de la ligne est alors nul et peut être ajouté au total. Nous préservons donc le cas qui faisait échouer la première proposition incorrecte.

Pour une quantité positive, le montant est calculé avec le prix en centimes et ajouté au total. La fonction renvoie ensuite l’entier obtenu. La commande vide ne parcourt aucune ligne et conserve son total initial à zéro. Ces comportements correspondent aux cas déjà présents dans les tests.

Le code lit les données sans modifier la liste ou ses dictionnaires. Ce point est important si l’appelant réutilise ensuite ces objets. Notre correction n’ajoute pas de nouvelle règle sur les prix et ne convertit pas les types. Elle reste dans le contrat d’entrée défini pour cet exercice.

Nous avons maintenant une explication du changement qui se relie au code. Il reste à exécuter la suite complète, puis à relire le diff. Comprendre pourquoi une version devrait fonctionner n’est pas la même chose qu’avoir obtenu les résultats de ses tests. Les deux éléments vont nous aider à décider si le changement est prêt pour la revue.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## 09 — Exécuter les six cas sur la version corrigée

Dans `corrige`, la commande de test exécute les six cas et ils réussissent tous.

Le résultat concerne cette version, ces données et ces assertions. Il faut encore lire le diff et traiter les limites du changement.

### Narration

Nous pouvons maintenant relancer les six cas sur la version corrigée. Le dossier corrige contient la fonction finale et le fichier de tests. La commande utilisée est la même que dans les autres étapes : Python lance la bibliothèque standard unittest et affiche les cas exécutés.

Les six tests réussissent dans le journal fourni. Le total ordinaire, la commande vide et le cas zéro sont conservés. Les deux cas négatifs provoquent l’erreur attendue. Le contrôle de non-modification de l’entrée réussit aussi.

Ce résultat répond aux six contrôles que nous avons préparés. Il ne faut pas le mélanger avec les quatre tests de départ : la liste des cas a changé. Il ne faut pas non plus présenter le temps très court de cette commande locale comme une mesure de vitesse d’un agent ou d’un service d’IA. Aucun appel de modèle n’est mesuré par cette durée de test.

Un journal de test doit rester lisible. Vérifiez le nombre de cas, les noms et l’état final. Une commande qui exécute zéro test ne fournirait pas la même information. Une erreur d’importation ne montrerait pas non plus les six comportements vérifiés ici.

Si vous refaites l’exercice avec un agent, demandez-lui de conserver ces éléments dans son compte rendu. Il peut aussi signaler les contrôles qu’il n’a pas exécutés. Cela permet à la personne qui reprend de savoir précisément ce qui est connu et ce qui reste à faire.

La version finale a donc une explication de code et des résultats exécutés cohérents avec le brief. Avant de garder le changement, nous allons encore lire le diff. Ce dernier contrôle peut révéler un changement non demandé. Nos six tests ne couvrent pas forcément tout.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 10 — Lire le diff avec une question précise

Le diff montre ce qui change. Pour cette tâche : un contrôle par ligne est ajouté, la condition reste strictement négative et les cas existants sont préservés.

Relire consiste à comparer ces changements au brief, pas seulement à vérifier que le fichier est plus long ou plus court.

### Narration

Le diff compare deux états du fichier. Il montre les lignes ajoutées et retirées. Son intérêt est de rendre la modification examinable sans obliger la personne qui relit à chercher les différences de mémoire.

La première question porte sur la règle ajoutée. Retrouve-t-on un contrôle de la quantité de chaque ligne ? La condition est-elle strictement négative ? Le type d’erreur correspond-il au besoin ? Ce sont les points qui expliquent pourquoi la modification répond aux cas nouveaux.

La deuxième question porte sur ce qui reste stable. Le nom de la fonction, son entrée et son résultat entier doivent être conservés. Le calcul ordinaire doit toujours multiplier les prix par les quantités. Le diff permet de voir si une autre règle a été modifiée en même temps.

Regardez aussi les tests. Les cas qui échouaient ont-ils été corrigés dans le code ou simplement retirés du fichier de test ? Une suite verte après suppression d’une assertion importante ne fournit pas la même preuve. Le nouveau besoin doit rester représenté dans les contrôles.

Une modification courte facilite souvent cette lecture, mais sa taille n’est pas une garantie. Une seule ligne peut avoir un effet large, comme remplacer strictement inférieur par inférieur ou égal. Inversement, quelques lignes supplémentaires peuvent rendre la règle plus claire à examiner. Il faut juger le lien avec le besoin.

Dans le laboratoire, le patch fourni compare la fonction initiale à la fonction finale. Vous pouvez le lire avec les résultats des tests. Si vous travaillez dans Kiro Crew, retrouvez les changements réels de votre copie plutôt que de vous fier uniquement à un bloc de code dans la réponse. Le but est de savoir exactement quel état sera conservé après la revue.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Git — git status](https://git-scm.com/docs/git-status) — Documentation consultée le 3 décembre 2026. Distinguer fichiers modifiés et état propre ; le cours n’exige aucun push.

## 11 — Terminer avec un compte rendu utilisable

Un compte rendu court suffit : règle ajoutée, fichiers touchés, six tests exécutés et limites restantes.

Il doit distinguer « prêt à relire » d’une publication ou d’un déploiement. Ces dernières actions ne font pas partie du laboratoire.

### Narration

Le travail de code est prêt à être examiné. Le compte rendu doit permettre de retrouver les informations importantes sans raconter toute la conversation. Il complète le diff et les journaux ; il ne les remplace pas.

Commencez par le comportement changé. La fonction refuse maintenant une quantité strictement négative avec ValueError. Zéro reste accepté. Cette phrase rappelle le besoin et le point précis qui distinguait notre correction des deux variantes incorrectes.

Indiquez les fichiers concernés et les contrôles exécutés. Dans votre copie de travail, les modifications peuvent porter sur la fonction et sur l’ajout des cas de test. La commande exécutée et le résultat de six tests réussis doivent être retrouvables. Si le résultat est différent, le compte rendu doit refléter cette différence.

Précisez les limites utiles. Le laboratoire ne définit pas une validation complète des types ou des prix. Il n’exécute pas toute une application de commerce. Il contrôle une petite fonction selon le contrat d’entrée fourni. Ces précisions expliquent ce que l’on sait ; elles ne doivent pas devenir une liste de réserves générales sans rapport avec le travail.

Enfin, dites où l’on en est dans le processus. Une modification prête à relire n’est pas encore une livraison. Aucun déploiement n’est demandé ici. Dans une équipe, la suite dépendra du workflow du projet et de la personne responsable de la revue.

Nous avons maintenant les éléments d’une petite tâche complète : demande, contexte, cas, changement et preuves. Il reste à savoir comment ce type de résultat se compare à un autre essai ou à une autre manière de travailler. C’est l’objet de la 106. Avant cela, vous pouvez refaire le laboratoire et vérifier que vous obtenez vous-même les états expliqués dans ce cours.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## 12 — Refaire l’exercice et expliquer la preuve

Refaites les commandes dans une copie, ou comparez les fichiers fournis. Le point essentiel est d’expliquer pourquoi les deux propositions à cinq sur six restent incorrectes.

La 106 utilisera ces résultats pour comparer qualité, effort et délai sans se laisser guider par un seul score.

### Narration

Pour refaire l’exercice, repartez de la copie initiale et du brief. Vous pouvez réaliser le changement avec un agent dans Kiro Crew, ou suivre les fichiers fournis pour vous concentrer sur la revue. Dans les deux cas, gardez les mêmes critères pour pouvoir comprendre les différences.

Commencez par les quatre tests existants. Regardez ce qu’ils couvrent et ce qu’ils ne couvrent pas encore. Ajoutez ensuite les deux cas négatifs et vérifiez qu’ils échouent sur la fonction initiale pour la raison attendue. Si vous n’obtenez pas cet état, examinez le dossier, la version des fichiers et la commande avant d’aller plus loin.

Examinez les deux propositions incorrectes. Dans la première, zéro est refusé. Dans la seconde, une quantité négative peut passer si les montants s’annulent. Chacune fait cinq réussites sur six, mais elles ne racontent pas la même chose sur le comportement. Vous devez pouvoir nommer l’erreur sans regarder seulement le pourcentage.

Passez ensuite à la version corrigée. Relancez les six tests, puis lisez le diff. Vérifiez la condition sur chaque ligne, le cas zéro et les parties qui restent stables. Préparez un compte rendu court qui distingue les fichiers, les commandes et les résultats effectivement obtenus dans votre copie.

Vous pouvez enfin essayer une autre petite règle, mais définissez-la avant de coder. Par exemple, une limite de quantité devrait préciser le seuil, les valeurs autorisées à la frontière et l’erreur attendue. Il ne suffit pas de demander de rendre le code plus robuste pour obtenir un résultat clair.

Nous avons terminé une première modification avec des preuves simples et accessibles. La prochaine leçon prendra un peu de recul : comment choisir entre deux essais, mesurer le temps réellement gagné et décider si le résultat répond au besoin d’une équipe ? Nous garderons les mêmes réflexes : des cas précis, des mesures bien définies et des conclusions à la taille des faits observés.

### Sources

- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## Exercices facultatifs

### La règle interdit seulement les quantités négatives. Quelle condition respecte le cas zéro ?

quantity < 0

Le contrôle strict conserve zéro et refuse les quantités négatives.

### Deux variantes font 5 tests réussis sur 6. Que faut-il regarder pour les comparer ?

Le nom et la conséquence du cas qui échoue.

Les deux scores peuvent cacher des erreurs différentes.

### Un nouveau test échoue parce que le fichier ne s’importe pas. A-t-on montré le défaut de quantité négative ?

Non, l’exécution n’a pas encore contrôlé le comportement prévu.

Il faut d’abord obtenir l’exécution du cas sur la fonction.

### Les six tests réussissent sur la correction. Quelle conclusion est justifiée ?

Les six cas fournis réussissent sur cette version.

La conclusion correspond au périmètre réellement exécuté.

## Glossaire

- **Test unitaire** : Petit contrôle exécuté sur une fonction ou une unité de code avec un résultat attendu.
- **Assertion** : Contrôle écrit dans le test : valeur attendue, erreur attendue ou autre propriété.
- **Régression** : Comportement utile qui cesse de fonctionner après un changement.
- **ValueError** : Erreur Python utilisée ici pour refuser une quantité interdite.
- **Diff** : Comparaison qui montre ce qui a été ajouté ou retiré.
- **Cas limite** : Exemple situé à une frontière de la règle, comme zéro pour une quantité négative.
- **Contrat d’entrée** : Forme et sens des données supposées reçues par la fonction.

## Registre des sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Git — git diff](https://git-scm.com/docs/git-diff) — Documentation consultée le 3 décembre 2026. Lire les changements et leur étendue ; les patches fournis sont calculés sur nos propres fichiers.
- [Git — git status](https://git-scm.com/docs/git-status) — Documentation consultée le 3 décembre 2026. Distinguer fichiers modifiés et état propre ; le cours n’exige aucun push.
- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [Laboratoire fourni — total de commande](../../resources/lab/brief.md) — Exécution locale du 3 décembre 2026 ; fichiers inclus dans le paquet hors connexion. Brief, code, tests et résultats réellement exécutés ; variantes de code préparées pour le cours, sans attribution à un modèle.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
