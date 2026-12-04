# 405 — Recherche : associer LLM, tests et preuves

Deux incrémentations semblent correctes, mais une mise à jour disparaît. Suivons le contrat, le contre-exemple, le test et la correction pour comprendre l’apport du raisonnement automatisé autour des LLM.

## Objectif

Comprendre ce qu’une preuve apporte et ce que ses hypothèses ne couvrent pas.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Deux opérations arrivent ensemble

Cas fil rouge : deux acteurs incrémentent un compteur initialement nul. **Deux opérations terminées doivent produire 2**. AWS rapporte plus de 800 bugs sur 22 projets dans son approche C2 ; ce résultat fournisseur motive la leçon mais ne mesure pas notre laboratoire.

### Narration

Le service de notre équipe reçoit deux opérations presque au même moment. Chacune doit augmenter un compteur de un. Les tests habituels passent. Pourtant, dans une trace rare, le compteur ne progresse que de un au lieu de deux. Relire la fonction ne suffit pas à comprendre ce qui s’est produit : il faut regarder l’ordre des événements.

Nous avons déjà appris à écrire des tests et à relire un changement produit avec un agent. Cette leçon ouvre une autre approche : combiner un modèle de langage avec des outils de raisonnement automatisé. Nous allons distinguer ce que le modèle propose, ce qu’un test reproduit et ce qu’une preuve établit dans un cadre défini.

L’annonce Project C2 d’AWS donne un exemple actuel de cette combinaison. AWS rapporte plus de huit cents bugs trouvés dans vingt-deux projets open source et décrit une ouverture à des clients sélectionnés. Ce résultat motive notre étude. Il ne décrit pas un outil public que nous pourrions réinstaller à l’identique avec quelques commandes.

Notre propre exemple restera volontairement petit. Deux acteurs, une lecture et une écriture pour chacun, un compteur initialement nul. Nous pourrons examiner tous les ordres du modèle, construire une reproduction et proposer une correction. Le matériel, les langages et les systèmes distribués réels ajoutent beaucoup d’autres comportements. Nous les garderons hors du dessin tant qu’ils ne sont pas explicitement modélisés.

Le fil de la leçon comporte quatre questions. Quel comportement voulons-nous ? Quels ordres l’implémentation permet-elle ? Quel élément démontre l’écart ? Et que garantit exactement la correction ? Ces questions nous aideront à lire les annonces de vérification formelle sans confondre une réponse convaincante, un résultat de test et un théorème.

À la fin, vous saurez choisir un petit composant à examiner et demander les bonnes pièces : propriété, hypothèses, contre-exemple, test et portée de la preuve. Vous pourrez aussi refaire notre exploration locale sans compte fournisseur. Cet exercice expliquera le principe ; il ne prétendra pas reproduire le système industriel d’AWS.

### Sources

- [AWS — Project C2: rare bugs that AI models miss](https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss) — 30 novembre 2026. Résultat fournisseur : plus de 800 bugs sur 22 projets ; approche décrite et usages internes annoncés. Pas de reproduction indépendante de ces résultats.

## 02 — Écrire le comportement attendu

Fixer le **contrat** et les **hypothèses**. Ici, les lectures et écritures sont indivisibles et suivent l’ordre affiché. La conclusion ne s’étend pas automatiquement aux modèles mémoire de tous les langages et matériels.

### Narration

Commençons par le contrat. Si deux opérations d’incrémentation se terminent correctement, le compteur doit passer de zéro à deux. Le mot correctement mérite une précision : nous ne comptons pas deux fois une même opération relancée, et nous ne parlons pas ici d’un processus interrompu avant sa fin. Notre premier contrat porte sur deux opérations distinctes qui vont jusqu’au bout.

Nous choisissons ensuite les limites du modèle. Chaque lecture du compteur est une étape indivisible dans notre dessin. Chaque écriture l’est aussi. Nous supposons une mémoire partagée qui suit l’ordre des étapes que nous affichons. Nous ne décrivons pas encore les réordonnancements du matériel, les caches de processeur ou les règles spécifiques d’un langage comme C plus plus.

Ces hypothèses ne sont pas une formalité à cacher en bas de page. Elles définissent les comportements que notre conclusion couvrira. Une propriété prouvée pour cette mémoire simplifiée ne devient pas automatiquement une preuve pour tous les compilateurs et toutes les machines. Pour passer au programme réel, il faut justifier la correspondance avec son environnement d’exécution.

