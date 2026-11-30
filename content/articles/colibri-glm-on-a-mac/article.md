# Un gros modèle sur un Mac de 48 Gio : possible, pas encore pratique

## L'essentiel

- Un test de `GLM-5.3-Flash`, un MoE de classe 321B, tourne sur un Mac de 48 Gio de mémoire unifiée avec Colibri v2.2.0 (build Metal). La date du test n'est pas connue ; c'est un test local, non publié.
- Le modèle pèse 194,73 Go sur disque. Le decoding court mesuré : 1,189 tok/s.
- Un article en français plus un SVG a pris environ 71,5 minutes.
- Verdict : possible, pas encore pratique, pour ce Mac et cet usage.

Un seul test, une machine, un run court. Le reste de la page sépare ce qui est mesuré, calculé ou attendu.

## Ce que le test a vérifié

Le moteur est présenté dans la note « Colibri : un moteur d'inférence qui lit les experts sur disque ». Le router et le top-k sont expliqués dans « MoE : comment un token choisit ses experts ». Ici, seulement le test.

Colibri est ici la couche modèle : un moteur d'inférence local.

Versions : le test `GLM-5.3-Flash` a tourné sur Colibri v2.2.0. L'explication de fond a été testée sur v2.1.0.

## Tenir en mémoire ? Non, parcourir

Le modèle fait environ 3,8 fois la mémoire de la machine. Il ne peut pas être chargé en entier.

![Barres comparées : 194,73 Go de modèle sur disque contre 48 Gio de mémoire unifiée (51,5 Go). Une petite tranche marque la partie résidente, environ 12 Go de weights en int4 selon la doc du projet (autre machine).](fig1.svg)

Source de la figure : test ; [doc GLM-5.3-Flash v2.2.0](https://github.com/JustVugg/colibri/blob/v2.2.0/docs/glm53-flash.md). Le ratio est un calcul. Les 12 Go résidents sont mesurés par la doc sur une autre machine.

Conclusion : le modèle n'est pas chargé, il est parcouru.

## La partie dense en RAM, les experts sur SSD

Colibri garde la partie dense en RAM. Les experts routés restent sur le SSD. Un hit reste en RAM ; un miss descend lire le SSD.

![Trois zones : RAM (partie dense et expert cache), SSD (experts froids). Le router désigne un expert : en cas de hit il est servi par la RAM, en cas de miss il est lu sur le SSD. Même modèle, même résultat : seule la vitesse change (affirmation du projet).](fig2.svg)

Source de la figure : [dépôt Colibri](https://github.com/JustVugg/colibri) ; explication de fond testée sur v2.1.0.

Conclusion : l'emplacement des weights change la vitesse, pas le modèle. Cette phrase est celle du projet, la page ne l'a pas vérifiée.

## Ce que coûte un token

Le run direct court : 48 tokens en 40,4 s. Le moteur a lu 205 938 229 248 octets d'experts, selon son compteur, pour les produire.

![Un token : le router choisit 8 experts dans chacune des 42 couches éparses. Maximum théorique à froid, selon la doc : environ 4,8 Go par token. Compteur du moteur : 205 938 229 248 octets d'experts lus pour 48 tokens, soit environ 4,29 Go par token (calcul). Résultat : 1,189 tok/s en decoding.](fig3.svg)

Source de la figure : test ; [doc GLM-5.3-Flash v2.2.0](https://github.com/JustVugg/colibri/blob/v2.2.0/docs/glm53-flash.md). Les 4,8 Go (42 × 8 × 14,2 Mo) sont un maximum théorique, pas une mesure.

Conclusion : environ 206 Go lus pour 48 tokens, un peu plus que la taille du modèle (≈ 1,06 ×, calcul). Le SSD est le goulot. Le compteur peut inclure des lectures servies par le cache de pages du système : non confirmé.

## Quelle vitesse, comparée à quoi ?

Les trois barres concernent des modèles différents. Elles ne se comparent pas à égalité.

![Trois barres séparées. Qwen3.6-35B-A3B, 23 Go, tout en RAM : environ 7 tok/s (mesure locale non publique). Modèle GLM de 194,73 Go : 1,189 tok/s (mesuré). GLM-5.3, 419 Go : 1 à 2 tok/s, en pointillé, non confirmé publiquement, attendu, non mesuré.](fig4.svg)

Source de la figure : test local, non publié, pour `GLM-5.3-Flash`. Les 7 tok/s (Qwen3.6-35B-A3B, mesure locale sur v2.1.0) et l'attente de 419 Go à 1 à 2 tok/s (GLM-5.3, non mesurée, non confirmée publiquement) viennent du rapport d'origine, pas d'une page publique. La [page benchmarks v2.2.0](https://github.com/JustVugg/colibri/blob/v2.2.0/docs/benchmarks.md) (consultée le 2026-11-30) ne source ni l'un ni l'autre.

Conclusion : tout en RAM, un MoE de 35B va bien plus vite. Quand les experts viennent du SSD, le modèle de 321B tombe à environ 1 tok/s. La doc du projet dit « pas rapide » pour un modèle de classe frontière : le ralentissement vaut surtout pour les très gros modèles.

## 71,5 minutes pour un article

La tâche : un article en français et une figure SVG, servis en streaming.

![Frise : chargement 14,5 s et prefill de 10 tokens 8,2 s (run court, pas l'article) ; article et SVG en 4 292,4 s, soit environ 71,5 minutes. Résultat : 6 680 caractères de contenu, dont environ 4 100 d'article et 2 500 de SVG, environ 276 mots visibles. Annotation : environ 406 s pour répondre « ok » via le harness d'agent.](fig5.svg)

Source de la figure : test. Les minutes sont un calcul (4 292,4 / 60 = 71,54).

Conclusion : le SVG est valide, mais le texte est sous la longueur demandée. Le test montre que le modèle produit, pas que le résultat est bon. Aucune mesure de qualité en int4 streamé n'a été faite. Les 406 s viennent du harness, qui envoie environ 829 tokens de prompt d'abord, pas du moteur seul.

## Ce qu'il faut retenir

- Mesuré : 194,73 Go sur disque, 48 Gio, 1,189 tok/s, environ 71,5 minutes.
- Attendu, non mesuré : GLM-5.3 à 1 à 2 tok/s, non confirmé publiquement.
- Limites : une machine, un run court, pas de variance. Colibri évolue vite : valable pour v2.2.0.

Possible, pas encore pratique.

## Sources

- [Colibri, dépôt](https://github.com/JustVugg/colibri) ; [releases](https://github.com/JustVugg/colibri/releases)
- [Benchmarks v2.2.0](https://github.com/JustVugg/colibri/blob/v2.2.0/docs/benchmarks.md)
- [GLM-5.3-Flash dans Colibri v2.2.0](https://github.com/JustVugg/colibri/blob/v2.2.0/docs/glm53-flash.md)
- [PR « feat(glm53): add Metal routed MoE acceleration »](https://github.com/JustVugg/colibri/pull/1462) : fusionnée le 13 septembre 2026.
