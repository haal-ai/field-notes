# Laboratoire 20x — comprendre puis vérifier

Édition du 3 décembre 2026. Exercices facultatifs, pour ingénieurs et développeurs.

Les cours restent utilisables sans installer quoi que ce soit. Pour reproduire les calculs, Python 3.9 ou plus récent suffit. Aucun GPU, modèle, compte cloud, clé, paquet Python externe ou accès réseau n’est nécessaire. Le fichier `laboratoire.py` travaille sur des données de démonstration ; le seul exercice qui écrit des fichiers, le 206, utilise des dossiers temporaires puis les supprime.

## Commencer

1. Télécharger le ZIP du parcours et l’extraire.
2. Ouvrir un terminal dans son dossier `lab20`.
3. Vérifier Python : `python3 --version`.
4. Choisir un cours, par exemple : `python3 laboratoire.py 201`.
5. Comparer les résultats avec les étapes du dessin et avec `resultats.json`.

Pour tout rejouer : `python3 laboratoire.py`. Pour conserver une copie de vos résultats : `python3 laboratoire.py --output mes-resultats.json`. Cette commande écrit uniquement le fichier que vous désignez. Les nombres supplémentaires affichés gardent plus de décimales que la narration.

Le programme contient des assertions sur les résultats essentiels. Une assertion en échec interrompt le calcul. Une exécution réussie vérifie ces exemples précis ; ce n’est ni un benchmark de modèles, ni une validation de serveur, ni une certification de sécurité.

## 201 — suivre la deuxième position

Exécuter `python3 laboratoire.py 201`. Retrouver Q₂=[1,2], les scores [1,2,6] puis le masque causal. Le troisième coefficient doit rester nul. Suivre ensuite le mélange, la projection et le residual.

À essayer : changer seulement le futur X₃. Le mélange de la position 2 doit rester identique avec le masque. Ne pas confondre les exemples indépendants FFN, RMSNorm et logits avec la suite exacte de cette petite attention.

## 202 — dimensionner le cache

Exécuter `python3 laboratoire.py 202`. Vérifier 128 KiB par position et 512 MiB pour 4096 positions dans l’exemple classique. Comparer les 256 MiB des seules couches full attention de l’exemple hybride : les autres états ne sont pas inclus.

À essayer : doubler les positions dans une copie du calcul classique. Pourquoi le nombre de positions conservées après avoir choisi le token 4 est-il encore trois, jusqu’à ce que ce token soit traité ? Vérifier 200+20×30=800 ms pour 21 tokens de sortie.

## 203 — composer un budget mémoire

Exécuter `python3 laboratoire.py 203`. Repérer poids bruts, métadonnées et mémoire disponible. Le total 28,90 GiB de l’exemple utilise les poids 4 bits **bruts** ; remplacer ces poids par leur version avec métadonnées change ce total.

À essayer : ajouter les métadonnées au budget au lieu de les oublier. Comparer ensuite les bornes compute 10 ms et mémoire 100 ms. Le maximum est une borne de recouvrement idéal, pas une durée mesurée.

## 204 — remplir les places libérées

Exécuter `python3 laboratoire.py 204`. Lire les grilles comme trois places et cinq itérations de même durée, avec prefill déjà effectué. Compter 10 puis 15 cases occupées.

À essayer : modifier les longueurs de demandes dans une copie dessinée à la main. Le gain de cases occupées n’est pas automatiquement un gain de vitesse identique. Pour les pages, retrouver 12 positions utiles dans 16 positions allouées.

## 205 — pipeline et chaleur

Exécuter `python3 laboratoire.py 205`. Lire les fins des trois étapes de chaque demande : les fins globales sont 15, 20 et 25 ms. Chaque étape attend la précédente et la disponibilité de son appareil.

À essayer : retrouver le débit d’eau de circulation pour 80 kW et un écart de 10 °C avec Q=P/(cₚ×ΔT). Le résultat d’environ 115 L/min n’est pas un prélèvement d’eau fraîche ni une consommation d’eau du site.

## 206 — vérifier une petite barrière

Exécuter `python3 laboratoire.py 206`. Vérifier les trois événements : écriture permise, écriture hors périmètre refusée, document absent. Le programme contrôle aussi qu’aucun fichier extérieur n’a été créé.

À lire dans le code : résolution du chemin puis `is_relative_to`. Cette démonstration n’est pas un sandbox système complet et ne couvre pas toutes les courses entre vérification et usage du chemin. Elle ne constitue pas un audit de Kiro Crew. Pour le pilote réel, noter quel harness exécute, quelle barrière voit l’opération, où se trouve le journal et quelle ressource est vérifiée.

## 207 — choisir la bonne question de mesure

Exécuter `python3 laboratoire.py 207`. Ce sont des résultats **synthétiques**. Retrouver A=16/27 et B=17/27, puis « au moins une réussite » A=8/9 et B=7/9. Aucun de ces ratios ne suffit à classer toutes les utilisations.

À essayer : changer les poids de trafic et garder leur somme égale à un. Vérifier séparément la matrice du juge (5 vrais positifs, 2 faux positifs, 1 faux négatif, 2 vrais négatifs). Comparer les deux listes d’arrivées : elles ne représentent pas la même charge.

## 208 — énergie et résultat utile

Exécuter `python3 laboratoire.py 208`. Retrouver 5000 J puis 1,39 Wh. Le total inclut la base de consommation ; l’incrément au-dessus de cette base est un autre périmètre.

À essayer : calculer la moyenne de [1,1,1,1,10]. Sa médiane ne permet pas de retrouver le total. Comparer ensuite les lots A et B : énergie totale et énergie par résultat accepté répondent à deux questions différentes.

La section `provider_data` conserve à part les données Google et AWS, leurs dates, leurs périmètres et leurs sources. Ce ne sont pas des mesures faites sur votre ordinateur.

## 209 — ouvrir les échanges collectifs

Exécuter `python3 laboratoire.py 209`. Vérifier [1111,2222,3333,4444], puis reduce-scatter et all-gather. Retrouver les destinations dans all-to-all.

À essayer : recalculer la borne de l’anneau à quatre participants : six étapes, 1,5 Go envoyé par rank, 30,03 ms sous les hypothèses indiquées. Ce programme n’exécute pas NCCL et ne mesure pas un réseau. Garder les sens de débit, les unités et les frais non inclus.

## 210 — conserver les états d’un travail

Exécuter `python3 laboratoire.py 210`. Suivre `call-17`, la lecture refusée `call-18`, la précision manquante de `review-7` et la sauvegarde séparée `save-1`.

À essayer : sur une copie, déplacer l’événement de fin de revue avant la précision attendue. L’assertion doit échouer. La liste est un vocabulaire de simulation pédagogique, **pas** des enveloppes complètes ACP, MCP ou A2A ni une suite de conformité. Aucun agent distant n’est lancé.

## Notes de pilote

Remplir `fiche-pilote.md` pour transposer les exemples à votre installation. Conserver les mesures réelles dans un fichier distinct des hypothèses et des exemples fournisseur. Ne pas enregistrer de secrets, de jetons d’accès ou de données personnelles dans ces notes.
