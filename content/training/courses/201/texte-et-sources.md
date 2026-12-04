# 201 — Ouvrir un Transformer : des vecteurs aux logits

Nous ouvrons un bloc de modèle pour suivre ses calculs : projections, attention, position et transformation des vecteurs. Un petit exemple numérique rend les opérations vérifiables.

## Objectif

Suivre les dimensions et les opérations d’un bloc, puis distinguer ce calcul du choix du prochain token.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Entrer dans le bloc, avant de chercher un token

Un bloc reçoit une ligne de nombres par position. L’attention combine l’information entre les positions autorisées ; d’autres opérations transforment chaque ligne. Les blocs suivants reprennent ces lignes transformées.

Notre exemple suit une attention causale de type decoder. Il ne représente ni tous les modèles ni une exécution d’un modèle commercial.

### Narration

Dans la 102, nous avons vu le trajet des tokens dans le modèle. Ouvrons maintenant les calculs. Avec de petits vecteurs que nous pouvons suivre à la main, nous allons regarder comment une représentation devient un score pour le prochain token.

Dans la 102, nous avons vu que le texte devient une suite de vecteurs. Nous allons maintenant ouvrir la partie qui transforme ces nombres. Le but est de pouvoir suivre une opération, dire quelles données elle utilise et comprendre pourquoi elle demande du calcul et de la mémoire.

Partons de trois positions. Pour garder les calculs lisibles, chacune porte seulement deux nombres. Notre petit tableau a donc trois lignes et deux colonnes. Une ligne représente une occurrence dans la suite ; les deux colonnes représentent les composantes de son vecteur. Nous ne changeons pas ces deux axes en cours de calcul.

Un bloc transforme ce tableau. Une partie, l’attention, permet à une position d’utiliser les informations d’autres positions autorisées. Une autre partie transforme ensuite les composantes de chaque ligne. Des additions et des normalisations organisent le passage entre ces opérations. À la sortie, nous avons encore une ligne par position.

Plusieurs blocs se suivent. Le deuxième reçoit les résultats du premier ; il ne repart pas simplement des mêmes vecteurs d’entrée. Chaque bloc peut avoir ses propres paramètres. Dans un modèle réel, leur nombre, leurs dimensions et leurs variantes sont décrits par l’architecture et sa configuration.

Nous suivons ici un decoder à attention causale. Une position peut utiliser ce qui la précède et elle-même, mais pas les positions suivantes. Cela permet de traiter un texte connu pendant le prefill sans laisser une position regarder la suite qu’elle serait censée prédire. La 202 ouvrira précisément ce trajet d’inférence.

Nos nombres sont choisis pour le cours, puis calculés par un petit programme fourni. Ce ne sont pas des valeurs extraites d’un modèle. Nous commencerons par une opération très courante : multiplier des vecteurs par une matrice de paramètres pour leur donner un rôle dans le calcul suivant.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.

## 02 — Queries, keys et values : trois calculs sur l’entrée

Une projection est ici une multiplication par une matrice apprise. Elle produit les queries (Q), keys (K) et values (V), utilisées pour l’attention.

Exemple : la ligne [0,1] multipliée par Wq = [[1,0],[1,2]] donne [1,2]. Les autres projections utilisent leurs propres matrices.

### Narration

Pour faire coopérer les positions, le bloc prépare plusieurs versions de leurs vecteurs. Les noms anglais query, key et value désignent trois rôles numériques. Nous garderons ces mots, ainsi que les lettres Q, K et V, car on les retrouve dans les formules et dans les moteurs d’inférence.

Une projection est une multiplication par une matrice de paramètres. Dans notre convention, les vecteurs sont des lignes. Pour calculer une composante de sortie, nous multiplions chaque composante d’entrée par le nombre correspondant d’une colonne, puis nous additionnons. Les dimensions doivent permettre cette opération ; ce n’est pas un simple changement de nom.

Prenons l’entrée de la deuxième position : zéro, puis un. La matrice de query contient les lignes un, zéro, puis un, deux. La première sortie vaut zéro fois un, plus un fois un : un. La seconde vaut zéro fois zéro, plus un fois deux : deux. La query obtenue est donc le vecteur un, deux.

