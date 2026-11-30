# Un modèle local peut-il rédiger un guide français à partir d'un README anglais ?

## L'essentiel

- Rédiger un guide à partir d'un texte source est une tâche courante, y compris pour les modèles habituels. Ce pilote ne les compare pas à un modèle local.
- Ce qu'il montre : un modèle local, `gemma4:26b` servi par Ollama, a produit un brouillon structuré en 57,943 s, soit environ une minute.
- Mais obtenir un résultat cohérent demande d'insister : 1 job sur 5 seulement a abouti, et ce succès est limite (329 mots visibles, sous le minimum de 400).
- Verdict : un générateur de brouillon sous surveillance, pas un outil sans surveillance. Une personne relit et répare.
- Un seul modèle, une seule source, cinq jobs. Ce n'est pas une statistique sur les modèles locaux.

## Le test

Rédiger un guide à partir d'un texte source est une tâche courante, y compris pour les modèles habituels. Le pilote ne les compare pas : il regarde seulement ce qu'il faut pour qu'un modèle local la mène à bien, avec un résultat cohérent. Il faut beaucoup insister.

Le modèle a reçu le README anglais d'OpenEnv. Il devait écrire un nouveau guide en français, pas une traduction mot à mot. OpenEnv n'est ici que le texte à traduire : le test ne porte pas sur OpenEnv (voir la note « OpenEnv : un standard pour décrire l'environnement d'un agent »).

![Du README au brouillon : un README anglais, une consigne avec un format strict, un appel unique au modèle local sans outils, puis une vérification automatique qui accepte ou rejette le brouillon.](fig1.svg)

Source de la figure : méthode du pilote ; [Ollama](https://ollama.com/).

L'appel est unique, sans outils, par une OpenAI-compatible API. Réglages : temperature 0, reasoning effort désactivé, max_tokens à 8192. Le modèle est de type MoE, avec 3,8 milliards d'active parameters selon la [fiche Ollama](https://ollama.com/library/gemma4) (chiffre du fournisseur).

## Un format strict

La consigne impose six blocs, dans l'ordre. Une vérification automatique les vérifie. Elle rejette tout texte hors de 400 à 600 mots visibles.

![Le format imposé : titre Markdown, « L'essentiel » avec au moins 2 puces, au moins 2 sections explicatives, une idée de figure avec légende et texte alternatif, « Limites », « Sources ». À côté, les règles vérifiées : au moins 6 sections, des liens à côté des affirmations, aucune URL inventée, 400 à 600 mots.](fig2.svg)

Source de la figure : consigne et vérification du pilote.

Cette vérification est stricte et propre au format testé. Un échec ne prouve donc pas un mauvais texte.

## Cinq jobs, un succès

Les cinq jobs partent de la même source et des mêmes faits.

![Cinq pastilles : le job 01 est terminé, en 57,943 s, avec un résultat limite. Les jobs 02 à 05 échouent : tokens de sortie épuisés (02), citations (03 et 04), hors plage de mots (05).](fig3.svg)

Source de la figure : résultats du pilote (tableau plus bas).

| Job | Statut | Mots visibles | Raison d'échec |
|---|---|---:|---|
| 01 | terminé | 329 | aucune enregistrée ; cas limite |
| 02 | échoué | non enregistré | tokens de sortie épuisés |
| 03 | échoué | non enregistré | motif de citation (à côté des affirmations / Sources) manquant |
| 04 | échoué | 440 | même motif de citation |
| 05 | échoué | 382 | hors de 400 à 600 mots |

Seul le job 01 a une durée enregistrée. Les jobs échoués ne gardent ni durée ni modèle : aucune comparaison de vitesse n'est possible.

## Le seul succès est sous la plage

Le job 01 est « terminé » et son empreinte SHA-256 est valide. Pourtant, avec la vérification actuelle, il compte 329 mots visibles. Il serait sous la plage de 400 à 600 mots de la vérification actuelle.

![Axe de 0 à 600 mots. Zone acceptée : 400 à 600. Points : 329 (job 01, sous la zone), 382 (job 05, sous la zone), 440 (job 04, dans la zone mais rejeté sur les citations). Les jobs 02 et 03 n'ont pas de compte.](fig4.svg)

Source de la figure : résultats du pilote.

Le modèle atteint donc parfois la bonne longueur (440 mots). Il rate alors le motif de citation, ou il s'arrête à la limite de tokens.

Le brouillon réussi est un Markdown structuré, avec toutes les sections demandées. Il sépare les affirmations du projet des tests indépendants. Il ne présente pas OpenEnv comme une garantie de sécurité. Aucune évaluation humaine du français ni de la fidélité au README n'est rapportée : on ne peut pas la déduire de ce test.

## Un brouillon, pas une publication

![Trois étapes : le brouillon du modèle local, la relecture et la réparation par une personne, puis la page. Le modèle ne publie jamais seul.](fig5.svg)

Source de la figure : conclusion du pilote.

Un modèle local peut produire un brouillon structuré en environ une minute (57,943 s pour le seul job terminé). Mais obtenir un résultat cohérent a demandé d'insister : 1 job sur 5 a abouti, et de justesse. C'est donc un générateur de brouillon sous surveillance, pas un outil sans surveillance. La réparation, humaine ou automatique, reste nécessaire.

Ce test ne compare pas le modèle local aux modèles habituels : il ne dit pas lesquels font mieux ou moins bien.

## Limites

- Un modèle, une source, une consigne, cinq jobs. « 1 sur 5 » décrit ce test, pas les modèles locaux en général.
- Hypothèse, non testée : la fiche du modèle recommande temperature 1.0, alors que le test utilise 0. Un autre réglage pourrait changer les taux.
- Le matériel n'est pas connu : rien sur la vitesse relative à une machine.
- Date du test non indiquée dans la source.

## Sources

- [Ollama](https://ollama.com/) : exécution de modèles en local.
- [Fiche du modèle gemma4 sur Ollama](https://ollama.com/library/gemma4) : taille, architecture MoE et réglages recommandés (chiffres du fournisseur, non indépendants).
- [Dépôt OpenEnv](https://github.com/openenv/OpenEnv) : licence BSD 3-Clause ; le projet indique être en développement précoce.
- [Catalogue d'environnements OpenEnv](https://openenv.github.io/OpenEnv/main/environments).
