# 305 — Release Lab

Deux parcours utilisent le même cœur et le même service : une page autonome locale et un adaptateur App Kit. Aucun modèle, bot, schedule ou envoi externe.

## A. Vérifier la version autonome

1. Dans ce dossier : `python3 -m unittest -v check_app.py`. Le test adaptateur est ignoré si aiohttp/Kiro Crew ne sont pas importables ; les autres contrôles restent exécutables avec la bibliothèque standard.
2. Lancer `python3 server.py --port 8790 --data ./mes-brouillons`.
3. Ouvrir http://127.0.0.1:8790/ dans le navigateur. Le serveur est limité à la machine locale, sans authentification de production.
4. Cliquer **Prévisualiser** : lire R1 version1.1. Rien n’est encore enregistré.
5. Modifier une version dans Entrées JSON. Le bouton de sauvegarde devient indisponible et le message demande une nouvelle prévisualisation.
6. Prévisualiser de nouveau, puis **Créer le brouillon local**. Vérifier le fichier référencé dans mes-brouillons. Le texte doit être égal au rapport affiché.
7. Cliquer **Télécharger le Markdown**, puis ouvrir le fichier reçu. Aucune publication externe n’a eu lieu.
8. Saisir une entrée invalide, par exemple un champ source vide : le service refuse. Le test appelle aussi directement /draft avec une ancienne empreinte ; il attend409 et aucune écriture nouvelle.
9. Arrêter le serveur avec Ctrl+C. Vos brouillons restent dans le dossier explicitement choisi. Sans --data, ils sont temporaires et supprimés à l’arrêt normal.

## B. Examiner puis essayer le paquet App Kit — facultatif

Le manifest est à la racine ; UI dans ui/index.mjs ; hooks dans backend/routes.py ; cœur dans backend/core.py. Le backend expose /preview et /draft dans /api/apps/do-tank-release-lab/. Le SDK UI utilise le client de l’hôte ; aucun secret dans le composant.

La référence de votre version fait foi : [Build your first app](https://kiro.dev/docs/crew/apps/build-first-app/), [manifest](https://kiro.dev/docs/crew/apps/manifest/), [SDK](https://kiro.dev/docs/crew/apps/sdk/).

1. Utiliser une instance Crew autorisée pour le développement et relever sa version.
2. Lire app.json et les opérations backend ; aucune dépendance agent, modèle, cron ou communication externe n’est déclarée.
3. Dans le dashboard, ouvrir App Store puis **Install from local path**, selon la procédure officielle liée ci-dessus. Choisir le chemin absolu du dossier release-app qui contient app.json. Ce paquet possède déjà son entrée ESM ui/index.mjs ; aucun build Node supplémentaire n’est nécessaire pour cette version. Si le libellé de votre version diffère, utiliser la rubrique Install and enable de sa documentation ; ne pas choisir une app homonyme du catalogue.
4. Dans Apps, retrouver Do tank — Release Lab ; examiner le dialogue de confiance avant Enable. Installation et activation sont distinctes.
5. Ouvrir sa page et rejouer les étapes3à8 du parcours autonome, puis retrouver les brouillons dans le dossier data de cette application.
6. Observer les erreurs et les appels dans le journal de l’hôte. Vérifier que seules les routes attendues sont utilisées. Noter tout changement de contrat SDK requis par votre version.
7. Désactiver l’app à la fin ; exporter les brouillons utiles avant toute désinstallation. Aucune tâche récurrente n’est incluse.

Le cours a testé les handlers avec le contrat de routes local de Kiro Crew, pas le chargement de ce composant dans votre instance. Le manifest n’est pas une sandbox : dans sa section permissions, api possède le contrôle documenté ; les autres marqueurs cités sont déclaratifs. network:false seul ne bloque pas tout accès réseau d’un backend. Le dossier data n’isole pas automatiquement les utilisateurs d’un Shared Crew.

## Contrat et limites

POST /preview : {records:[…]} → {state,report,input_hash}. POST /draft : {records:[…],expected_hash:…} → brouillon ou409. L’empreinte compare le contenu ; elle ne prouve ni lecture humaine ni autorisation. Le client ne choisit pas de chemin de fichier. La sélection reprend les règles de release-digest/requirements.md.

Cette petite écriture n’est pas une transaction durable multi-utilisateurs. Les données de démonstration sont contrôlées ; le rendu n’est pas une sanitisation générale de tout Markdown externe. Pour une exploitation partagée, qualifier identités, concurrence, droits, sauvegarde et reprise.