Le modèle de langage peut aider à formuler ce contrat en lisant la documentation, les noms et les tests. Mais il peut aussi mal comprendre l’intention. Par exemple, un compteur qui enregistre seulement la présence d’au moins une opération n’aurait pas le même contrat qu’un compteur qui additionne toutes les opérations. Une preuve parfaite du mauvais contrat répondrait à la mauvaise question.

Nous gardons donc deux vérifications distinctes. La première demande si le contrat correspond au besoin. La deuxième demande si l’implémentation respecte ce contrat sous les hypothèses choisies. L’automatisation peut aider les deux, mais elle ne supprime pas leur différence. Une personne responsable du composant doit pouvoir lire la propriété et expliquer pourquoi elle compte.

Nous avons maintenant un objectif observable et un cadre de calcul. Au lieu de demander vaguement si le code est sûr, nous pouvons chercher une exécution autorisée où deux opérations terminées ne donnent pas deux. Ouvrons les étapes pour voir comment un tel écart devient possible.

### Sources

- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/) — Documentation consultée le 4 décembre 2026. Rôle d’un assistant de preuve et distinction entre recherche d’une démonstration et vérification.

## 03 — Déplier l’incrémentation

Contre-exemple : **A lit 0 → B lit 0 → A écrit 1 → B écrit 1**. Deux opérations se terminent mais le compteur vaut 1. Le défaut porte sur leur combinaison, pas sur l’addition locale.

### Narration

Dans notre implémentation simplifiée, incrémenter demande deux étapes : lire le compteur dans une variable locale, puis écrire cette valeur augmentée de un. L’acteur A possède sa variable locale. L’acteur B possède la sienne. L’écriture de l’un ne met pas magiquement à jour la valeur déjà lue par l’autre.

Suivons le premier ordre. A lit zéro, puis écrit un. B lit ensuite un, puis écrit deux. Les deux opérations se terminent et le contrat est respecté. C’est le comportement que montrent facilement des tests exécutés l’un après l’autre. Il donne l’impression que la fonction est correcte lorsque nous ne regardons que ce chemin.

Changeons maintenant l’ordre. A lit zéro. Avant son écriture, B lit aussi zéro. A écrit un à partir de sa copie locale. B écrit à son tour un, lui aussi à partir de sa copie locale. Les deux opérations sont terminées, mais le compteur vaut un. Une mise à jour a été perdue.

Le programme n’a pas eu besoin de calculer une mauvaise addition. Les deux calculs locaux, zéro plus un, étaient corrects. Le défaut vient de la combinaison des étapes. C’est pourquoi demander seulement au modèle de vérifier l’arithmétique ou de proposer un exemple d’appel normal peut laisser passer le problème.

La trace nous donne un contre-exemple précis. Elle indique les opérations, leur ordre, les valeurs lues et la valeur finale. Une autre équipe peut la lire, la discuter et essayer de la reproduire. Nous avons quitté le simple jugement selon lequel le code semble risqué. Nous pouvons montrer un comportement qui contredit le contrat de notre modèle.

Il reste toutefois à vérifier que cet ordre est bien possible dans l’implémentation réelle. Un verrou absent de notre dessin, une garantie de bibliothèque ou un appel atomique pourrait l’interdire. Le contre-exemple d’un modèle n’est donc pas encore, à lui seul, un bug démontré dans le programme que l’équipe exploite. Cette distinction guidera les deux étapes suivantes.

### Sources