Les keys utilisent une autre matrice. Pour simplifier notre exemple, cette matrice est l’identité : elle conserve les deux composantes. Les trois keys sont donc un, zéro ; zéro, un ; puis deux, deux. L’identité est un choix pédagogique. Dans un modèle, les paramètres de cette projection sont appris eux aussi.

Les values utilisent encore une autre matrice. Nous choisissons de multiplier la première composante par deux et la seconde par quatre. Les values deviennent deux, zéro ; zéro, quatre ; puis quatre, huit. La query, la key et la value d’une même position ne sont donc pas obligées d’être identiques.

Ces rôles vont maintenant se séparer. La query et les keys servent à calculer des scores. Les values serviront à construire le vecteur combiné. Garder cette différence évite une confusion courante : le score de rapprochement n’est pas lui-même l’information qui sera transmise.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.

## 03 — Comparer une query aux keys, sans encore mélanger les values

Pour Q₂ = [1,2], les produits scalaires avec K₁=[1,0], K₂=[0,1] et K₃=[2,2] donnent 1, 2 et 6.

Ce sont des scores bruts. Le troisième appartient à une position future : son calcul arithmétique ne l’autorise pas à participer à l’attention causale.

### Narration

Nous nous plaçons à la deuxième position. Sa query contient un, puis deux. Nous allons la comparer à chaque key avec un produit scalaire. Cela signifie multiplier les composantes de même rang et additionner leurs produits. Le résultat est un nombre par paire de positions.

Pour la première key, le produit scalaire vaut un. Il vient de un multiplié par un, auquel on ajoute deux multiplié par zéro. Pour la deuxième key, le produit scalaire vaut deux. Il vient de un multiplié par zéro, auquel on ajoute deux multiplié par un. Nous avons comparé la même query à deux vecteurs distincts, sans encore utiliser leurs values.

La troisième key contient deux, puis deux. Le produit donne un fois deux, plus deux fois deux, soit six. C’est le score brut le plus élevé de notre petit tableau. Pourtant, la troisième position est dans le futur par rapport à la deuxième. Elle ne doit pas contribuer au calcul causal de cette ligne.

Nous pouvons montrer son score pour comprendre la différence entre une opération mathématique et une information autorisée. Dans une implémentation efficace, un masque ou un kernel spécialisé peut éviter de matérialiser tous ces nombres. Notre tableau sert à expliquer le résultat attendu ; il ne décrit pas l’organisation exacte d’un programme sur GPU.

Le score brut n’est pas une probabilité. Il peut être positif, négatif ou nul. Il dépend des projections et de la largeur des vecteurs utilisés. Il faut encore le mettre à l’échelle, appliquer la règle de visibilité et transformer les scores restants en coefficients utilisables pour combiner les values.

Cette séparation est importante lorsque l’on lit une représentation de l’attention. Un grand nombre sur une paire de positions ne prouve ni une vérité métier ni une autorisation d’accès. Ici, nous savons exactement ce que le nombre signifie : un produit scalaire entre deux vecteurs fournis. Passons aux opérations qui le rendent utilisable dans notre mélange.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.

## 04 — Mettre à l’échelle, masquer, puis normaliser les scores

On divise ici les scores par √2, car la query a deux composantes. Le masque causal exclut la position 3 avant le softmax.

Sur les deux positions accessibles, softmax([1/√2,2/√2]) donne environ [0,3302 ; 0,6698]. Le coefficient futur est nul.

### Narration

Pour convertir les scores en coefficients, nous devons garder les opérations dans le bon ordre. Notre exemple utilise la forme classique appelée scaled dot-product attention. La query a deux composantes, donc nous divisons les scores par la racine carrée de deux. Le facteur dépend de la dimension de la tête, pas du nombre de positions.

Après cette division, le premier score vaut environ zéro virgule soixante-et-onze. Le deuxième vaut environ un virgule quarante-et-un. Les nombres annoncés à l’oral sont arrondis ; le dessin et le petit programme conservent davantage de précision. Le score futur va être exclu. Une manière mathématique de l’écrire consiste à lui ajouter moins l’infini avant la normalisation. Cela exprime une interdiction de contribution, pas une très mauvaise préférence parmi des candidats toujours possibles.

