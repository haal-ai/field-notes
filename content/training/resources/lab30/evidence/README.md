# 303 — retrouver les bonnes preuves

1. Lire documents.json : cinq documents inventés, avec projet, statut, autorisation et vecteur.
2. Lancer `python3 check_evidence.py` et ouvrir resultats.json.
3. Examiner le filtrage des droits et du projet AVANT le classement. Les vecteurs sont inventés, pas calculés par un modèle d’embeddings.
4. Sans filtre current, les deux premiers résultats comprennent l’ancien guide : seulement un des deux supports nécessaires est présent. Avec le filtre, A-v2 et P-v1 sont retenus.
5. Lire les deux passages : A-v2 soutient sept jours ; P-v1 soutient la validation humaine avant publication. Une bonne durée accompagnée de la référence A-v1, qui dit trente jours, est refusée par le vérificateur de cette fixture.
6. Dans une instance Crew de démonstration seulement : Customize → Knowledge → Sources ; choisir explicitement un petit corpus autorisé, suivre l’ingestion puis tester la recherche. Vérifier Settings avant toute surveillance ou ingestion automatique. Aucune source n’a été ajoutée à votre Crew par ce cours.

Le checker vérifie des paires exactes préparées ; ce n’est pas une preuve sémantique générale. Le reranking ne décide ni les droits ni l’autorité d’une source. Enregistrer un Artefact ne garantit pas son indexation automatique.
