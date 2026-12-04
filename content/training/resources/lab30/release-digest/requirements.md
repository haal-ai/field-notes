# Besoin et critères — rapport de versions

## But

À partir d’une liste de lignes fictives, produire un rapport Markdown déterministe des publications actuellement retenues. Pas de modèle, de lecture réseau ni de publication externe.

## Règles

1. L’entrée est une liste d’objets. Chaque ligne a id, version, source et state : chaînes non vides. Les états admis sont published et draft. Toutes les lignes sont validées, même une ancienne occurrence remplacée ensuite. Une ligne invalide refuse tout le document.
2. L’ordre de la liste définit la chronologie. Pour chaque id, garder sa dernière occurrence. Aucune comparaison de numéro de version ou de date.
3. Filtrer ensuite les dernières occurrences en published. Une dernière occurrence draft retire donc l’identifiant du rapport.
4. Trier textuellement par id ; R10 est avant R2. Ne pas modifier l’entrée.
5. Écrire le titre `# Rapport de versions`, puis les lignes `- id | version | source`. Si rien n’est publié : `Aucune version publiée.`. Le fichier se termine par un saut de ligne.
6. Pour save_report, valider et calculer avant de remplacer le fichier. Une entrée invalide doit préserver le contenu existant. Ce chemin avec fichier temporaire n’est pas une garantie complète de transaction durable.

## Exemple de référence

`input.json` contient R1 publié1.0, R2 brouillon0.8, R1 publié1.1, R3 publié2.0. `report.md` doit contenir R1 1.1 doc-A-v2 et R3 2.0 doc-C-v1, dans cet ordre. Les sources sont des identifiants fictifs ; elles ne sont pas téléchargées.

## Cas indispensable de retrait

Une publication suivie d’un brouillon du même id ne doit laisser aucune publication de cet id. Filtrer avant de garder la dernière occurrence viole cette règle.

## Hors périmètre

Sanitisation générale de tout Markdown externe, schémas de versions sémantiques, dates, source réelle, authentification, concurrence multi-processus, durabilité après panne. Les données fournies sont contrôlées pour l’exercice.
