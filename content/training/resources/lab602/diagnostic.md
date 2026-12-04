# Une panne partielle ne décrit pas tout un service

Observation locale du 4 décembre 2026, anonymisée pour cet atelier. Une vérification légère de santé répondait rapidement, alors que la lecture applicative d’un document HTML d’environ 21 Mo prenait 8,84 secondes.

Le contrôle de santé et la restitution du document n’exerçaient pas le même chemin. L’observation a conduit à séparer connexion, permissions, recherche du document, traitement et rendu. Aucun service partagé n’a été redémarré pendant ce diagnostic.

Les tâches locales de rédaction et de synthèse vocale pouvaient continuer indépendamment de la publication. Leurs propres échecs de contrôle de parole et d’ordonnancement demandaient un diagnostic distinct.

Une installation, un document, une mesure de lecture applicative : pas de distribution statistique, de protocole de benchmark fournisseur ni de comparaison entre produits. La taille est arrondie ; les 8,84 secondes ne mesurent pas uniquement le réseau ni uniquement le navigateur. Les adresses, identités et journaux privés ne sont pas publiés.

Le cours 602 utilise cette observation pour expliquer une méthode de diagnostic, sans en déduire une performance générale d’un fournisseur.
