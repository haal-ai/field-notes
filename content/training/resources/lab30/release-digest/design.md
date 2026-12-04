# Conception minimale

- select_releases valide puis retient les dernières occurrences ; filtre et trie.
- render_report produit un texte sans effet de fichier.
- save_report calcule le texte, écrit dans un fichier voisin puis remplace la cible.
- Les tests construisent leurs attentes à partir des règles, sans rappeler le sélecteur pour calculer l’oracle.

Traçabilité : dernière occurrence → cas de remplacement et de retrait ; validation complète → ancienne ligne invalide ; tri → entrées désordonnées et R10/R2 ; pas de mutation → copie comparée ; sauvegarde → fichier final et cible préservée sur entrée invalide.

Risque principal du petit cas : une variante peut produire le bon nombre de lignes avec les mauvais identifiants ou garder une publication retirée. Les tests doivent comparer id, version, source et ordre, pas seulement len().