Le softmax transforme les scores accessibles en nombres positifs dont la somme vaut un. On prend l’exponentielle de chacun, puis on divise chaque valeur par la somme de ces exponentielles. Dans notre cas, le premier coefficient vaut environ zéro virgule trente-trois. Le deuxième vaut environ zéro virgule soixante-sept.

Le coefficient de la position future est nul. Elle ne transmettra aucune value à cette ligne. Si nous avions simplement conservé son score élevé, elle aurait dominé le mélange et aurait laissé la deuxième position utiliser une information qui ne lui est pas accessible. Le masque change donc réellement le résultat.

Ces coefficients ne sont pas les probabilités des mots de la réponse. Ils pondèrent des values à l’intérieur d’une tête d’attention. Les probabilités de prochain token apparaîtront après les blocs et la projection de sortie. Confondre ces deux distributions ferait sauter plusieurs opérations dans notre explication.

Nous pouvons maintenant combiner les values accessibles. Le calcul suivant utilisera les deux coefficients, dans le même ordre que les positions. Pour faciliter l’écoute, nous arrondissons ces résultats à deux décimales à l’oral. Le dessin et le petit programme conservent davantage de précision pour vérifier les étapes.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.

## 05 — Combiner les values et projeter le résultat

0,3302×[2,0] + 0,6698×[0,4] ≈ [0,6605 ; 2,6790]. C’est la sortie du mélange de cette tête.

Avec Wo=[[1,1],[0,1]], la projection de sortie donne environ [0,6605 ; 3,3395]. Ce n’est pas encore la sortie complète du bloc.

### Narration

Les coefficients disent quelle part de chaque value participe au résultat de notre tête. Nous conservons leurs deux composantes. La première value contient deux, puis zéro. La deuxième contient zéro, puis quatre. La troisième est exclue par le masque et n’intervient donc pas dans la somme.

Calculons la première composante. Le coefficient de la première position multiplie deux ; celui de la seconde multiplie zéro. Le résultat vaut environ zéro virgule soixante-six. Pour la deuxième composante, nous multiplions zéro par le premier coefficient et quatre par le second. Nous obtenons environ deux virgule soixante-huit.

Le mélange fournit ainsi un vecteur de deux composantes. Nous n’avons pas sélectionné une seule position gagnante. Les deux values autorisées contribuent, selon leurs coefficients. Cette somme pondérée est une opération numérique ; elle ne permet pas de lire directement une phrase expliquant ce que le modèle aurait compris.

Une projection de sortie transforme ce vecteur. Nous choisissons une matrice dont la première colonne conserve la première composante et dont la seconde additionne les deux. Le résultat projeté contient donc environ zéro virgule soixante-six, puis trois virgule trente-quatre. La matrice choisie et les calculs restent visibles dans les fichiers de l’exercice.

Cette projection appartient encore à l’opération d’attention. Elle n’est pas le choix du prochain token et elle n’est pas nécessairement la sortie du bloc entier. Une addition résiduelle et une transformation par un réseau peuvent encore modifier le vecteur avant qu’il passe au bloc suivant.

Nous avons suivi une seule tête pour garder tous les nombres à l’écran. Un modèle en utilise souvent plusieurs. Le mécanisme reste reconnaissable, mais plusieurs chemins calculent leurs propres mélanges. Regardons comment ils se combinent sans les confondre avec plusieurs couches successives.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.

## 06 — Plusieurs têtes en parallèle, plusieurs blocs en série

Les têtes d’un même bloc travaillent en parallèle sur les représentations disponibles à cette étape. Leurs sorties sont combinées puis projetées.

Les blocs se suivent. Deux blocs de deux têtes ne sont pas quatre têtes indépendantes qui lisent toutes directement l’entrée initiale.

### Narration

Une tête est un chemin d’attention avec ses projections et son calcul de mélange. Plusieurs têtes peuvent traiter les représentations d’un même bloc en parallèle. Cela permet plusieurs transformations apprises des informations disponibles. On ne doit pas attribuer automatiquement un thème humain fixe à chaque tête.

