# 102 — Ce qu’un modèle fait avec le texte

Nous savons où la demande est traitée. Ouvrons maintenant la boîte du modèle : comment le contexte devient-il une réponse, et pourquoi cette réponse peut-elle varier ?

## Objectif

Distinguer ce qui vient des paramètres, du contexte et du choix des tokens.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Pourquoi une réponse plausible peut-elle être fausse ?

Le modèle produit une réponse à partir de ses paramètres et des informations reçues. Une phrase cohérente peut pourtant décrire un contrôle absent du code.

Nous reprenons la fonction de total : elle multiplie prix et quantités. Pour savoir si elle refuse une quantité négative, il faut examiner ce qu’elle fait réellement.

### Narration

La réponse vient d’apparaître. Elle affirme que notre fonction refuse les quantités négatives. Pourtant, le code ne contient pas ce contrôle. Comment le modèle a-t-il pu produire une phrase aussi convaincante ? Entrons dans le modèle pour suivre ce qui se passe.

Dans la formation précédente, nous avons suivi une question jusqu’aux machines. Nous allons maintenant ouvrir une seule boîte de ce trajet : le modèle. Notre question reste la même. La fonction de total accepte-t-elle une quantité négative ? Nous voulons comprendre comment une réponse peut être bien écrite tout en se trompant sur ce point.

Le code fait une chose précise. Il multiplie chaque prix par sa quantité, puis additionne les montants. Avec dix euros et une quantité de trois, on obtient trente euros. Avec une quantité de moins deux, cette même multiplication donne moins vingt euros. Aucun contrôle du signe n’apparaît dans l’extrait.

Le modèle peut pourtant proposer une explication familière : une fonction de commande valide les données avant de calculer. Cette phrase ressemble à ce qu’on attend souvent d’un logiciel. Mais décrire un comportement souhaitable ne prouve pas qu’il existe dans ce fichier. Nous devrons garder cette différence jusqu’au bout.

Trois éléments influencent la réponse. D’abord, les paramètres appris pendant l’entraînement. Ensuite, le contexte de la demande, notamment le bon extrait de code. Enfin, la manière de choisir les tokens de sortie. Changer l’un de ces éléments peut changer le résultat. Chaque élément agit à une étape différente.

Nous allons utiliser de petits tableaux pour rendre ces étapes visibles. Leurs identifiants, vecteurs et probabilités sont inventés pour expliquer. Ils ne décrivent pas les valeurs internes d’un modèle commercial. Nous pouvons ainsi refaire les calculs ensemble.

À la fin, vous saurez poser de meilleures questions : le modèle avait-il les bonnes informations ? Son format d’entrée était-il adapté ? La réponse s’est-elle arrêtée trop tôt ? Et surtout, quelle vérification permet de passer d’une proposition crédible à un résultat que l’on peut utiliser ?

### Sources

- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.

## 02 — Un identifiant ne compte pas les mots

Notre petit vocabulaire inventé associe `total` à 7 et l’espace à 4. Ainsi, `total total` devient **[7, 4, 7]**.

Il y a trois positions et deux identifiants différents. Le nombre 7 est une étiquette ; il ne signifie ni « sept mots » ni « importance sept ».

### Narration

La 101 a introduit les tokens. Regardons maintenant une confusion qui devient vite gênante : l’identifiant d’un token n’est pas sa place dans le texte et n’indique pas sa valeur mathématique. C’est une étiquette choisie dans le vocabulaire du tokenizer.

Notre petit vocabulaire associe le texte total à l’identifiant sept. Il associe un espace à l’identifiant quatre. Prenons l’entrée total, espace, total. Dans cet exemple précis, le tokenizer produit la suite sept, quatre, sept. Le dessin sépare les morceaux pour que l’espace reste visible.

Regardez les trois positions. La première et la troisième contiennent le même identifiant, mais elles ne sont pas le même endroit dans l’entrée. Supprimer la dernière sous prétexte qu’on a déjà vu le nombre sept détruirait une partie du texte. La répétition peut justement avoir une importance dans une phrase, une formule ou un morceau de code.

