# Lire un classement de modèles avec prudence

## L'essentiel

- Un petit benchmark aide à établir une shortlist de modèles pour une tâche donnée.
- Il ne suffit pas pour décider : il faut le vérifier avec un benchmark indépendant et statistiquement valide, avec la même méthode et le même index.
- Ici, deux tâches seulement, une livraison observée par réglage, des juges IA. Fiabilité et steerability ne sont pas mesurées.

## Deux tâches, un même classement

Le rapport pose une question : un benchmark simple peut-il indiquer la performance d'un LLM ? Il compare 19 réglages (dont Auto, une politique de routage) sur deux tâches. Les deux classements restent séparés.

- Writing : écrire un article technique en français à partir d'un brief anglais sur un outil, brief qui contient des erreurs factuelles connues.
- Coding : ajouter une mesure optionnelle de code dupliqué à un outil d'analyse de projets Python, dans un cas de coding réel.

Deux juges IA notent à l'aveugle chaque livraison sur 100. Un troisième juge intervient seulement si l'écart dépasse 5 points. Le score final est la moyenne de deux notes, ou la médiane de trois.

![Pipeline de classement : brief identique, run de l'auteur dans un espace propre, deux juges IA à l'aveugle, troisième juge si l'écart dépasse 5 points, qualité sur 100, seuil de qualité, index d'efficacité, shortlist.](fig1.svg)