- [Python — threading: Lock et Barrier](https://docs.python.org/3/library/threading.html) — Documentation courante ; laboratoire exécuté sous Python 3.14.8. Primitives du petit laboratoire ; le résultat n’est ni une preuve de Python ni un test de C2.

## 04 — Explorer les ordres du petit modèle

Le script énumère **6 ordres** respectant les lectures avant écritures propres à chaque acteur. **2** terminent à 2 ; **4** terminent à 1. Il s’agit d’un compte dans un modèle fini, **pas d’une probabilité de panne en production**.

### Narration

Notre dessin contient quatre événements : lecture de A, écriture de A, lecture de B, écriture de B. La lecture de chaque acteur doit précéder sa propre écriture. Avec ces contraintes, il reste six ordres possibles. Le petit programme fourni les énumère sans hasard et exécute les règles du modèle pour chacun.

Deux ordres terminent avec le compteur à deux. Dans l’un, A réalise ses deux étapes avant B. Dans l’autre, B les réalise avant A. Les quatre autres ordres autorisent les deux lectures avant la fin des écritures et terminent avec le compteur à un. Le fichier de résultat garde les six traces pour que chacun puisse vérifier ce compte.

Quatre échecs sur six ne signifie pas que le service réel perd deux mises à jour sur trois. Nous n’avons défini aucune distribution de probabilité sur ces ordres. Un ordonnanceur réel ne choisit pas nécessairement chacun avec la même fréquence. Notre exploration établit une possibilité dans ce modèle, pas une fréquence d’incident en production.

Le programme a ici examiné tous les ordres parce que l’exemple est minuscule. Lorsque nous ajoutons des acteurs, des messages, des retries ou des pannes, le nombre de combinaisons augmente très vite. Il faut alors d’autres méthodes pour représenter ou éliminer des familles de comportements sans les exécuter une par une.

C’est une raison d’utiliser le raisonnement automatisé. Un outil peut explorer un espace borné, raisonner sur des contraintes ou vérifier une preuve qui couvre une famille plus générale de cas. Ces méthodes ne donnent pas exactement la même garantie. Nous devons demander les bornes, le modèle et la propriété au lieu de réunir tous les résultats sous le mot preuve.

Notre première pièce est maintenant reproductible : un script court, six ordres et un contrat qui échoue sur quatre d’entre eux. Nous pouvons modifier une règle et refaire l’exploration. Pour relier ce résultat au programme exploité, nous allons organiser un test qui impose l’ordre problématique dans une petite implémentation réelle.

### Sources

- [Python — threading: Lock et Barrier](https://docs.python.org/3/library/threading.html) — Documentation courante ; laboratoire exécuté sous Python 3.14.8. Primitives du petit laboratoire ; le résultat n’est ni une preuve de Python ni un test de C2.
- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/) — Documentation consultée le 4 décembre 2026. Rôle d’un assistant de preuve et distinction entre recherche d’une démonstration et vérification.

## 05 — Reproduire sans attendre la malchance

Une **Barrier** de test placée après les lectures force les deux copies locales à valoir zéro. La reproduction retourne 1 pour le programme défectueux. Une trace explique ; un test exécuté relie le mécanisme à une implémentation.

### Narration

Un test de concurrence peut être très frustrant si nous devons le relancer des milliers de fois en espérant voir l’erreur. Dans notre exercice, nous ajoutons un point de synchronisation de test après la lecture. Chaque acteur attend que l’autre ait lui aussi lu. Nous savons ainsi que les deux copies locales contiennent zéro avant d’autoriser les écritures.

Les deux acteurs écrivent ensuite leur copie augmentée de un. Le résultat attendu par le contrat reste deux. Le résultat observé est un. Le test met donc en évidence le défaut sur cette implémentation d’exercice sans dépendre de la chance de l’ordonnanceur. Le point ajouté sert à rendre un ordre possible facile à obtenir ; il ne change pas la règle de calcul du compteur.

Nous conservons ce test avec la trace du modèle. La trace explique le mécanisme. Le test montre que le mécanisme peut se produire dans du code exécuté. Si la reproduction échoue, nous examinons la différence entre le modèle et le programme. Nous ne déclarons pas immédiatement que le programme est correct ou que le modèle est inutile.

Pour un vrai composant, cette étape demande parfois un environnement précis : version de bibliothèque, nombre de threads, délai réseau simulé ou point de panne injecté. Le rapport doit fournir ce qui permet de refaire le test. Un exemple qui ne se reproduit que sur la machine de son auteur reste difficile à exploiter par le mainteneur.

L’ajout de points de test a aussi une limite. Nous devons vérifier qu’il ne crée pas un comportement impossible sans instrumentation. Dans notre petit exemple, les lectures et écritures existaient déjà séparément ; le test organise leur ordre. Dans un système réel, cette justification peut être plus délicate. Elle fait partie du lien entre le contre-exemple et le bug livré.

Nous avons maintenant de quoi discuter d’une correction. Il faut supprimer la possibilité du mauvais ordre tout en conservant le contrat. Passer un nouveau test normal ne suffit pas : nous voulons comprendre quelle règle change et pourquoi elle empêche la perte de mise à jour.

### Sources

- [Python — threading: Lock et Barrier](https://docs.python.org/3/library/threading.html) — Documentation courante ; laboratoire exécuté sous Python 3.14.8. Primitives du petit laboratoire ; le résultat n’est ni une preuve de Python ni un test de C2.

## 06 — Corriger l’opération complète

Un verrou commun protège **la lecture et l’écriture ensemble**. Invariant du modèle : compteur = nombre d’incréments terminés. La variante split-lock, qui protège les deux étapes séparément, reste incorrecte.

### Narration

Une correction consiste à protéger l’ensemble lecture puis écriture avec un verrou commun. Le point essentiel est l’étendue de cette protection. Protéger seulement la lecture, puis seulement l’écriture, laisserait encore les deux acteurs construire leur mise à jour à partir de la même ancienne valeur. C’est l’opération complète qui doit être organisée correctement.

Avec ce verrou, A peut lire zéro et écrire un avant de libérer la protection. B lit alors un et écrit deux. Ou B passe d’abord et A ensuite. L’ordre entre les acteurs peut changer, mais la lecture et l’écriture d’une même incrémentation ne sont plus séparées par celles de l’autre dans la section protégée.

Nous pouvons expliquer la correction par un invariant. Au départ, le compteur vaut le nombre d’incrémentations terminées : zéro. Chaque opération protégée ajoute exactement un et se termine. Après chaque opération, cette égalité est conservée. Donc, lorsque les deux opérations sont terminées, le compteur vaut deux dans le modèle choisi.

Cette explication suppose que toutes les opérations concernées utilisent la même protection. Elle suppose aussi que l’addition et les règles de mémoire respectent le cadre prévu. Dans un programme C plus plus, il faudrait notamment préciser le type du compteur, les risques de dépassement et les règles de synchronisation applicables. Le mot verrou ne remplace pas ces vérifications.

Attention à la reproduction instrumentée : nous ne conservons pas une attente qui exigerait que deux acteurs entrent simultanément dans la section protégée. Une telle attente bloquerait précisément le programme corrigé, puisque le verrou l’interdit. Le nouveau test doit vérifier le contrat sous la nouvelle organisation, puis les autres comportements utiles, notamment l’absence de blocage.

Notre correction a ainsi une justification, un test et une portée. Nous pouvons les examiner séparément. Cela permet de comprendre l’apport d’un système comme C2 : aider à produire des pièces qui se contrôlent, au lieu de livrer seulement un patch accompagné d’une explication plausible.

### Sources

- [Python — threading: Lock et Barrier](https://docs.python.org/3/library/threading.html) — Documentation courante ; laboratoire exécuté sous Python 3.14.8. Primitives du petit laboratoire ; le résultat n’est ni une preuve de Python ni un test de C2.
- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/) — Documentation consultée le 4 décembre 2026. Rôle d’un assistant de preuve et distinction entre recherche d’une démonstration et vérification.

## 07 — Répartir le travail entre IA et vérificateur

Le LLM propose et navigue. Le raisonnement automatisé contrôle un objet formalisé. La correspondance avec le programme réel et le choix de la propriété restent des parties du problème. **Une preuve du mauvais contrat ne répond pas au besoin.**

### Narration

Dans l’approche décrite par AWS, l’agent lit le code et les documents pour proposer une compréhension du comportement attendu. Des outils de raisonnement automatisé examinent ensuite les propriétés et les écarts. AWS décrit également des tests sur l’implémentation, une évaluation de sévérité et un travail de correction. Nous distinguons ces étapes au lieu de résumer le tout par une IA qui sait que le code est juste.

Le modèle de langage est utile pour naviguer dans un projet, rapprocher une documentation d’une fonction et proposer des formulations. Mais sa proposition peut être erronée. L’intérêt d’un vérificateur est de contrôler un objet précis avec des règles explicites : une preuve, un ensemble de contraintes ou un modèle d’états. Il ne se contente pas d’approuver le ton de l’explication.

Un assistant de preuve comme Lean vérifie des démonstrations dans son langage formel. Un model checker peut explorer des états ou des transitions dans un modèle. Un solveur de contraintes cherche une affectation qui satisfait des conditions données. Ces outils ont des rôles et des limites différents. Une architecture peut en combiner plusieurs selon la propriété recherchée.

La partie difficile comprend le passage du code réel au problème vérifié, puis le retour du résultat vers le code. Si le modèle formel oublie une exception ou représente mal une opération de mémoire, une preuve peut être correcte sans couvrir le comportement qui nous intéresse. Nous demandons donc comment cette correspondance est établie et ce qui reste hors du cadre.

Le nom du langage ne répond pas seul à cette question. Vérifier une propriété d’un programme C plus plus peut demander une représentation adaptée, des hypothèses sur les bibliothèques et une sémantique de concurrence. Une démonstration mathématique n’est pas automatiquement un outil qui charge tous les projets de ce langage sans préparation.

Nous savons maintenant ce que nous voulons voir dans un rapport : la propriété formelle, les hypothèses, l’outil qui la contrôle, la trace ou la preuve, et le lien avec l’implémentation. Ces pièces rendent le résultat discutable et réutilisable. Elles nous aident aussi à évaluer la maturité de l’offre actuelle.

### Sources

- [AWS — Project C2: rare bugs that AI models miss](https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss) — 30 novembre 2026. Résultat fournisseur : plus de 800 bugs sur 22 projets ; approche décrite et usages internes annoncés. Pas de reproduction indépendante de ces résultats.
- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/) — Documentation consultée le 4 décembre 2026. Rôle d’un assistant de preuve et distinction entre recherche d’une démonstration et vérification.

## 08 — Ce qui est disponible et ce qui reste un projet

C2 est présenté en **préversion sur demande**. La page publique ne suffit pas à affirmer une compatibilité C++ précise. Le laboratoire, lui, est disponible en Python standard et son périmètre est entièrement décrit.

### Narration

L’annonce AWS du trente novembre deux mille vingt-six décrit des usages sur des projets réels et sur des services internes. La page produit présente Project C2 en préversion avec une demande d’accès. Nous pouvons donc distinguer un travail industriel annoncé d’une expérience pédagogique librement reproductible avec notre script de compteur.

Pour une équipe intéressée, la prochaine étape n’est pas de promettre une installation autonome de C2. Elle consiste à préparer un composant candidat et à demander les conditions d’évaluation : langages et versions couverts, taille du projet, types de propriétés, environnement requis et modalités de traitement du code. Ces réponses déterminent si une préversion convient au besoin.

Nous n’affirmons pas une prise en charge précise de C plus plus simplement parce que la technique utilise un assistant de preuve ou parce qu’AWS parle de langages populaires. Une compatibilité de produit doit être confirmée pour la version et le composant visés. Cela n’empêche pas d’utiliser d’autres outils publics pour apprendre ou vérifier des propriétés plus ciblées.

Notre exercice local, lui, est disponible entièrement. Il montre la définition d’un contrat, l’exploration d’un modèle fini et une reproduction. Sa portée est annoncée dans les fichiers. Il ne produit pas une preuve formelle du programme concurrent complet et il ne sert pas de mesure de performance de C2. Chacun peut refaire ses six traces et vérifier les valeurs.

Ce partage de périmètres rend les deux démarches utiles. L’équipe peut apprendre la méthode sans attendre une autorisation de préversion. En parallèle, elle peut préparer une évaluation fournisseur sur un composant réellement critique. Les pièces de l’exercice aident alors à formuler des demandes concrètes au lieu de demander seulement une démonstration impressionnante.

Il reste à choisir ce composant. Tous les fichiers d’un projet n’ont pas le même risque, et une preuve ne remplace pas tous les autres contrôles. Nous allons concentrer l’effort là où une erreur rare peut avoir des conséquences difficiles à rattraper.

### Sources

- [AWS — Project C2, page produit](https://aws.amazon.com/ai/agentic-ai/c2/) — Préversion consultée le 4 décembre 2026. Accès sur demande, bugs de concurrence en premier ; aucune liste précise de compatibilité C++ déduite.

## 09 — Choisir un composant qui mérite cet effort

Choisir une propriété ciblée à fort impact et un composant maîtrisable. Mesurer aussi la préparation, la reproductibilité, les rejets de faux problèmes et l’acceptation des corrections. Une preuve ciblée ne remplace pas les autres contrôles du service.

**Cas complémentaire — Le défaut corrigé doit rester couvert après la livraison**

Le composant choisi doit aussi pouvoir évoluer sans perdre la garantie recherchée. L’équipe conserve la propriété, les hypothèses, le test reproductible et le lien vers la correction. Lorsqu’une dépendance ou une organisation de threads change, elle sait quelle partie réexaminer. Elle ne repart pas d’une simple affirmation disant que le code avait été prouvé une fois.

### Narration

Nous cherchons d’abord une propriété importante et compréhensible. Un compteur partagé, une file de travail, une politique de reprise ou une règle d’idempotence peuvent constituer des candidats. L’idée n’est pas que ces sujets soient faciles. C’est qu’un contrat ciblé et un périmètre limité permettent de commencer à vérifier quelque chose d’utile.

Prenons une file qui doit traiter une opération métier au plus une fois. Le contrat porte-t-il sur la prise du message, sur le lancement de l’action ou sur son effet final ? Si un processus tombe entre ces étapes, la différence devient essentielle. Cette question doit être tranchée avant de demander une preuve. Sinon, le vérificateur peut répondre correctement à une propriété trop faible.

Nous regardons ensuite l’impact et la fréquence d’exposition. Une erreur très rare peut compter lorsqu’une opération se répète énormément. Nous ne cherchons pas à transformer une probabilité mal connue en chiffre spectaculaire. Nous cherchons les chemins où une défaillance touche la disponibilité, la cohérence ou une opération métier difficile à annuler.

Le rapport d’évaluation doit aussi couvrir l’effort nécessaire. Combien de préparation a été demandée ? Combien de propositions ont été rejetées après examen ? Les tests fournis se reproduisent-ils ? Les mainteneurs comprennent-ils la propriété et acceptent-ils la correction ? Ces questions mesurent la valeur d’usage pour l’équipe, au-delà d’un nombre total de bugs annoncé.

Un résultat favorable peut justifier une extension à d’autres composants proches. Il ne signifie pas que toute l’application est désormais prouvée. Nous conservons les contrôles de sécurité, les tests d’intégration, l’observation en service et les procédures de mise en production. Une preuve ciblée s’ajoute à cet ensemble avec une garantie plus précise sur son propre périmètre.

Le composant choisi doit aussi pouvoir évoluer sans perdre la garantie recherchée. L’équipe conserve la propriété, les hypothèses, le test reproductible et le lien vers la correction. Lorsqu’une dépendance ou une organisation de threads change, elle sait quelle partie réexaminer. Elle ne repart pas d’une simple affirmation disant que le code avait été prouvé une fois.

Ce dossier reste utile même si la première étape est un test déterministe plutôt qu’une preuve complète. Il rend le défaut transmissible à un autre développeur et permet de vérifier un futur changement. La valeur de la démarche vient de cette propriété explicite et entretenue, pas du nom de l’outil qui a proposé le correctif.

Nous terminons donc avec une décision proportionnée : sélectionner un petit composant, une propriété importante et une manière de reproduire les résultats. C’est une première étape réaliste vers une utilisation de ces techniques, même lorsque le produit industriel reste en préversion.

### Sources

- [AWS — Project C2, page produit](https://aws.amazon.com/ai/agentic-ai/c2/) — Préversion consultée le 4 décembre 2026. Accès sur demande, bugs de concurrence en premier ; aucune liste précise de compatibilité C++ déduite.
- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/) — Documentation consultée le 4 décembre 2026. Rôle d’un assistant de preuve et distinction entre recherche d’une démonstration et vérification.

## 10 — Garder une conclusion que l’on peut vérifier

Exercice 1 : chercher un contre-exemple avec un verrou pris séparément pour lire et écrire. Exercice 2 : remplacer le contrat exact par « compteur final strictement positif ». Expliquer pourquoi cette propriété plus faible peut laisser passer la perte d’une mise à jour.

### Narration

Notre compteur a raconté toute la démarche. Deux incrémentations semblaient simples. En dépliant les lectures et écritures, nous avons trouvé un ordre qui perdait une mise à jour. L’exploration a examiné les six ordres du petit modèle. Un test instrumenté a reproduit le défaut. Une protection de l’opération complète a changé les ordres autorisés.

Chaque pièce a sa fonction. Le besoin donne le contrat. Le modèle rend les hypothèses explicites. Le contre-exemple montre un écart. Le test relie cet écart à une implémentation. L’argument de correction explique pourquoi la propriété tient sous les conditions choisies. Retirer une de ces pièces peut rendre le résultat beaucoup plus difficile à interpréter.

L’exercice facultatif change la correction proposée. Un agent suggère de verrouiller la lecture puis de libérer le verrou avant le calcul et l’écriture. Cherchez si les deux acteurs peuvent encore lire zéro. S’ils le peuvent, construisez l’ordre complet qui termine à un. Vous vérifiez ainsi une proposition nouvelle au lieu de répéter simplement la correction du cours.

Un deuxième exercice change le contrat : le compteur final doit être strictement positif. Le programme qui perd une mise à jour peut respecter cette propriété tout en violant le besoin de compter les deux opérations. Expliquez pourquoi une preuve de positivité ne suffirait pas à accepter le composant. Cet exemple rappelle que le choix de la propriété fait partie de la qualité du travail.

La conclusion pour les services critiques est concrète : ces approches méritent une évaluation ciblée lorsque la concurrence et les chemins de panne rendent les tests ordinaires insuffisants. Il faut demander des résultats contrôlables et une portée précise. Il n’est pas nécessaire de prétendre que le système comprend tout le projet ou qu’un patch peut être déployé sans aucune responsabilité humaine.

Nous quittons cette leçon avec une règle de travail : quand une IA propose une correction importante, cherchons ce qui pourrait démontrer son effet et ce qui resterait à vérifier. Dans certains cas, un bon test suffira. Dans d’autres, un modèle d’états ou une preuve apportera une garantie supplémentaire. Le choix dépend de la propriété et de l’impact, pas d’un slogan.

### Sources

- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/) — Documentation consultée le 4 décembre 2026. Rôle d’un assistant de preuve et distinction entre recherche d’une démonstration et vérification.
- [Python — threading: Lock et Barrier](https://docs.python.org/3/library/threading.html) — Documentation courante ; laboratoire exécuté sous Python 3.14.8. Primitives du petit laboratoire ; le résultat n’est ni une preuve de Python ni un test de C2.

## Exercices facultatifs

### Quatre des six ordres explorés échouent. Que peut-on affirmer ?

Le modèle autorise un contre-exemple ; la fréquence réelle n’est pas mesurée.

L’exploration montre la possibilité dans le cadre choisi, pas sa fréquence ni toute la sémantique du code réel.

### Une preuve établit seulement que le compteur final est supérieur à zéro. Le besoin exige 2 après deux incréments. Quelle conclusion ?

La preuve peut être correcte et insuffisante : 1 satisfait la propriété faible.

Le contre-exemple à 1 satisfait la positivité tout en perdant une mise à jour.

### Le verrou est pris pour lire, relâché, puis repris pour écrire. Le problème est-il supprimé ?

Non : les deux lectures de zéro peuvent encore précéder les deux écritures.

La protection doit rendre l’opération de mise à jour correcte dans son ensemble. La variante split-lock reproduit encore 1.

### Pour proposer une évaluation C2 sur une bibliothèque C++, que faut-il faire avant de promettre le résultat ?

Confirmer la compatibilité produit et le périmètre, puis préparer propriété, données et reproduction.

Le langage, les hypothèses, les modalités d’accès et la propriété doivent correspondre à l’évaluation.

## Glossaire

- **Invariant** : Propriété que chaque transition autorisée conserve dans le modèle choisi.
- **Contre-exemple** : Comportement autorisé qui viole la propriété recherchée.
- **Model checking** : Examen des états et transitions d’un modèle selon des bornes et une sémantique explicites.
- **Assistant de preuve** : Outil qui contrôle une démonstration exprimée dans un cadre logique précis.

## Registre des sources

- [AWS — Project C2: rare bugs that AI models miss](https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss) — 30 novembre 2026. Résultat fournisseur : plus de 800 bugs sur 22 projets ; approche décrite et usages internes annoncés. Pas de reproduction indépendante de ces résultats.
- [AWS — Project C2, page produit](https://aws.amazon.com/ai/agentic-ai/c2/) — Préversion consultée le 4 décembre 2026. Accès sur demande, bugs de concurrence en premier ; aucune liste précise de compatibilité C++ déduite.
- [Lean — Theorem Proving in Lean 4, introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/) — Documentation consultée le 4 décembre 2026. Rôle d’un assistant de preuve et distinction entre recherche d’une démonstration et vérification.
- [Python — threading: Lock et Barrier](https://docs.python.org/3/library/threading.html) — Documentation courante ; laboratoire exécuté sous Python 3.14.8. Primitives du petit laboratoire ; le résultat n’est ni une preuve de Python ni un test de C2.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