Prenons deux têtes de largeur deux. Chacune produit deux composantes pour une position. En plaçant leurs sorties l’une à côté de l’autre, on obtient quatre composantes. Une projection peut ensuite les ramener à la largeur attendue par le reste du bloc. Les dimensions de cette projection font partie de la configuration du modèle.

Ce parallélisme ne supprime pas le masque. Chaque tête doit respecter les positions autorisées pour cette opération causale. Le fait de multiplier les chemins de calcul ne donne pas accès aux positions futures. Et les coefficients d’une tête ne sont pas automatiquement les mêmes que ceux de sa voisine, car leurs projections peuvent différer.

Un bloc suivant travaille sur le résultat du précédent. Avec deux blocs de deux têtes, nous avons bien quatre calculs de tête au total, mais ils ne partent pas tous du même tableau initial. Les deux têtes du second bloc attendent les représentations transformées à l’étape précédente. Voilà la différence entre le nombre de chemins parallèles et la profondeur du réseau.

Certains modèles partagent les keys et values entre plusieurs queries. On parle de grouped-query attention, souvent abrégé GQA, pour grouped query attention. Ce partage change notamment la quantité d’état à conserver pendant l’inférence. Il ne signifie pas que toutes les queries ou toutes les sorties deviennent identiques.

La 202 utilisera cette distinction pour calculer le cache. Avant de stocker des vecteurs, il reste toutefois à comprendre comment leur position influence les comparaisons. Nous avons déjà placé les lignes dans l’ordre ; voyons maintenant une méthode qui fait entrer cet ordre dans les nombres utilisés par l’attention.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.
- [Grouped-query attention](https://arxiv.org/abs/2305.13245v3) — Recherche 2023 ; référence de mécanisme. Plusieurs têtes query partagent des têtes key/value ; le ratio dépend de la configuration.

## 07 — RoPE : faire intervenir la position dans les comparaisons

RoPE signifie Rotary Position Embedding. Le mécanisme applique des rotations à des paires de composantes des queries et keys selon leur position.

Notre quart de tour illustre la géométrie. Les vraies fréquences, dimensions concernées et règles d’extension viennent de la configuration du modèle.

### Narration

Les mêmes vecteurs de contenu ne suffisent pas à représenter les changements d’ordre. Le calcul doit aussi utiliser la position du token. Une méthode fréquente s’appelle RoPE, pour Rotary Position Embedding. Elle intervient sur les queries et les keys. Elle regroupe leurs composantes par paires, puis fait tourner chaque paire selon la position du token.

Un petit dessin suffit pour voir l’effet d’une rotation. Le vecteur un, zéro pointe sur l’axe horizontal. Après un quart de tour, il devient zéro, un. Sa longueur reste la même, mais son orientation change. Avec cet angle choisi pour le cours, nous évitons les longues listes de sinus et de cosinus.

Comparons maintenant deux vecteurs. Une query tournée sur l’axe vertical et une key restée sur l’axe horizontal ont un produit scalaire nul. Si la key subit elle aussi le quart de tour, leur produit vaut un. La comparaison change donc avec la différence entre les rotations appliquées, alors que nous avions choisi le même vecteur de contenu au départ.

Dans un modèle, l’angle dépend de la position et de fréquences affectées aux différentes paires. Toutes les composantes ne sont pas nécessairement traitées de la même façon. Notre quart de tour n’est pas l’angle réel d’un modèle particulier. Il montre pourquoi une transformation liée à la position peut changer les scores de rapprochement.

La rotation et le masque restent deux choses différentes. RoPE modifie les nombres comparés. Le masque indique quelles positions peuvent participer. Une key géométriquement bien alignée mais située dans le futur reste exclue de notre attention causale. Un meilleur score ne contourne pas cette règle.

Nous avons maintenant du contenu, des projections et un effet de position. Il reste à faire circuler le résultat à travers le bloc sans confondre changement de valeurs et changement de dimensions. Les additions résiduelles et la normalisation vont nous aider à comprendre cette partie, avant d’ouvrir la transformation appliquée séparément à chaque ligne.

### Sources

- [RoFormer — Rotary Position Embedding](https://arxiv.org/abs/2104.09864v5) — Recherche 2021, révision 2023 ; mécanisme encore utilisé dans la configuration Qwen consultée. Rotation des queries et keys selon leur position ; notre quart de tour est un exemple de géométrie, pas un angle de modèle mesuré.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.

## 08 — Additionner et normaliser sans perdre les dimensions

Une addition résiduelle additionne des vecteurs de mêmes dimensions. Dans notre attention simplifiée, [0,1]+[0,6605;3,3395]≈[0,6605;4,3395].

Exemple indépendant de RMSNorm : [3,4]/√((9+16)/2)≈[0,8485;1,1314], sans epsilon ni gains appris pour ce calcul pédagogique.

### Narration

Une opération du bloc peut calculer une transformation de l’entrée plutôt que remplacer directement tout le vecteur. L’addition résiduelle ajoute cette transformation à la représentation qui circulait déjà. Elle demande des dimensions compatibles : on additionne la première composante à la première, puis la suivante à la suivante.

Reprenons la deuxième position de notre exemple d’attention. Son entrée était zéro, un. La projection de sortie donnait environ zéro virgule soixante-six, puis trois virgule trente-quatre. Leur addition fournit environ zéro virgule soixante-six, puis quatre virgule trente-quatre. Cette valeur illustre seulement l’addition autour de l’attention que nous avons calculée.

La normalisation règle l’échelle des composantes. Une variante s’appelle RMSNorm, pour Root Mean Square Normalization. Prenons, dans un calcul séparé, le vecteur trois, quatre. Les carrés valent neuf et seize. Leur moyenne vaut douze virgule cinq. La racine carrée de cette moyenne vaut environ trois virgule cinquante-quatre.

Nous divisons chaque composante par cette racine. Trois devient environ zéro virgule quatre-vingt-cinq ; quatre devient environ un virgule treize. Nous avons rendu l’échelle du vecteur plus contrôlée. Dans un modèle réel, des paramètres appris et un petit terme de stabilité numérique interviennent aussi. Nous les avons retirés de ce calcul pour montrer l’opération principale.

L’endroit de la normalisation varie selon l’architecture. Beaucoup de modèles récents l’appliquent avant certaines transformations ; d’autres dessins présentent une organisation différente. Il ne faut donc pas prendre notre petit exemple d’addition comme le plan complet de tous les blocs actuels. La configuration et le code du modèle donnent l’ordre exact.

Ces opérations ne mélangent pas toutes seules les positions entre elles. Elles préparent ou combinent les composantes d’une ligne. Pour terminer notre ouverture du bloc, regardons la partie appelée feed-forward network, qui transforme elle aussi chaque position tout en utilisant davantage de composantes intermédiaires.

### Sources

- [Root Mean Square Layer Normalization](https://arxiv.org/abs/1910.07467) — Recherche 2019 ; référence de mécanisme. Principe RMSNorm ; notre calcul sans epsilon ni gains appris est simplifié et explicitement délimité.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.

## 09 — Transformer chaque ligne avec un réseau feed-forward

Le feed-forward network (FFN) applique une transformation à chaque position. Notre exemple indépendant passe d’une largeur 2 à 3, puis revient à 2.

Une activation non linéaire empêche de réduire simplement toutes les opérations à une seule multiplication. Les modèles réels peuvent utiliser des activations et des portes différentes.

### Narration

Après l’attention, le Feed Forward Network, ou FFN, transforme les composantes de chaque position. Ce réseau utilise les mêmes paramètres à chaque position. Les entrées changent d’une position à l’autre ; les sorties peuvent donc être différentes.

Nous ouvrons cette fois un exemple indépendant, avec le vecteur trois, quatre. Une première matrice élargit la représentation à trois composantes. Nous choisissons des colonnes qui conservent trois, conservent quatre, puis calculent quatre moins trois. Le vecteur intermédiaire vaut donc trois, quatre, un. Les deux dimensions de départ ne déterminent pas le nombre de composantes intermédiaires.

Une activation ajoute une transformation non linéaire. Pour l’exercice, nous utilisons ReLU, pour Rectified Linear Unit. Cette fonction conserve un nombre positif et remplace un nombre négatif par zéro. Nos trois nombres positifs restent ici inchangés. Sur une autre entrée, un intermédiaire négatif serait mis à zéro.

Une seconde matrice ramène la largeur de trois à deux. Dans notre exemple, elle additionne la première et la troisième composante, puis soustrait la troisième de la deuxième. Nous obtenons quatre, puis trois. Les matrices et les données de départ suffisent pour refaire ce calcul ; nous ne prétendons pas qu’il vient de l’attention précédente.

Les modèles actuels n’utilisent pas tous cette petite forme avec ReLU. Certains emploient une activation SiLU et une porte multiplicative, avec une autre projection. D’autres choisissent une partie des experts disponibles. Ces variantes changent le coût et les paramètres utilisés ; elles ne rendent pas notre réseau simplifié universel.

Retenons le rôle pratique : une largeur intermédiaire plus grande peut accroître le travail et les poids de cette partie, même si l’entrée et la sortie ont la même largeur. C’est une raison de ne pas déduire toute la mémoire d’un modèle de sa seule taille de vecteur. Après les blocs, il reste enfin à transformer une ligne finale en scores pour le vocabulaire.

### Sources

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.

## 10 — À la sortie du modèle : un score par candidat

Les blocs se succèdent, puis une projection finale produit les logits : un score par entrée de la table de sortie.

Exemple indépendant : [1,2]×[[1,0,1],[0,1,1]]=[1,2,3]. Softmax donne environ [9,0 %;24,5 %;66,5 %] avant les éventuels réglages de génération.

### Narration

Nous avons vu les principales opérations d’un bloc. Leurs sorties alimentent les blocs suivants, puis la fin du modèle prépare une représentation finale. Pour générer la suite, il faut transformer la ligne pertinente en scores associés aux candidats du vocabulaire. Ces scores sont les logits.

Prenons une dernière multiplication indépendante. Le vecteur final fourni vaut un, deux. La table de sortie de notre petit univers a trois colonnes. La première conserve un, la deuxième conserve deux, la troisième additionne les deux composantes. Les logits obtenus valent donc un, deux et trois. Leur nombre correspond ici aux trois candidats possibles.

Le softmax peut transformer ces logits en probabilités. Pour notre tableau, le premier candidat reçoit environ neuf pour cent. Le deuxième reçoit vingt-quatre virgule cinq pour cent. Le troisième reçoit soixante-six virgule cinq pour cent. Il s’agit cette fois d’une distribution sur des candidats de sortie, contrairement aux coefficients d’attention qui pondéraient des positions à l’intérieur du bloc.

Le service de génération peut encore modifier cette distribution selon ses réglages et ses contraintes. La 102 a déjà présenté le choix du prochain token ; nous n’allons pas le refaire. Ce qui compte ici, c’est de savoir où ses scores apparaissent et pourquoi ils sont le résultat d’une chaîne de transformations plutôt que le contenu direct d’une seule tête d’attention.

La table de sortie peut partager ou non certains paramètres avec l’embedding d’entrée. Ce choix dépend du modèle. La largeur interne, le nombre de lignes d’embedding et le nombre de candidats ne sont pas des noms différents pour une même quantité. Il faut lire les champs correspondant à chaque usage.

Nous avons maintenant un chemin complet, du vecteur d’une position aux logits, avec des zooms calculables. Pour le raccrocher à une architecture récente, nous allons lire une vraie configuration publiée. Elle montrera aussi pourquoi il serait trompeur de copier notre petit dessin classique sur toutes les couches d’un modèle moderne.

### Sources

- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.

## 11 — Lire une architecture actuelle sans lui imposer le dessin classique

La configuration publiée de Qwen3.8-27B indique, dans text_config : 64 blocs, 48 linear_attention et 16 full_attention ; hidden_size=5120 ; 24 têtes query, 4 têtes KV et head_dim=256 pour l’attention complète.

Ces champs ne suffisent pas à calculer tout le stockage d’un modèle hybride. Le nom d’implémentation interne est qwen3_5.

### Narration

Ouvrons la configuration publiée du modèle Qwen trois point huit, vingt-sept B. Nous utilisons ses champs techniques pour relier notre explication à une architecture disponible, pas pour établir un classement de qualité. Le fichier contient aussi une partie vision ; nous lisons ici la section du texte.

La largeur cachée vaut cinq mille cent vingt. Le modèle décrit soixante-quatre blocs de texte, mais ils ne sont pas tous identiques. La liste contient quarante-huit blocs d’attention linéaire et seize blocs d’attention complète. Nous ne pouvons donc pas dessiner soixante-quatre copies exactes de notre attention classique et supposer que nous avons décrit tout le modèle.

Les couches d’attention complète indiquent vingt-quatre têtes de query et quatre têtes de key et value. Le rapport est six queries pour un groupe de keys et values. La dimension de tête indiquée vaut deux cent cinquante-six. Ces nombres vont servir à calculer leur état, mais ils ne décrivent pas automatiquement celui des couches d’attention linéaire.

Un autre détail évite un raccourci. Vingt-quatre multiplié par deux cent cinquante-six donne six mille cent quarante-quatre, pas cinq mille cent vingt. La largeur cachée et la largeur de l’ensemble des têtes ne sont donc pas interchangeables dans cette configuration. Les projections permettent de passer entre ces espaces de dimensions différentes.

Le nom du modèle publié et le nom de sa classe d’implémentation peuvent aussi différer. Le fichier utilise une identité technique de la famille Qwen trois cinq. Il faut conserver cette information lorsque l’on vérifie le support du moteur, plutôt que déduire une architecture du seul nom commercial.

Cette lecture prépare les leçons suivantes. Pour dimensionner un cache ou charger un modèle, nous allons relever les bons champs et distinguer les types de blocs. Nous avons compris une base de calcul, mais une base n’est pas une autorisation de supposer que tous les modèles récents ont la même organisation.

### Sources

- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.
- [Grouped-query attention](https://arxiv.org/abs/2305.13245v3) — Recherche 2023 ; référence de mécanisme. Plusieurs têtes query partagent des têtes key/value ; le ratio dépend de la configuration.

## 12 — Relier les opérations au service d’inférence

Les matrices de paramètres restent disponibles pendant l’utilisation. Les vecteurs de travail dépendent de la requête ; les keys et values de certaines couches peuvent être conservées pour les étapes suivantes.

La 202 ouvre cette réutilisation pendant le prefill et le decode. La 203 distinguera les différentes occupations mémoire.

### Narration

Nous pouvons maintenant poser des questions plus précises à une infrastructure d’inférence. Lorsque le service répond, il applique des matrices de paramètres à des vecteurs, combine des informations et répète ces opérations dans les blocs. La machine doit fournir ces données aux unités de calcul au bon moment.

Les paramètres ne sont pas les vecteurs de travail de la requête. Les matrices de projection et les autres poids restent ceux du modèle utilisé. Les queries, keys, values et résultats intermédiaires dépendent des positions traitées et de leur contexte. Mélanger ces deux catégories ferait confondre taille du modèle et état d’une conversation.

Le masque causal rend une réutilisation possible. Lorsque le préfixe reste inchangé, ajouter une position future ne change pas les keys et values déjà calculées aux positions précédentes d’une couche causale classique. Un moteur peut donc les conserver pour éviter de les recalculer à chaque étape. C’est ce que conserve le KV cache, pour key value cache. Nous le verrons dans le moteur d’inférence.

Cela ne veut pas dire que la nouvelle position ne travaille plus. Elle a encore ses projections, son attention sur l’état accessible, ses transformations et les blocs à traverser. Et dans une architecture hybride, certains blocs conservent d’autres états. Nous allons donc calculer la mémoire avec les bonnes hypothèses, pas avec une formule supposée universelle.

Pour vérifier votre compréhension, partez d’un dessin de bloc et nommez ce qui mélange les positions, ce qui transforme les composantes et ce qui produit les candidats de sortie. Puis changez un nombre de têtes ou de dimensions et demandez quelles matrices doivent rester compatibles. Les exercices proposent de nouveaux nombres pour appliquer ce raisonnement.

La suite naturelle est la 202 : suivre un préfixe connu, produire le premier token, puis avancer pendant le decode. Nous verrons exactement ce que le moteur conserve et ce qu’il doit encore lire. Les calculs ouverts aujourd’hui deviendront alors des quantités de mémoire et des transferts qui expliquent des comportements observables du service.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.

## Exercices facultatifs

### Une ligne de largeur 3 est multipliée par une matrice 3×5. Quelle est la largeur de sortie ?

5

Les cinq colonnes donnent cinq composantes de sortie.

### Une key future a le plus grand score brut dans une attention causale. Que fait-on ?

On l’exclut avant de normaliser les positions autorisées.

La visibilité est une contrainte distincte du score.

### Trois blocs comportent chacun deux têtes. Quelles têtes partent des représentations initiales du premier bloc ?

Les deux du premier bloc ; les suivantes dépendent des sorties précédentes.

La profondeur impose une dépendance entre blocs, différente du parallélisme des têtes.

### On donne seulement la sortie de Wo, la projection d’attention. A-t-on la sortie complète du bloc ?

Non ; des additions et transformations peuvent encore suivre.

Il faut suivre l’ordre réel des opérations du bloc.

## Glossaire

- **Projection** : Multiplication de vecteurs par une matrice de paramètres ; dimensions à vérifier.
- **Query, key, value** : Trois projections utilisées pour calculer les scores d’attention puis combiner les values.
- **Produit scalaire** : Somme des produits de composantes de même rang.
- **Softmax** : Transformation de scores en coefficients positifs dont la somme vaut un.
- **Tête d’attention** : Un chemin de projections, scores et combinaison à l’intérieur d’un bloc.
- **RoPE** : Rotary Position Embedding : rotations de paires de composantes selon leur position.
- **Résiduel** : Addition d’une représentation et d’une transformation de mêmes dimensions.
- **RMSNorm** : Root Mean Square Normalization : normalisation fondée sur la racine de la moyenne des carrés, avec paramètres et stabilité numérique dans le modèle réel.
- **Logits** : Scores produits pour les candidats de sortie avant le choix de génération.
- **GQA** : Grouped-query attention : plusieurs têtes query partagent des têtes key/value.

## Registre des sources

- [Transformers — Text generation](https://huggingface.co/docs/transformers/main/en/llm_tutorial) — Documentation consultée le 3 décembre 2026. Génération d’une suite de texte ; les exemples chiffrés du cours ne sont pas des traces de modèle.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Article de 2017 ; référence de mécanisme, pas état des modèles de 2026. Principe de l’attention et du Transformer ; la leçon 201 approfondira les opérations.
- [Qwen3.8-27B — configuration publiée](https://huggingface.co/Qwen/Qwen3.8-27B/raw/main/config.json) — Documentation consultée le 3 décembre 2026. Configuration text_config : 64 blocs, 16 full_attention et 48 linear_attention ; largeur 5120, 24 têtes query et 4 KV dans les couches full attention. Identité technique interne qwen3_5 ; pas une description des modèles fermés.
- [RoFormer — Rotary Position Embedding](https://arxiv.org/abs/2104.09864v5) — Recherche 2021, révision 2023 ; mécanisme encore utilisé dans la configuration Qwen consultée. Rotation des queries et keys selon leur position ; notre quart de tour est un exemple de géométrie, pas un angle de modèle mesuré.
- [Root Mean Square Layer Normalization](https://arxiv.org/abs/1910.07467) — Recherche 2019 ; référence de mécanisme. Principe RMSNorm ; notre calcul sans epsilon ni gains appris est simplifié et explicitement délimité.
- [Grouped-query attention](https://arxiv.org/abs/2305.13245v3) — Recherche 2023 ; référence de mécanisme. Plusieurs têtes query partagent des têtes key/value ; le ratio dépend de la configuration.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Documentation consultée le 3 décembre 2026. Réutilisation des keys et values dans les blocs à attention causale ; les états des modèles hybrides demandent un calcul distinct.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
