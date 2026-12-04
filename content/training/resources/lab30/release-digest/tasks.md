# Tâches et preuves

1. Lire le contrat et écrire le résultat attendu avant de lire l’implémentation.
2. Exécuter `python3 -m unittest -v test_release_digest.py` dans ce dossier.
3. Exécuter `python3 release_digest.py input.json report.md` ; comparer au contrat.
4. Exécuter `python3 compare_variants.py` ; inspecter variantes-resultats.json.
5. Ajouter une exigence de total des publications dans une copie. Écrire d’abord le cas vide, le cas avec retrait et le résultat exact.
6. Modifier le minimum de code ; rejouer les contrôles affectés et les régressions.
7. Conserver exigences, diff, tests et résultat sous la même version. Identifier ce qui n’a pas été testé.

Brief possible dans une session de démonstration Kiro Crew : « Lis requirements.md, design.md et tasks.md. Propose un plan pour ajouter le total au rapport. Garde les entrées et les effets de fichier bornés au dossier de l’exercice. Commence par les exemples attendus. » Vérifier les droits effectifs du harness avant un essai. Aucun agent n’a été lancé par la construction de ce laboratoire.