Source de la figure : [RANKING.md du dépôt public](https://github.com/haal-ai/model-benchmark).

La matrice suivante reprend la méthode étape par étape : ce qui entre, ce qui sort, et ce qui peut écarter un run.

| Étape | Entrée | Sortie | Ce qui écarte un run |
|---|---|---|---|
| 1. Livrer | Même brief | Article ou modification de code | Pas de livraison : noté à part, sans zéro |
| 2. Juger | Livraisons anonymes | Deux notes sur 100 (trois si écart > 5) | Rien : à 5 pile, on garde les deux |
| 3. Seuils | Meilleur score | Trois seuils de qualité | Égalité exacte : ne qualifie pas |
| 4. Index | Qualité, credits, tokens, durée | Index sur 100 | Mesure absente ou nulle : pas d'index |

Lecture : la qualité fixe les seuils (étape 3), que les zones combinent avec des plafonds de ressources et des planchers d'index ; l'index (étape 4) est le seul à réunir qualité, credits, weighted tokens et durée en un score.

En bref : la qualité est notée d'abord. L'efficacité ne sert qu'ensuite, pour ordonner les runs.

## Qualité d'abord, efficacité ensuite

Un run rapide dont la sortie est inutilisable ne vaut rien : c'est de la useless efficiency. On vérifie donc d'abord la qualité. Puis le final efficiency index (sur 100) combine la qualité et trois ressources : les credits (unités relatives de la plateforme, pas une monnaie), les weighted tokens et la durée.

![Formule du final efficiency index : 0.50 qualité, 0.30 qualité par credit, 0.15 qualité par weighted token, 0.05 qualité par seconde. Weighted tokens = 0.10 × (entrée non cachée + cache reads + création de cache) + 0.90 × sortie.](fig2.svg)

Source de la figure : [RANKING.md du dépôt public](https://github.com/haal-ai/model-benchmark).

Pour chaque ressource, on divise la qualité par les unités utilisées. Le meilleur ratio des runs éligibles de la tâche vaut alors 100 : c'est la normalisation. Voici l'index de trois runs Writing. Les valeurs normalisées sont recalculées à partir des tableaux du dépôt public avec la formule publiée. L'index additionne 0.50 × qualité, 0.30 × par credit, 0.15 × par weighted token et 0.05 × par seconde.

| Terme | `deepseek-v4.1-flash-1017` | `gpt-6.1-sol` | `nemotron-3.5-super` |
|---|---|---|---|
| Qualité | 84.00 | 81.00 | 47.00 |
| Par credit, normalisé | 72.52 | 30.28 | 100.00 |
| Par token, normalisé | 8.06 | 100.00 | 14.64 |
| Par seconde, normalisé | 47.18 | 43.64 | 69.63 |
| Somme des quatre parts | 42.00 + 21.76 + 1.21 + 2.36 = 67.33 | 40.50 + 9.08 + 15.00 + 2.18 = 66.76 | 23.50 + 30.00 + 2.20 + 3.48 = 59.18 |
| Index publié | 67.32 | 66.77 | 59.18 |

Lecture : `nemotron-3.5-super` a le meilleur ratio par credit (100.00) et un index de 59.18, mais une qualité de 47.00 contre 84.00 : l'index seul ne dit rien de la qualité. Les écarts de 0.01 viennent des arrondis : l'index publié est calculé sans arrondir. Les parts sont calculées à partir des valeurs normalisées arrondies ; l'index publié utilise les valeurs non arrondies (67.3230 pour `deepseek-v4.1-flash-1017`).

En bref : la moitié de l'index est la qualité. L'index ne compte ni retries, ni reprises humaines, ni appels des juges.

## Les résultats

Les seuils de qualité partent du meilleur score de chaque tâche. Un run est « Top » s'il dépasse le seuil, « Lower » s'il est au seuil ou en dessous. Les percentiles (25e, 50e, 75e) fixent les plafonds de ressources et les planchers d'index.

| Cas | Meilleure qualité (/100) | Meilleur final efficiency index (/100) |
|---|---|---|
| Writing (18 runs classés) | `deepseek-v4.1-flash-1017` (84.00) | `deepseek-v4.1-flash-1017` (67.32) |
| Coding (17 runs classés) | `gpt-6.2-sol` (97.75) | `deepseek-v4.1-flash-1017` (83.82) |

![Résultats Writing et Coding : qualité et index de chaque modèle, avec deepseek-v4.1-flash-1017 et gpt-6.2-sol mis en avant.](fig3.svg)

Source de la figure : [rapport v3 du dépôt public](https://github.com/haal-ai/model-benchmark).

Pour entrer dans la zone Top quality d'une ressource en Writing, un run doit dépasser 75.6 de qualité (90 % de 84.00) et rester au plafond ou en dessous du 25e percentile : 78,807.25 credits, 51,919.925 weighted tokens ou 144.25 secondes.

| Run Writing | Qualité > 75.6 | Au plafond ou en dessous | Résultat |
|---|---|---|---|
| `deepseek-v4.1-flash-1017` | oui (84.00) | credits (35,424) | Top quality en credits |
| `gpt-6.1-sol` | oui (81.00) | weighted tokens (17,307) | Top quality en weighted tokens |
| `gpt-6.2-sol` | oui (78.00) | weighted tokens (49,618) | Top quality en weighted tokens |
| `nemotron-3.5-super` | non (47.00) | credits (14,373), durée (80 s) | Exclu : qualité insuffisante |
| `auto` | non (75.00) | sans objet | Hors comparaison : politique de routage |

Lecture : aucun run Writing n'est sous les trois plafonds à la fois, et aucun ne passe le plafond de durée en Top quality. La qualité est un filtre, pas un critère parmi d'autres.

En bref : l'écart entre les 6 meilleurs scores est de 13.00 points en Writing et de 3.00 points en Coding. C'est un résultat pour ces tâches, pas une mesure de la difficulté d'un domaine. La corrélation de rang (Spearman) entre les deux cas est de 0.64 : on garde deux classements.

## Un index élevé n'est pas une décision

En Coding, `deepseek-v4.1-flash-1017` a l'index le plus haut (83.82) mais une qualité de 93.25. Il passe Good enough (> 92.8625), pas Top quality (> 95.795). Il a aussi échoué à la vérification de calibration non-défaut. Seuls `gpt-6.2-sol` et `gpt-6.1-sol` atteignent le plancher d'index de la zone Top quality.

![Coding, qualité contre index : trois zones imbriquées. Acceptable : qualité > 87.975 et index ≥ 54.149. Good enough : > 92.8625 et ≥ 56.283. Top quality : > 95.795 et ≥ 64.475. Le point à 83.82 est hors de la zone Top quality.](fig4.svg)

Source de la figure : [rapport v3 du dépôt public](https://github.com/haal-ai/model-benchmark).

En bref : 13 modifications de code sur 17 passent les 33 tests existants et les 22 tests cachés. Passer un seuil n'établit ni un comportement équivalent, ni qu'une modification de code est prête à fusionner.

## La limite du rapport

Les résultats viennent de l'auteur du benchmark : juges IA, une seule livraison par réglage et par tâche. Aucun n'est une mesure indépendante. Les scores principaux incluent des auto-évaluations ; en Coding, sans elles, le leader change. Le réglage d'effort de qwen3.8-max est `xhigh`, faute de `high` : la comparaison n'est pas identique.

La matrice suivante sépare ce que le rapport mesure de ce qu'il laisse de côté.

| Le benchmark mesure | Il ne mesure pas | Pourquoi |
|---|---|---|
| La qualité d'une livraison, notée par deux juges IA | La fiabilité : la fréquence d'une livraison acceptable | Une seule livraison par réglage et par tâche |
| Credits, weighted tokens et durée du premier run | Retries, reprises humaines, appels des juges | L'index ne reflète pas le coût réel |
| Writing et Coding | Recherche, analyse de données | Non testés |
| 33 tests existants et 22 tests cachés | Le fait d'être prêt à fusionner | 13 modifications sur 17 passent tout |
| Une consommation en tokens et en temps | L'énergie, les émissions, la steerability | Non mesurées : tokens et temps ne sont pas de l'énergie |

Lecture : chaque ligne explique pourquoi la shortlist n'est pas une décision d'usage.

La vérification indépendante doit :

- prendre des tâches représentatives ;
- répéter chaque réglage dans des conditions comparables ;
- rapporter l'incertitude des écarts de score ;
- compter les non-livraisons et les reprises.

![Boucle de validation : petit benchmark, shortlist pour une tâche, vérification indépendante et statistiquement valide, décision d'usage. À côté : fiabilité et steerability, non mesurées.](fig5.svg)

Source de la figure : [rapport v3 du dépôt public](https://github.com/haal-ai/model-benchmark).

En bref : traitez le classement comme un point de départ. Le dépôt public permet un rejeu hors ligne des résultats sauvegardés (`python3 -B tools/replay.py`). Il ne relance aucun modèle. Les runs ont utilisé Factory Droid CLI ; un autre outil peut donner d'autres résultats. La date des runs n'est pas précisée.

## Sources

- [Dépôt public : rapport, RANKING.md, rejeu hors ligne, preuves](https://github.com/haal-ai/model-benchmark)
