# Travail demandé

Dans total.py, faire lever ValueError par total_centimes dès qu’une ligne contient une quantity négative.

## Résultats attendus

- Deux lignes : 1000 centimes × 3, puis 250 centimes × 2 → total 3500 centimes.
- Commande vide → 0.
- Quantité zéro → acceptée ; montant de la ligne égal à 0.
- Quantité négative → ValueError, même si d’autres lignes annulent le montant.
- La liste et les dictionnaires d’entrée ne sont pas modifiés.

## Limites de ce travail

Les prix sont fournis en centimes et les quantités sont des entiers selon le contrat d’entrée du laboratoire. Ne pas ajouter de règle sur les prix ou de traitement des types dans ce changement. Conserver le nom de la fonction et son résultat entier.

## Déroulement dans Kiro Crew

1. Copier le dossier initial dans un dossier de travail à vous. Choisir ce dossier comme projet de la session.
2. Demander de lire total.py et test_total.py, puis de reformuler le changement et les cas à préserver.
3. Examiner le plan court et les opérations proposées avant de les lancer.
4. Ajouter les cas manquants, observer leur échec sur le code actuel, puis faire la petite modification.
5. Lancer python3 -m unittest -v. Sur Windows, utiliser py -m unittest -v si c’est le nom de votre commande Python.
6. Lire le diff et le résultat des tests. La publication ou le push ne font pas partie de cet exercice.

Les dossiers avec-tests, proposition-incorrecte, proposition-total et corrige permettent de comparer ou de reprendre à une étape précise. Les échanges et décisions d’agent du cours sont des exemples guidés. Les tests Python fournis ont réellement été exécutés pour préparer les résultats.
