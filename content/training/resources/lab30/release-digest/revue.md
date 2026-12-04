# 302 — revue et diagnostic

1. Les deux cas faibles (une publication, un brouillon) passent avec les quatre variantes préparées.
2. Les six cas renforcés ajoutent remplacement, retrait, republication et tri. Lire chaque attendu/observé dans variantes-resultats.json.
3. La variante filter_first garde une publication retirée. Réduire au couple published puis draft du même id ; le résultat attendu est vide.
4. Vérifier la première divergence avant de changer le rendu Markdown.
5. Compléter une remarque de revue : emplacement, cas reproductible, comportement attendu, contrôle proposé. Une opinion d’un deuxième agent ne vaut pas exécution du test.
6. Rejouer les tests sur la révision finale. Une capture de tests d’une ancienne révision ne couvre pas le code modifié après.

Les variantes isolent volontairement certains défauts. Elles ne représentent ni la production d’un modèle ni une mesure comparative de coding agents.