Les numéros du vocabulaire ne sont pas des quantités. L’identifiant sept ne représente pas sept mots et ne rend pas ce token plus important que l’identifiant quatre. Le modèle a besoin de l’ordre des occurrences pour traiter l’entrée. Nous avons donc trois objets : un morceau de texte, son identifiant et sa position dans la suite.

Un vrai tokenizer possède un vocabulaire beaucoup plus grand. Il peut découper un mot inhabituel en plusieurs morceaux, selon ses règles. Notre petit exemple n’explique pas comment tout ce vocabulaire a été construit ; il sert à lire correctement la sortie d’un tokenizer. Le découpage réel doit toujours être obtenu avec celui du modèle utilisé.

Cette précision aide aussi quand on prépare une demande. Le nombre de caractères ne suffit pas à prévoir exactement sa longueur en tokens. Deux langues ou deux types de code peuvent se découper différemment. Nous avons maintenant une suite d’identifiants. Il faut encore la transformer en nombres sur lesquels le modèle pourra calculer.

### Sources

- [Transformers — Tokenization algorithms](https://huggingface.co/docs/transformers/main/en/tokenizer_summary) — Documentation consultée le 3 décembre 2026. Vocabulaire et découpage en tokens ; nos petits vocabulaires sont inventés.

## 03 — Pourquoi remplacer chaque identifiant par un vecteur ?

Une table d’**embeddings** associe un identifiant à une liste de nombres, appelée vecteur. Dans le dessin, chaque vecteur a trois composantes inventées.

Les deux occurrences du token 7 sélectionnent d’abord la même ligne. Le traitement suivant tient aussi compte de leur position et du contexte.

### Narration

Un identifiant permet de retrouver une ligne dans une table. Cette ligne contient une liste de nombres utilisée par les calculs du modèle. On appelle cette liste un vecteur, et cette association un embedding.

Regardez la table de notre exemple. L’identifiant sept correspond à trois valeurs : zéro virgule deux, moins zéro virgule un et zéro virgule cinq. Nous avons choisi ces valeurs pour le dessin. L’identifiant quatre correspond à une autre ligne. Dans un vrai modèle, ces tables sont apprises et leurs vecteurs peuvent être beaucoup plus longs.

La première position sélectionne la ligne sept. La deuxième sélectionne la ligne quatre. La troisième sélectionne à nouveau la ligne sept. On obtient donc trois vecteurs, même si deux d’entre eux viennent de la même ligne. La longueur de l’entrée et la taille de chaque vecteur répondent à deux questions différentes.

Ne donnons pas un nom humain à chaque composante. La première valeur ne signifie pas automatiquement le prix, la deuxième la quantité et la troisième la vérité de la réponse. Ces nombres sont des paramètres appris pour être utiles aux opérations suivantes. Leur sens ne se lit pas comme les colonnes d’un tableau métier.

Le traitement doit aussi tenir compte de la position. La même expression peut jouer un rôle différent au début ou à la fin d’une phrase. Les architectures utilisent plusieurs méthodes pour fournir cette information aux calculs. La leçon 201 les ouvrira avec davantage de détails. Ici, retenez que retrouver une ligne d’embedding ne constitue que le départ du travail.

Les vecteurs vont maintenant être transformés et mis en relation. C’est ce qui permet au calcul d’utiliser des informations présentes ailleurs dans le contexte, plutôt que de traiter chaque morceau comme s’il était tout seul.

### Sources

- [PyTorch — Embedding](https://docs.pytorch.org/docs/2.15/generated/torch.nn.Embedding.html) — Documentation consultée le 3 décembre 2026. Une table associe un identifiant à un vecteur ; les nombres du cours sont inventés.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.

## 04 — Quelles informations peuvent être utilisées ensemble ?

L’**attention** combine des informations venant de positions accessibles. Dans le modèle autoregressif illustré, une position n’utilise pas les futurs tokens de réponse.

Cela aide le modèle à relier des éléments du contexte ; cela ne vérifie pas automatiquement que l’explication est fidèle au programme.

### Narration

Nous avons une représentation numérique pour chaque position. Pour répondre à une question sur le total, le modèle doit pouvoir utiliser les passages qui parlent du prix et de la quantité. Une famille d’opérations appelée attention sert à combiner des informations venant d’autres positions accessibles.

Regardez la position encadrée. Elle représente l’endroit du texte que nous sommes en train d’examiner. Les autres cases montrent des informations déjà fournies et une case qui viendra plus tard. Le dessin explique les accès possibles ; il ne représente pas des poids d’attention mesurés dans un modèle.

Les cases précédentes peuvent contribuer au calcul. L’attention ne signifie pas lire seulement le mot placé juste avant. Elle permet de prendre en compte des informations plus éloignées, selon le fonctionnement du modèle. Plusieurs opérations successives peuvent ensuite transformer ces représentations.

La case future reste masquée dans notre exemple autoregressif. Pendant la génération, le modèle ne dispose pas encore du futur token qu’il essaie de produire. Même si des opérations sont exécutées en parallèle, cette règle d’accès doit être respectée. Paralléliser le calcul ne donne pas une connaissance magique de la suite.

Attention ne veut pas non plus dire vérification. Le modèle peut utiliser un passage sans en tirer une conclusion correcte. Et voir une relation dans ses calculs ne prouve pas qu’il a contrôlé toutes les règles d’une application. Pour notre code, il faut encore vérifier si le contrôle des quantités existe réellement.

La leçon sur les Transformers détaillera les blocs, les têtes d’attention et les transformations numériques. Cette étape nous permet de utiliser le contexte pour construire la suite. Nous pouvons maintenant regarder la sortie d’un calcul de prédiction : plusieurs tokens possibles, chacun avec un score, puis un choix à effectuer.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.
- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.

## 05 — Une probabilité de token n’est pas une preuve

Exemple inventé après `total =` : le prochain token pourrait être `30` avec 55 %, `13` avec 30 % ou `0` avec 15 %.

Ces probabilités concernent le choix du prochain token dans cet exemple. Elles ne prouvent pas que le programme calcule correctement, ni que « 30 » est vrai dans 55 % des commandes.

### Narration

Après avoir traité le contexte, le modèle produit des scores pour les suites possibles. Une transformation permet de les utiliser comme une distribution de probabilités. Regardons ce que ces nombres permettent de dire, et ce qu’ils ne permettent pas de conclure.

Voici trois tokens candidats dans un exemple inventé. Le token qui porte le numéro trente reçoit cinquante-cinq pour cent. Le token treize reçoit trente pour cent. Le token zéro reçoit quinze pour cent. La somme fait cent pour cent. Pour garder le dessin lisible, notre petit univers ne contient que ces trois possibilités.

Le premier candidat est le plus probable dans ce tableau. Si l’on choisit toujours le candidat le mieux classé, c’est lui qui sera retenu. Mais cette probabilité concerne la prochaine pièce de texte, compte tenu des calculs et du contexte. Elle n’est pas le résultat d’un test de la fonction de total.

Le calcul métier doit être vérifié à part. Avec un prix de dix euros et une quantité de trois, la multiplication donne trente euros. Nous pouvons le calculer avec un programme, puis comparer la proposition du modèle. C’est cette vérification qui nous renseigne sur ce cas, pas la seule hauteur d’une barre dans le dessin.

La distribution peut aussi changer pendant la réponse. Après avoir choisi un token, le modèle poursuit avec une nouvelle entrée de calcul. Il ne faut donc pas multiplier ou additionner ces trois nombres pour prétendre obtenir un score de vérité de tout le paragraphe. Une réponse longue comporte plusieurs choix et plusieurs façons possibles de se tromper.

Cette distinction évite une erreur courante : prendre une sortie assurée ou un token très bien classé pour une garantie. Nous avons maintenant plusieurs possibilités chiffrées. Il reste à décider comment le service en choisit une. Ce choix explique une partie des différences entre deux réponses au même texte.

### Sources

- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.
- [Transformers — Generation strategies](https://huggingface.co/docs/transformers/main/en/generation_strategies) — Documentation consultée le 3 décembre 2026. Choix du prochain token ; greedy, sampling et réglages.

## 06 — Pourquoi deux réponses peuvent-elles être différentes ?

Un choix **greedy** prend le candidat le mieux classé. Le **sampling** effectue un tirage selon les probabilités.

Avec un seuil **top-p de 0,8**, les candidats à 55 % et 30 % dépassent ensemble le seuil : 85 %. Cette méthode filtre les candidats ; elle ne vérifie pas leur justesse.

### Narration

Reprenons les mêmes trois probabilités. Il existe plusieurs façons de choisir le prochain token. Le service peut prendre celui qui a la probabilité la plus élevée. Cette méthode est souvent appelée greedy. Dans notre tableau, elle choisit trente. Elle ne demande pas de tirage au hasard.

Avec le sampling, on effectue un tirage selon la distribution. Le candidat à cinquante-cinq pour cent a plus de chances d’être choisi que celui à quinze pour cent, mais ce dernier reste possible. Si vous cliquez plusieurs fois sur le bouton de l’exemple, vous verrez des sorties différentes. Le bouton utilise notre petit tableau, pas un service de modèle.

On peut aussi filtrer les candidats avant le tirage. Le réglage top-p garde un groupe dont les probabilités cumulées atteignent au moins le seuil demandé. Avec un seuil de zéro virgule huit, notre premier candidat ne suffit pas : il est à cinquante-cinq pour cent. En ajoutant le deuxième, on atteint quatre-vingt-cinq pour cent. Ces deux candidats sont alors conservés dans cet exemple. Le tirage se fait ensuite seulement entre eux, avec des probabilités recalculées.

La température est un autre réglage qui peut rendre les probabilités plus ou moins concentrées. Elle ne transforme pas une affirmation en fait vérifié. Réduire la variation peut être utile pour certaines tâches, mais ne corrige pas automatiquement un mauvais contexte ou une règle métier absente.

Même un réglage peu variable ne promet pas toujours une répétition exacte sur toutes les installations. La version du modèle, le moteur et l’exécution peuvent compter. Pour comparer des essais, il faut noter leurs conditions et répéter les tâches importantes.

Vous pouvez donc utiliser ces réglages pour adapter la manière de produire la réponse. Vous ne devez pas leur confier la validation du code. Gardons cette idée pendant que nous examinons une autre cause de variation, souvent moins visible : la façon dont la conversation elle-même est présentée au modèle.

### Sources

- [Transformers — Generation strategies](https://huggingface.co/docs/transformers/main/en/generation_strategies) — Documentation consultée le 3 décembre 2026. Choix du prochain token ; greedy, sampling et réglages.
- [Transformers — GenerationConfig](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation) — Documentation consultée le 3 décembre 2026. Limites de sortie, token de fin et paramètres de génération.

## 07 — Comment le modèle reconnaît-il les messages ?

Les rôles et les messages sont convertis dans le format attendu par le modèle, souvent appelé **chat template**.

Les marqueurs séparent notamment le message utilisateur de la réponse de l’assistant. Le même texte placé dans un mauvais format peut donner un résultat différent.

### Narration

Dans Kiro Crew, vous voyez des messages bien séparés. Votre demande apparaît d’un côté et la réponse de l’assistant de l’autre. Pour le modèle, cette conversation doit pourtant être transformée en une suite de tokens. Le format utilisé lui indique où commencent et où se terminent les différents messages.

Les rôles donnent une structure à l’échange. Une application peut préparer des instructions de fonctionnement, un message utilisateur, des résultats d’outils et des réponses précédentes. Ces catégories ne sont pas de simples couleurs dans l’interface. Elles sont traduites dans le format attendu par le modèle.

Le chat template réalise cette mise en forme. Il peut ajouter des marqueurs spéciaux autour des messages. Deux modèles peuvent attendre des marqueurs différents, même si vous leur envoyez le même texte en français. Remplacer le modèle derrière une API demande donc aussi de vérifier la manière dont ces messages sont préparés.

Un mauvais format peut dégrader la réponse. Le modèle peut, par exemple, mal reconnaître le début attendu de l’assistant ou continuer une structure inadaptée. Cela ne veut pas dire que son matériel est trop lent ou qu’il faut ajouter des documents. Il faut d’abord contrôler que l’entrée lui est présentée correctement.

Les rôles ne remplacent pas les contrôles du logiciel. Un texte lu dans un fichier peut contenir une phrase qui ressemble à une instruction. Il reste une donnée du fichier, pas une autorisation d’effacer un répertoire. L’application et le runtime doivent gérer les actions et les accès. La 104 reviendra sur cette frontière avec des outils.

Pour l’utilisateur, le conseil pratique est simple : utilisez l’intégration prévue pour le modèle, puis vérifiez les fonctions dont vous avez besoin. Pour un moteur interne, le format de conversation fait partie de la configuration à tester. Nous pouvons maintenant comparer plus clairement un changement de format, un changement de contexte et un changement des paramètres appris.

### Sources

- [Transformers — Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) — Documentation consultée le 3 décembre 2026. Rôles, marqueurs et format de conversation attendu par un modèle.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.

## 08 — Même modèle, informations différentes

Une règle fournie dans le contexte peut changer la réponse sans réentraîner le modèle. Exemple : une quantité négative est autorisée pour un retour, mais interdite pour une commande de vente.

Le modèle doit recevoir le cas concerné et la règle pertinente. Un long contexte rempli d’informations contradictoires ne garantit pas une bonne réponse.

### Narration

Supposons que notre entreprise possède deux traitements. Pour une vente, une quantité négative est interdite. Pour un retour, elle peut représenter un remboursement. Le même calcul numérique peut donc apparaître dans deux usages avec des règles différentes.

Dans la première demande, nous fournissons la règle des ventes. Nous précisons le type de commande et nous montrons le code. Une explication utile doit distinguer ce que la fonction fait déjà et le contrôle que le besoin demande d’ajouter. Le modèle dispose maintenant d’une règle précise pour orienter sa proposition.

Dans la seconde demande, nous expliquons qu’il s’agit d’un retour. Si cette règle est bien celle du projet, une quantité négative peut être attendue. Le modèle peut alors proposer autre chose avec les mêmes paramètres appris. Ce qui a changé ici, ce sont les informations de la demande.

Ajouter toujours plus de texte ne garantit pas un meilleur résultat. Vous pouvez mélanger une ancienne règle de vente et une nouvelle règle de retour sans dire laquelle s’applique. Le modèle devra résoudre une ambiguïté que vous pouvez souvent éviter à la source. Une date, un type de document ou une phrase sur le cas traité peut être plus utile que plusieurs pages supplémentaires.

Il faut aussi distinguer information absente et information mal utilisée. Si le bon document n’a pas été fourni, la première correction porte sur la sélection. S’il était présent mais que la réponse le contredit, il faut examiner la demande, le modèle et la vérification du résultat. Les deux erreurs ne se corrigent pas nécessairement de la même façon.

La 103 sera consacrée à cette préparation du travail : objectif, contexte, contraintes et résultat attendu. Avant d’y aller, éclaircissons une question voisine. Lorsque l’application retrouve une règle ou se souvient d’un échange, est-ce que le modèle a appris quelque chose de nouveau dans ses paramètres ?

### Sources

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.
- [Transformers — Prompt engineering](https://huggingface.co/docs/transformers/main/en/tasks/prompting) — Documentation consultée le 3 décembre 2026. Instructions, exemples et vérification sur plusieurs modèles.

## 09 — Apprendre, retrouver et utiliser : trois opérations

L’entraînement modifie des paramètres. Un **fine-tuning** est une adaptation par entraînement. Le **retrieval** retrouve des informations qui seront fournies dans le contexte.

Une mémoire de conversation ou un document retrouvé ne prouve donc pas que les paramètres du modèle ont été modifiés.

### Narration

Vous corrigez l’agent : les quantités négatives sont interdites dans nos ventes. Au message suivant, il en tient compte. Est-ce que le modèle vient d’apprendre cette règle dans ses paramètres ? Pas forcément. Votre correction peut simplement être présente dans le contexte de la conversation.

Pendant un entraînement, un algorithme ajuste des paramètres à partir d’exemples et d’un objectif. Ce travail demande des données, du calcul et une validation. Un fine-tuning est une adaptation par entraînement d’un modèle existant. Ce n’est pas le nom de toute personnalisation visible dans une application.

Retrouver un document est une autre opération. Le logiciel peut chercher la règle des ventes dans un ensemble de fichiers, puis envoyer le passage utile au modèle. On parle souvent de retrieval. Le modèle utilise alors un document ajouté à sa demande. Cette recherche peut améliorer l’information disponible sans modifier les poids.

La mémoire de l’application peut encore jouer un autre rôle. Elle peut conserver une préférence, une règle de projet ou un résumé et les fournir plus tard. Cette mémoire doit être organisée, mise à jour et limitée au bon périmètre. Une ancienne règle mal conservée peut devenir une source d’erreur plutôt qu’une aide.

Pour savoir ce qui s’est passé, demandez où la règle est stockée et comment elle atteint l’appel. Est-elle dans la conversation ? Dans un fichier de consignes ? Dans un résultat de recherche ? Ou a-t-elle fait partie d’un véritable travail d’entraînement ? Les réponses donnent des moyens différents pour corriger, retirer ou actualiser l’information.

Il ne faut donc pas promettre qu’un nouveau chat gardera automatiquement tout ce qui a été expliqué dans le précédent. Cela dépend de la mémoire et de la configuration de l’application. Nous savons maintenant comment une réponse peut être orientée. Regardons aussi ce qui peut l’arrêter avant qu’elle soit complète.

### Sources

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.
- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.
- [Kiro — Steering](https://kiro.dev/docs/steering/) — Documentation consultée le 3 décembre 2026. Consignes de projet et modes d’inclusion ; ne remplace pas un contrôle d’accès.

## 10 — Pourquoi la réponse s’arrête-t-elle ?

Une génération peut se terminer parce que le modèle produit un token de fin, parce qu’une limite est atteinte ou parce que le service l’interrompt.

Une sortie arrêtée à sa limite peut contenir une explication ou un document incomplet. « Le texte s’est arrêté » ne signifie pas « le travail est terminé ».

### Narration

La réponse de notre exemple commence correctement, puis s’arrête au milieu d’une phrase. Avant de conclure que le modèle ne sait pas répondre, il faut regarder pourquoi la génération s’est terminée. Une réponse peut s’arrêter de plusieurs façons.

Un token de fin peut indiquer que le modèle termine sa sortie. C’est un signal prévu par son format. Il ne prouve pas, à lui seul, que toutes les exigences de la demande ont été satisfaites. Une réponse peut se terminer proprement et oublier une règle importante.

Une limite de sortie peut aussi être atteinte. Vous avez peut-être autorisé un nombre de nouveaux tokens insuffisant pour la réponse demandée. Dans ce cas, le texte peut être coupé. Augmenter cette limite peut permettre de finir, mais il faut encore vérifier le contenu. Autoriser une réponse plus longue ne garantit pas une meilleure réponse.

Le service ou l’utilisateur peut également interrompre le travail. Un délai maximal, une erreur, une annulation ou une limite de ressources peuvent intervenir. Quand une information de fin est disponible, elle fait partie des éléments utiles pour comprendre l’essai. Il faut la lire avec les journaux du service, plutôt que de deviner à partir du dernier mot affiché.

Prenons une sortie en JSON. Les lettres, ji, esse, o, enne, signifient JavaScript Object Notation : un format de données structuré. Si la génération est coupée avant la dernière accolade, le document peut être impossible à lire par le programme suivant. Même un JSON bien formé peut contenir un montant faux. Vérifier la forme et vérifier les valeurs sont deux contrôles différents.

Ces limites ont une conséquence simple pour l’ingénieur : définir ce qu’on attend, puis contrôler ce qui est arrivé. Nous avons maintenant plusieurs explications possibles à une réponse insatisfaisante. Utilisons-les pour éviter de modifier tous les réglages à la fois lorsque nous cherchons à améliorer un résultat.

### Sources

- [Transformers — GenerationConfig](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation) — Documentation consultée le 3 décembre 2026. Limites de sortie, token de fin et paramètres de génération.
- [Transformers — Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) — Documentation consultée le 3 décembre 2026. Rôles, marqueurs et format de conversation attendu par un modèle.

## 11 — Utiliser un outil pour vérifier une réponse

Pour le calcul, un petit programme peut fournir un résultat contrôlable. Pour une règle de projet, il faut retrouver la bonne source et sa version.

Le modèle peut aider à préparer la vérification. Le résultat de l’outil et la réponse qu’on en tire restent à examiner.

### Narration

Revenons à notre question : que fait la fonction avec une quantité négative ? Nous avons maintenant compris pourquoi le modèle peut produire plusieurs explications. Nous pouvons surtout choisir une vérification qui répond directement au problème.

Pour le calcul, nous pouvons exécuter un exemple précis. Un prix de mille centimes et une quantité de moins deux donnent moins deux mille centimes dans une simple multiplication. Si la fonction renvoie cette valeur sans erreur, nous avons une observation sur ce cas. Cela vaut mieux qu’une phrase affirmant qu’un contrôle doit probablement exister.

Pour la règle métier, il faut une autre source. Un test numérique ne dit pas si un remboursement négatif est autorisé par votre organisation. Il faut consulter la règle applicable et vérifier sa version. Le bon résultat numérique et le comportement demandé par le métier sont deux informations complémentaires.

L’agent peut aider à lancer le test, lire la documentation et présenter les résultats. Mais la présence d’un outil ne garantit pas automatiquement une bonne conclusion. Il peut avoir lancé le mauvais test, utilisé un ancien fichier ou résumé trop vite une erreur. La trace de ce qui a été exécuté reste donc utile.

Une réponse solide sépare ce qui est observé de ce qui est proposé. Par exemple : le code actuel accepte cette quantité et renvoie un total négatif ; la règle des ventes demande de la refuser ; je propose d’ajouter un contrôle. Ces trois phrases correspondent à trois éléments que l’on peut examiner séparément.

La suite du parcours utilisera cette façon de travailler sur une petite modification réelle. Nous garderons les données d’exemple, les tests et les différences entre les fichiers. Pour terminer cette leçon, choisissons le premier levier à examiner dans quelques situations fréquentes, au lieu de demander au modèle de simplement être meilleur.

### Sources

- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.

## 12 — Quel levier examiner en premier ?

Mauvaise règle : vérifier le contexte. Réponse variable : noter les réglages et répéter les essais. Texte coupé : examiner la fin de génération. Résultat douteux : choisir une vérification adaptée.

La prochaine étape consiste à préparer une demande claire pour que l’agent puisse réaliser un travail précis.

### Narration

Vous voulez améliorer une réponse. Le premier réflexe pourrait être de prendre un modèle plus grand, de tout mettre dans le contexte ou d’augmenter toutes les limites. Ces changements peuvent coûter du temps sans résoudre le problème. Partons plutôt du cas rencontré.

Si la réponse applique la mauvaise règle, vérifiez l’information fournie. Dans notre exemple, une règle de retour a pu être mélangée à une règle de vente. Avant de changer le moteur, assurez-vous que le bon cas et la bonne version du document sont présents. C’est une correction du contexte.

Si deux essais donnent des formulations différentes, regardez la méthode de génération et les conditions d’exécution. Une variation peut être normale. Ce qui compte est de savoir si les deux résultats satisfont le besoin. Pour une tâche importante, gardez plusieurs essais et vérifiez les erreurs, plutôt que de choisir seulement la réponse qui vous plaît le plus.

Si le texte s’arrête au milieu d’une structure, cherchez une limite ou une interruption. Une réponse terminée proprement mais fausse demande une autre démarche : examiner les faits et les calculs. L’apparence du texte ne remplace pas le résultat d’un contrôle adapté.

Si vous remplacez le modèle, vérifiez aussi son tokenizer, son format de conversation et les fonctions réellement proposées par le moteur. Changer seulement un nom dans une configuration n’assure pas que toutes les autres pièces soient bien adaptées. Nous détaillerons ce travail dans les cours sur le serving et le pilote interne.

Vous savez maintenant distinguer les paramètres appris, les informations de la demande et le choix de la sortie. C’est suffisant pour préparer un travail plus clair et lire une réponse avec de meilleurs repères. Dans la 103, nous allons écrire une demande précise pour notre fonction de total : ce qui doit changer, ce qui doit rester stable et comment savoir que le travail est réussi.

### Sources

- [Transformers — Prompt engineering](https://huggingface.co/docs/transformers/main/en/tasks/prompting) — Documentation consultée le 3 décembre 2026. Instructions, exemples et vérification sur plusieurs modèles.
- [Transformers — Generation strategies](https://huggingface.co/docs/transformers/main/en/generation_strategies) — Documentation consultée le 3 décembre 2026. Choix du prochain token ; greedy, sampling et réglages.
- [Transformers — GenerationConfig](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation) — Documentation consultée le 3 décembre 2026. Limites de sortie, token de fin et paramètres de génération.

## Exercices facultatifs

### Avec le vocabulaire de l’exemple, total total donne [7, 4, 7]. Que faut-il conserver ?

Les trois positions, dans cet ordre.

Un identifiant peut apparaître plusieurs fois à des positions différentes.

### Un token a une probabilité de 80 %. Qu’est-ce que cela suffit à établir ?

Ce token est bien classé dans cette distribution.

Le classement concerne la génération ; il ne remplace pas un test ou une source.

### Le modèle suit la règle des retours alors que la tâche porte sur une vente. Que vérifiez-vous d’abord ?

Le cas et la règle envoyés dans le contexte.

Il faut fournir le bon cas et la bonne version de la règle.

### Une sortie JSON est coupée avant sa dernière accolade. Quel premier contrôle est utile ?

Examiner la limite de sortie et la cause de fin.

La cause de fin aide à distinguer un texte coupé d’une réponse terminée.

## Glossaire

- **Embedding** : Association entre un identifiant et un vecteur de nombres appris.
- **Vecteur** : Liste ordonnée de nombres utilisée par les calculs du modèle.
- **Attention** : Opérations qui combinent des informations venant de positions accessibles.
- **Autoregressif** : Qui construit la suite à partir de ce qui précède.
- **Greedy** : Choix du token le mieux classé à chaque étape.
- **Sampling** : Tirage d’un token selon les probabilités utilisées pour la génération.
- **Top-p** : Filtre qui conserve des candidats dont les probabilités cumulées atteignent un seuil.
- **Chat template** : Format qui transforme les messages et leurs rôles en entrée adaptée au modèle.
- **Fine-tuning** : Adaptation d’un modèle existant par un entraînement qui modifie des paramètres.
- **Retrieval** : Recherche d’informations qui pourront être fournies au modèle.
- **JSON** : JavaScript Object Notation : format de données structuré que les logiciels peuvent lire.

## Registre des sources

- [Transformers — Tokenization algorithms](https://huggingface.co/docs/transformers/main/en/tokenizer_summary) — Documentation consultée le 3 décembre 2026. Vocabulaire et découpage en tokens ; nos petits vocabulaires sont inventés.
- [PyTorch — Embedding](https://docs.pytorch.org/docs/2.15/generated/torch.nn.Embedding.html) — Documentation consultée le 3 décembre 2026. Une table associe un identifiant à un vecteur ; les nombres du cours sont inventés.
- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.
- [Transformers — Generation strategies](https://huggingface.co/docs/transformers/main/en/generation_strategies) — Documentation consultée le 3 décembre 2026. Choix du prochain token ; greedy, sampling et réglages.
- [Transformers — GenerationConfig](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation) — Documentation consultée le 3 décembre 2026. Limites de sortie, token de fin et paramètres de génération.
- [Transformers — Chat templates](https://huggingface.co/docs/transformers/main/en/chat_templating) — Documentation consultée le 3 décembre 2026. Rôles, marqueurs et format de conversation attendu par un modèle.
- [Transformers — Prompt engineering](https://huggingface.co/docs/transformers/main/en/tasks/prompting) — Documentation consultée le 3 décembre 2026. Instructions, exemples et vérification sur plusieurs modèles.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Article du 29 septembre 2025 ; principes relus le 3 décembre 2026. Sélection du contexte utile ; principes repris avec un exemple indépendant de Claude.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.
- [Kiro — Steering](https://kiro.dev/docs/steering/) — Documentation consultée le 3 décembre 2026. Consignes de projet et modes d’inclusion ; ne remplace pas un contrôle d’accès.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 3 décembre 2026. Contrôles des outils et limites selon le harness choisi.
- [Python — unittest](https://docs.python.org/3.14/library/unittest.html) — Documentation consultée le 3 décembre 2026. Assertions et exécution des tests. Le laboratoire utilise la bibliothèque standard.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
