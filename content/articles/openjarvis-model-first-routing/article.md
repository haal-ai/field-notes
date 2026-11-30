# OpenJarvis : choisir le modèle avant l'engine

## L'essentiel

- Test sur 20 questions (date des runs non indiquée dans la source ; dépôt OpenJarvis récupéré en état du 28 novembre 2026) : une route expérimentale testée, de type model-first, a coûté 2,4347 Copilot credits estimés, contre 5,7884 avec `Sol` seul.
- Les 20 questions se répartissent ainsi : 13 sur le modèle local, 6 sur `Luna`, 1 sur `Sol`. Les vérifications ciblées passent 15 sur 15.
- Ces crédits sont des estimations, pas de la facturation. L'écart n'est pas une économie contrôlée : les réponses n'ont pas la même longueur et la règle a été ajustée sur ces mêmes questions.
- Avant la révision de la règle, sur 3 tâches longues synthétiques, le router n'a jamais choisi le modèle acceptable le moins cher (0 sur 3). La règle révisée envoie ces tâches vers `Luna`, `Qwen` et `Qwen`. Les deux pages sources se contredisent sur ce point.

## Le modèle d'abord, l'engine ensuite

[OpenJarvis](https://github.com/open-jarvis/OpenJarvis) est un framework d'IA personnelle qui vise le local d'abord. Il s'appuie sur [Ollama](https://ollama.com/) pour faire tourner des modèles en local. Le test porte sur une route expérimentale : le router choisit le modèle, puis l'engine de ce modèle répond. OpenJarvis ne la fournit pas telle quelle : on n'a pas pu la confirmer dans le dépôt public.

![Deux ordres possibles : choisir l'engine puis le modèle, ou choisir le modèle puis son engine (local ou distant).](fig1.svg)

Source de la figure : [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) et [Ollama](https://ollama.com/).

Un seul modèle répond. Si la réponse est mauvaise, il n'y a pas de second essai sur un autre modèle.

## Une heuristic lisible

Le routing repose sur une heuristic écrite à la main. Elle vise à lire la consigne ; le texte joint est ignoré seulement quand la consigne est courte et que la tâche est de type source. Trois sorties : `Sol` pour le code à risque (extraction d'archives, surveillance complète de fichiers), `Luna` pour les outils et les tâches techniques moyennes, le modèle local `Qwen` pour le reste.

![Du prompt à l'un des trois modèles : la consigne est lue, le texte joint est ignoré si la consigne est courte et la tâche de type source.](fig2.svg)

Une règle simple se lit, se discute et se corrige. C'est son intérêt. Elle ne prouve rien sur la qualité en général.

## Le test : 20 questions

Les mêmes 20 questions sont posées à `Qwen`, `Luna` et `Sol`, et `Sol` seul sert de référence. La route révisée envoie 13 questions au modèle local, 6 à `Luna` et 1 à `Sol`. Les 15 vérifications ciblées de la route révisée passent, dont du code généré exécuté dans un dossier temporaire.

![Les 20 questions de la route révisée : 13 sur le modèle local, 6 sur Luna, 1 sur Sol. 15 vérifications ciblées sur 15 réussies.](fig3.svg)

Une règle a changé pendant le test. La question 19 est d'abord allée sur `Luna` et a échoué, puis la règle a été modifiée et la question a été rejouée sur `Sol`, où elle a réussi. La route a donc été ajustée sur ce jeu de questions : le risque de surajustement est réel.

## Ce que les crédits disent, et ne disent pas

Les Copilot credits sont calculés à partir des tokens comptés par le fournisseur et des tarifs utilisés par la source (un crédit vaut 0,01 $, d'après la [page des tarifs de GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)). Ce sont des estimations : ils excluent les réessais, les frais de cache et l'électricité du modèle local.

![Crédits estimés sur 20 questions : Sol seul 5,7884 ; route initiale 4,4956 ; route révisée 2,4347. Dans l'encadré, l'effet du routing à tokens égaux sur la route initiale : environ 0,9886 crédit, soit 18 %.](fig4.svg)

Source de la figure : [tarifs de GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing) pour l'unité de crédit ; les totaux viennent du test (date des runs non indiquée dans la source ; dépôt OpenJarvis récupéré en état du 28 novembre 2026).

Deux lectures à ne pas mélanger :

| Chiffre | Run | Ce qu'il montre |
|---|---|---|
| 5,7884 contre 2,4347 | `Sol` seul (run séparé), route révisée | Écart brut, réponses de longueurs différentes |
| 0,9886 crédit (18 %) | Route initiale | Même nombre de tokens, seuls les prix changent |

Seul le second chiffre est un calcul à tokens égaux, et il décrit la route initiale, pas la route révisée. Il ne prouve pas que `Sol` aurait répondu aussi bien à longueur égale. Côté temps, la route révisée est plus lente : 269,93 s au total, contre 214,41 s pour `Sol` seul.

## Les limites, en clair

Les tâches longues ont posé un problème avant la révision de la règle. Sur 3 tâches synthétiques, le router d'alors n'a choisi le modèle acceptable le moins cher dans aucun cas (0 sur 3). Un texte joint long gonflait le score de complexité. Une réécriture complète et une tâche de recherche recevaient 0,60 et partaient sur `Sol`, alors que la consigne seule vaudrait 0,16 et 0,12, donc le modèle local. Le résumé recevait 0,465 et allait sur `Luna`, alors que `Qwen` suffit. La règle révisée envoie la réécriture sur `Luna`, le résumé et la recherche sur `Qwen`. Une source présente cela comme une limite restante, l'autre comme corrigé : nous ne tranchons pas, et la règle révisée n'a pas été remesurée ici sur ces trois tâches.

![Mesuré (tokens, temps, 15 vérifications sur 15) contre estimé (crédits, hors réessais, cache et électricité), et la réserve sur les tâches longues : 0 sur 3 avant la révision.](fig5.svg)

D'autres limites s'ajoutent : échantillons petits, synthétiques et choisis à la main, pas de taux de réussite général, aucune garantie de fiabilité future. La fiabilité des modèles distants est un sujet à part : un test antérieur a montré deux erreurs HTTP 422 sur une question et des réponses coupées. Le test ne dit rien de l'énergie ni du temps de réponse par question.

Prochaine étape selon l'une des sources : séparer la tâche du matériel joint dans la règle de classement. La révision traite déjà une partie du problème.

## Sources

- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) : dépôt public, framework d'IA personnelle local d'abord.
- [Ollama](https://ollama.com/) : exécution de modèles en local.
- [Modèles et tarifs de GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing) : unité de crédit et prix par million de tokens.
