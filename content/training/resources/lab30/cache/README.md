# 307 — décider du chemin de cache

1. Lancer `python3 cache_lab.py` et ouvrir resultats.json.
2. Vérifier les unités :2GiB=2147483648octets ;5GB/s=5×10⁹octets/s. Volume et débits inventés.
3. Lire transfert, restauration, recherche, misses et écriture amortie. À5GB/s, le total moyen simplifié est≈0,83265s ; à1GB/s, il dépasse le recalcul supposé1,2s.
4. Dans une copie, changer hit ou reuses, prévoir le sens du changement, puis relancer. Modifier BYTES permet de changer le volume. Rien n’est envoyé à un stockage réel.
5. Comparer les quatre clés : même clé →hit ; autre révision, tenant ou token →miss attendu.
6. Pour un pilote réel, documenter moteur, version, backend, connecteur, format, mémoire hôte et stockage. Ne pas empiler LMCache/HiCache/FlexKV comme trois niveaux obligatoires : le tutoriel les présente comme alternatives.
7. Mesurer référence, froid, réutilisé et dégradé avec le même trafic : hits utiles, octets restaurés, files, temps de restauration, délais complets, qualité et reprise.

Le modèle de temps n’inclut pas toute l’ordonnance du moteur ni toutes les interactions de concurrence. L’écriture est répartie conventionnellement sur dix demandes. Une moyenne ne donne ni p95 ni garantie pour chaque requête. Le calcul ne mesure pas Scality ni Dynamo.
