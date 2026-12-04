# 306 — découverte d’une capacité louée

Aucune ressource n’a été louée pour le cours. Remplir cette fiche avec le fournisseur et les responsables internes avant de lancer un essai payant.

- Usage et données autorisées, destinataires, responsable et budget :
- Offre exacte aujourd’hui : modèle déjà servi, conteneur personnalisé ou autre ?
- Produit / région / compte / quota / disponibilité GPU réellement confirmés :
- Modèle exact, révision, licence, tokenizer, format et précision des poids :
- Moteur et version compatibles, image et digest, support et maintenance :
- Mémoire pour poids, états, buffers et simultanéité ; estimation puis mesure :
- Routes de prédiction et de santé, port, démarrage, readiness et première tâche acceptée :
- Identités, rôles, accès privés/réseau, secrets, stockage des poids et journaux :
- Traitement, région, conservation et suppression des données :
- Chemin de gateway, fonctions d’API réellement nécessaires, streaming/outils :
- Politique par usage, limites, compteurs, repli et destinations autorisées :
- Tâches et seuils fixés avant essai ; charge et mesures de qualité/délais :
- Coût calcul, temps alloué au repos, stockage, transferts, observation et exploitation :
- Démarrage, arrêt, suppression et ressources qui restent facturées :
- Relais, export, reprise et preuve finale de fermeture :

Un conteneur supporté ne vaut pas approbation automatique d’une révision GLM ni garantie de GPU disponible. La documentation Google liée dans le cours peut afficher le nom actuel de son offre après redirection ; confirmer le produit contractuel utilisé par votre organisation.

## Laboratoire de contrat

`python3 pilot.py` : clés fictives, politiques alpha/privé, replis A/B et bornes d’opérations. Les sorties ne sont pas produites par un modèle. A=10/10 et B=8/10 pour un seuil d’exercice9/10. Ne pas les utiliser comme un classement de fournisseurs ou un débit matériel.

## Passage à une destination réelle

Remplacer un adaptateur dans une copie seulement après autorisation de l’environnement. Garder les tâches, la politique et les refus attendus. Commencer petit, relever les versions, observer démarrage et erreurs, puis augmenter le trafic défini. Aucune commande d’allocation payante n’est lancée par le laboratoire.
