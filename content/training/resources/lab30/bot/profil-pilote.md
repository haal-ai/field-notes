# 304 — préparer un bot de démonstration

## Avant toute création

- Instance de démonstration autorisée, propriétaire et borne de consommation.
- Corpus fictif, dossier de brouillons et outils nécessaires identifiés.
- But : préparer un brouillon quotidien du rapport alpha, avec références et erreurs ; aucun message externe.
- Harness et modèle choisis. Contrôler le mode de permissions réel : la documentation consultée indique Trust comme mode initial des nouveaux bots. Un workspace/worktree n’est pas une isolation des fichiers.

## Parcours facultatif dans Crew

1. Lire la documentation Set up a bot et les libellés de votre version.
2. Créer un bot de démonstration avec un nom distinct et le but ci-dessus. Il commence avec son contexte propre : fournir le brief et les fichiers, pas « fais comme dans mon ancien chat ».
3. Dans son profil, vérifier Profile, moteur, outils et permissions ; fournir seulement les données de l’essai.
4. Lancer une tâche manuelle. Retrouver Sessions, le brouillon, les entrées et les erreurs. Aucun planning n’est nécessaire pour ce premier essai.
5. Seulement si la récurrence est utile : dans Schedules, choisir une tâche explicite, l’horaire et le fuseau. Heartbeat et les check-ins de Goals ont leurs propres rôles et réglages. Les identifier séparément.
6. Observer un réveil ; vérifier si un second signal représente le même travail ou une nouvelle édition. La simulation replay_bot.py donne le contrat attendu ; elle ne prouve pas ce comportement dans votre gateway.
7. À l’arrêt : désactiver les déclenchements futurs, traiter les sessions en cours, puis qualifier les retours tardifs et les fichiers persistants. Fresh start seul ne désactive pas tous les schedules et workers.
8. Relire le compte rendu avec une autre personne, exporter les preuves utiles et fermer les ressources de test.

## Rejeu sans agent

`python3 replay_bot.py` : doublon regroupé ; nouvelle tentative après échec ; ancien résultat tardif tenu à part ; arrêt empêchant un brouillon tardif. Le test de fuseau montre deux instants UTC distincts affichés à02:30 Europe/Paris le25octobre2026. Ce n’est pas un test de reprise du gateway.

## Compte rendu

- Version Crew / moteur / modèle :
- Réglages réellement appliqués :
- Résultats observés / fichiers :
- Ce qui a seulement été simulé :
- Déclenchements encore actifs après l’essai :
- Limites ou accès manquants :
