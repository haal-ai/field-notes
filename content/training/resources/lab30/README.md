# Laboratoire 30x — pratiquer et garder les preuves

Édition du 3 décembre 2026. Pour ingénieurs et développeurs. Exercices facultatifs, en complément des huit cours de 20 à 30 minutes.

## Commencer

1. Décompressez le paquet et ouvrez un terminal dans `lab30`.
2. Vérifiez que Python 3.11 ou plus récent est disponible : `python3 --version`.
3. Lancez `python3 laboratoire.py`.
4. Ouvrez `resultats.json`, puis le sous-dossier correspondant à votre cours.

Les simulations utilisent la bibliothèque standard. Le test facultatif de l’adaptateur App Kit demande `aiohttp` et un environnement Kiro Crew ; il est signalé comme ignoré si ces modules ne sont pas présents. Le programme ne les installe pas. Les tests HTTP de l’application ouvrent un serveur éphémère limité à 127.0.0.1 et le ferment après l’essai. Aucun GPU, modèle, compte cloud, bot, schedule ou canal de communication n’est appelé. Aucun secret n’est nécessaire.

Le programme recrée les résultats pédagogiques et les journaux de tests dans ce dossier. Travaillez dans une copie si vous souhaitez conserver vos propres modifications.

## Choisir un parcours

- **301 — release-digest/** : lire requirements.md, design.md et tasks.md ; comparer le rapport attendu puis lancer les tests. Modifier une règle seulement après avoir écrit son exemple attendu.
- **302 — release-digest/** : comparer les variantes avec compare_variants.py ; lire les sorties exactes, pas seulement les scores. Guide dans revue.md.
- **303 — evidence/** : examiner les cinq documents fictifs puis lancer check_evidence.py. Guide dans README.md.
- **304 — bot/** : lancer replay_bot.py puis remplir profil-pilote.md. Les événements simulent un bot ; ils n’en créent pas un.
- **305 — release-app/** : suivre README.md pour prévisualiser et sauvegarder le rapport dans le navigateur. Le raccordement Crew est un second parcours facultatif.
- **306 — service/** : lancer pilot.py, lire la politique d’accès et remplir fiche-google.md avant tout essai de GPU loué.
- **307 — cache/** : lancer cache_lab.py, changer une hypothèse dans votre copie et comparer les temps. Aucun système de stockage n’est mesuré.
- **308 — repli/** : lancer recovery.py, puis compléter decision.md et runbook.md à partir des cas A/B.

## Ce que les résultats démontrent

Les variantes sont écrites pour le cours, pas produites par un modèle. Les vecteurs de recherche, les sorties A/B, les débits, les temps et les horaires de reprise sont inventés et identifiés comme tels. Les calculs et tests sont réellement exécutés. Ils vérifient les petits programmes fournis ; ils ne constituent pas une certification de moteur, de sécurité ou de fournisseur.

## Sources de mécanismes et de produit

Les sources datées sont accessibles dans chaque cours. Les documents Kiro Crew concernent les fonctions réellement documentées au 3 décembre 2026 ; relire la documentation de votre version avant un pilote. Les propositions d’essai réel ne sont pas déjà exécutées.
