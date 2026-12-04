# 101 — Suivre une demande d’inférence de bout en bout



## Objectif

101 — Suivre une demande d’inférence de bout en bout

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Que se passe-t-il quand vous posez une question ?

Dans Kiro Crew, vous venez de modifier une fonction de calcul de total. L’agent explique-t-il bien le code à jour ?

Cette enquête suit **les fichiers et les outils, le service du modèle, puis les machines**, avant de revenir au résultat. Les calculs du dessin sont des exemples pédagogiques.

### Narration

Vous venez de modifier une fonction qui calcule le total d’une commande. Dans Kiro Crew, vous posez une question toute simple : « Explique-moi comment le total est calculé. » Une réponse apparaît. Elle est claire. Convaincante. Mais parle-t-elle vraiment du code que vous venez de changer ? C’est cette petite enquête que nous allons mener.

Commençons par votre espace de travail. Vous y trouvez la conversation, les fichiers de votre projet et les outils qui permettent de les lire. L’application doit réunir les informations utiles à votre question. Ouvrir une conversation ne donne pas au modèle une vue sur tout votre ordinateur. Il faut lui apporter ce dont il a besoin.

Vient ensuite le service du modèle. Il reçoit la demande et la confie à un moteur d’inférence. Ce programme fait fonctionner un modèle déjà entraîné pour obtenir une réponse. C’est cela, faire de l’inférence. On utilise ce que le modèle a appris ; on ne recommence pas son entraînement à chaque question.

Enfin, il y a les machines de calcul. Elles fournissent la mémoire, les processeurs et les connexions nécessaires. Plusieurs de ces fonctions peuvent être réunies sur votre ordinateur. Elles peuvent aussi être réparties sur des serveurs distants. La distance change, mais notre enquête suit toujours les mêmes étapes : l’espace de travail, le service, puis les machines.

Nous garderons cette fonction de calcul de total comme fil conducteur. Les petits chiffres et les machines du dessin sont des exemples pour comprendre. Nous allons suivre les données jusqu’au calcul, puis revenir à la réponse. À chaque étape, une question simple : qu’est-ce qui doit se passer ici pour que la suite fonctionne ? Partons du point le plus proche de vous : le code que l’agent doit expliquer.

### Sources

- [Kiro Crew — architecture et démarrage](https://kiro.dev/docs/crew/) — Documentation consultée le 2 décembre 2026. Interfaces et gateway ; illustration du trajet, pas démonstration exécutée.

## 02 — Quelles informations le modèle reçoit-il ?

Le **contexte** est l’ensemble des informations fournies au modèle pour cet appel : question, instructions, code et messages retenus.

Un fichier présent sur votre disque n’a pas forcément été lu ni envoyé. Dans notre exemple, le modèle doit recevoir le code qui multiplie les prix par les quantités, puis additionne les montants.

### Narration

Notre enquête commence avec une différence toute simple : le fichier existe sur votre disque, mais le modèle l’a-t-il reçu ? Le nom de la fonction ne suffit pas. Pour expliquer le calcul que vous venez de modifier, il lui faut le bon extrait de code.

Regardez le code affiché. Pour chaque ligne d’une commande, la fonction multiplie le prix par la quantité. Elle additionne ensuite les montants. Avec un prix de dix euros et une quantité de trois, cette ligne compte pour trente euros. C’est ce calcul que le modèle doit expliquer.

Le contexte rassemble les informations envoyées pour cet appel au modèle. Il peut contenir votre question, les instructions du projet, cet extrait de code et des messages précédents. Votre projet peut compter des centaines de fichiers. Le contexte contient seulement ce que l’application a choisi de transmettre, dans la limite de ce que le modèle peut accepter.

L’historique de la conversation demande la même attention. Ce que vous voyez à l’écran n’est pas forcément transmis en entier à chaque appel. Une longue discussion peut être résumée. Certains passages peuvent être retrouvés à la demande. Nous verrons ces méthodes plus tard. Pour le moment, vérifiez une chose simple : l’information nécessaire était-elle bien disponible pour cette réponse ?

Imaginez maintenant que l’application envoie un ancien extrait. Le modèle peut donner une explication très soignée de l’ancienne règle ! Il faut donc retrouver le fichier lu et le contenu transmis. Nous savons quoi chercher. Reste à comprendre comment l’agent obtient ce code sans que vous ayez à le copier vous-même.

### Sources

- [Kiro Crew — Chat](https://kiro.dev/docs/crew/chat/) — Documentation consultée le 2 décembre 2026. Contexte, fichiers, sessions ; les contrôles précis dépendent de la version.
- [Transformers — Tokenization algorithms](https://huggingface.co/docs/transformers/main/en/tokenizer_summary) — Branche main consultée le 2 décembre 2026 ; notions, pas procédure d’installation. Découpage variable ; le dessin de la leçon est fictif.

## 03 — Comment l’agent lit-il un fichier ?

Le modèle peut **demander à un outil de lire un fichier**. Un programme reçoit cette demande et exécute l’outil si les règles de la configuration le permettent. Le résultat est ensuite fourni au modèle.

Demander une lecture, réussir la lecture et utiliser son résultat sont trois étapes différentes.

### Narration

Vous pourriez copier la fonction dans la conversation. Mais vous avez demandé à l’agent de se débrouiller dans le projet. Il doit donc retrouver le fichier, puis le lire. C’est là qu’intervient un outil. Le modèle choisit une action ; un programme doit encore l’exécuter.

Le modèle demande d’abord à lire un fichier. Il fournit une demande précise, par exemple le chemin du fichier à ouvrir. Le programme qui fait fonctionner l’agent reçoit cette demande. On appelle ce programme le runtime. Il fait appliquer les règles prévues et lance l’outil lorsque l’action est permise. Les contrôles exacts dépendent du moteur d’agent et de sa configuration.

L’outil renvoie ensuite le contenu du fichier. Ce contenu est ajouté aux informations disponibles. Un nouvel appel au modèle peut alors utiliser le code pour rédiger l’explication. Vous avez écrit un seul message, mais le travail peut donc demander plusieurs appels au modèle : un premier pour choisir l’action, puis un autre après la lecture. Des recherches supplémentaires peuvent en ajouter.

Si le fichier est introuvable, l’outil doit le signaler. Le modèle peut chercher un autre chemin autorisé ou vous demander une précision. Dire « j’ai vérifié le fichier » ne suffit pas. Pour savoir si la vérification a eu lieu, il faut retrouver le résultat de la lecture. C’est une différence très pratique lorsque vous relisez le travail d’un agent.

Voilà la boucle : le modèle demande une lecture, le runtime fait exécuter l’outil si l’action est permise, puis le résultat revient au modèle. Une seule question de votre part peut donc entraîner plusieurs appels. Dans notre cas, le fichier a bien été lu. Nous pouvons maintenant suivre la demande qui transporte ce code jusqu’au service du modèle.

### Sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 2 décembre 2026. Exécution et contrôle des outils ; le comportement dépend aussi du harness. Aucune garantie universelle de filtrage pour tous les backends.

## 04 — Comment l’application appelle-t-elle le modèle ?

Une **API — Application Programming Interface** définit comment un logiciel en appelle un autre : informations à envoyer, nom du modèle et forme de la réponse.

Par exemple, vLLM peut proposer une API compatible avec des interfaces OpenAI tout en exécutant un autre modèle. Il faut vérifier les fonctions dont on a besoin.

### Narration

Le bon code est prêt. L’agent doit maintenant le transmettre au service avec votre question. Comment ces deux logiciels se comprennent-ils ? Grâce à une API, pour Application Programming Interface : des règles communes pour envoyer une demande et recevoir une réponse.

L’API indique quelles informations envoyer. Elle prévoit, par exemple, un champ pour les messages et un champ pour le nom du modèle. Elle décrit aussi la forme de la réponse. L’application peut ainsi appeler le service sans connaître tous les détails de son fonctionnement interne.

Le même format d’API peut être utilisé par plusieurs services. Un moteur ouvert comme vLLM propose des interfaces compatibles avec celles d’OpenAI. Il peut pourtant exécuter un autre modèle, sur des serveurs que vous avez choisis. Le format de la demande, le modèle utilisé et le lieu d’hébergement sont donc trois choix différents. Il faut quand même vérifier la compatibilité des fonctions utiles : les services ne proposent pas tous exactement les mêmes possibilités.

Le service prépare ensuite le travail. Une passerelle peut vérifier votre accès, choisir le modèle demandé et appliquer une limite d’usage. Le moteur d’inférence décide quand exécuter la demande et organise les calculs. Ces deux rôles peuvent être réunis dans un même logiciel. Le dessin les sépare pour expliquer leur travail.

Supposons que trente demandes soient déjà en cours. La vôtre peut attendre son tour. Cette attente n’est pas encore le calcul de votre réponse. Un refus d’accès peut même arrêter la demande avant ce calcul. Pour notre enquête, tout se passe bien : la demande est acceptée. Mais le modèle ne traite pas directement les phrases et le code comme nous les lisons. Il faut d’abord les transformer en tokens.

### Sources

- [vLLM — Online Serving](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 2 décembre 2026. Exemple concret d’un moteur ouvert avec interface compatible ; pas équivalence de toutes les fonctions.

## 05 — Comment le texte devient-il des tokens ?

Le **tokenizer** découpe le texte en éléments appelés **tokens**, puis leur associe des identifiants. Un token peut être un mot, une partie de mot ou de la ponctuation.

Il faut distinguer les paramètres du modèle, le texte fourni pour la demande et les résultats de calcul gardés pendant sa réponse. Le découpage montré dans le schéma est inventé.

### Narration

La demande est arrivée, avec votre question et le code. Regardez-les : nous voyons des mots et des lignes de programme. Le modèle, lui, travaille avec des nombres. Le tokenizer fait le passage de l’un à l’autre. Il découpe le texte en éléments de son vocabulaire, les tokens, puis leur associe des identifiants.

Prenons les mots explique le total. Le dessin montre un découpage en petits morceaux. C’est un exemple inventé : un vrai tokenizer peut découper autrement. Un mot courant peut tenir dans un token ; un autre peut demander plusieurs tokens. Des espaces, des signes et des morceaux de code peuvent aussi entrer dans ce découpage. Compter les mots ne donne donc pas le nombre exact de tokens.

Gardons trois choses distinctes. Les paramètres, aussi appelés poids, sont les valeurs apprises pendant l’entraînement. Ils définissent le modèle. Les tokens d’entrée représentent les informations fournies pour votre demande. Enfin, le calcul produit des résultats intermédiaires, dont certains sont gardés en mémoire pendant la réponse.

Ajouter du code à la question modifie ce que le modèle reçoit. Cela ne modifie pas automatiquement ses paramètres. Par exemple, vous pouvez lui fournir le calcul d’une remise propre à votre entreprise. Il peut utiliser cette règle pour répondre sans avoir été entraîné à nouveau sur votre projet. L’application peut aussi garder la conversation, mais conserver un message et réentraîner un modèle sont deux opérations différentes.

Dans notre exemple, ajouter le fichier donne donc au modèle de nouvelles informations, sans changer ses poids. Cela augmente aussi le travail à faire sur l’entrée. Même si vous voulez seulement deux phrases de réponse, le code fourni doit être traité. C’est la prochaine étape de notre trajet : le prefill. Ensuite viendra le decode, qui construit la réponse.

### Sources

- [Transformers — Tokenization algorithms](https://huggingface.co/docs/transformers/main/en/tokenizer_summary) — Branche main consultée le 2 décembre 2026 ; notions, pas procédure d’installation. Découpage variable ; le dessin de la leçon est fictif.

## 06 — Prefill : traiter la question et ses documents

Le **prefill** traite les tokens déjà fournis : question, instructions, code et autres documents. Pour le modèle illustré, il prépare aussi les calculs qui permettent de choisir le premier token de réponse.

Un long document peut demander du travail même pour une réponse courte. Le **prefix caching** peut éviter de recalculer un début de demande déjà traité, sous certaines conditions.

### Narration

Les tokens sont prêts. Avant de vous répondre, le modèle doit traiter ce qu’on lui a donné : votre question, les instructions et le code. Ce premier travail s’appelle le prefill. Pendant que vous attendez les premiers mots à l’écran, cette étape peut déjà occuper les machines.

Regardez la suite de tokens d’entrée. Le moteur peut faire des calculs sur plusieurs positions en même temps. Cela ne veut pas dire que toutes les positions utilisent librement toutes les autres : le modèle suit ses règles pour tenir compte du texte précédent. Nous verrons ce détail dans la leçon sur les Transformers. Ici, l’idée utile est simple : traiter l’entrée demande du calcul, même si ce texte était déjà écrit avant votre question.

À la fin du prefill, le calcul de la dernière position fournit les scores utilisés pour choisir le premier token de réponse. Nous suivons ici un modèle qui construit du texte en s’appuyant sur ce qui précède. C’est ce qu’on appelle un modèle autoregressif. La suite de la réponse sera produite pendant le decode.

Imaginez maintenant que vous ajoutiez cinquante pages de documentation à la même petite question. Même si vous demandez seulement deux phrases de réponse, le modèle doit traiter les informations retenues. Ce travail peut allonger le délai avant le premier résultat. Le nombre de mots de la réponse ne suffit donc pas à prévoir ce délai.

Une partie du travail peut parfois être réutilisée. Si plusieurs demandes commencent par le même texte et que ses calculs sont encore disponibles, le moteur peut éviter de les refaire. C’est le prefix caching. Cela dépend du modèle, du moteur et de leurs réglages. Il reste bien une nouvelle question à traiter et une réponse à produire. Justement, le premier token peut maintenant être choisi. Voyons comment la suite arrive.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Branche main consultée le 2 décembre 2026. Génération autoregressive et états Key/Value réutilisés.
- [vLLM — Automatic Prefix Caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 2 décembre 2026. Réutiliser un préfixe calculé ; ce n’est pas recopier une réponse.
- [NVIDIA Dynamo — Disaggregated Serving](https://docs.nvidia.com/dynamo/v1.6.2/knowledge-base/concepts/system-architecture/disaggregated-serving) — v1.6.2 ; page latest identifiée comme stable à la consultation. Séparer les ressources prefill/decode et transférer les états ; exemple, pas obligation de produit.

## 07 — Decode : produire la suite de la réponse

Pendant le **decode**, le modèle prolonge sa réponse en tenant compte de ce qui précède.

Le **KV cache — Key/Value cache** garde des résultats de calcul de l’attention pour pouvoir les réutiliser. Les poids, ce cache et les autres calculs occupent tous de la mémoire. Le streaming envoie du texte au fil de sa production.

### Narration

Le premier token est choisi. La réponse peut commencer : « Cette fonction… » Mais elle n’est pas encore écrite en entier. Dans le cas simple que nous suivons, le modèle ajoute un token, puis calcule le suivant à partir de ce qui précède. Cette étape s’appelle le decode.

Pour éviter de refaire certains calculs, le moteur garde des résultats de l’attention en mémoire. Ils sont organisés en clés et en valeurs, appelées keys et values en anglais. Leur ensemble porte le nom de KV cache. Nous expliquerons l’attention plus tard ; pour suivre le trajet aujourd’hui, il suffit de savoir que ce cache permet de réutiliser une partie des calculs déjà faits.

La mémoire sert donc à plusieurs choses. Elle contient les poids du modèle, le cache des demandes en cours et de la place pour les autres calculs. Une conversation plus longue peut demander davantage de cache. Plusieurs conversations en même temps peuvent aussi prendre plus de place, alors que les poids du modèle n’ont pas changé.

Pendant ce temps, l’application peut recevoir le texte au fur et à mesure. C’est le streaming. Dans notre exemple, vous voyez d’abord le début de l’explication, puis la suite sur les prix et les quantités. Le logiciel peut envoyer plusieurs tokens dans un même morceau de réponse. Un morceau reçu, un token et un mot ne sont donc pas forcément la même chose.

Vous voyez maintenant pourquoi une pause à l’écran peut avoir plusieurs causes. Le moteur peut encore calculer ; le réseau ou l’interface peuvent aussi retarder l’affichage. Et pendant tout ce travail, les poids et le cache occupent de la mémoire. Prenons un moment pour compter cette place : cela va expliquer pourquoi un modèle peut se charger, puis refuser une nouvelle demande.

### Sources

- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Branche main consultée le 2 décembre 2026. Génération autoregressive et états Key/Value réutilisés.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Branche main consultée le 2 décembre 2026. Mémoire du cache ; croissance et limites dépendantes de l’architecture.

## 08 — Pourquoi les poids ne sont-ils pas toute la mémoire ?

Exemple : **8 milliards de paramètres × 2 octets = 16 Go pour les poids seuls**. On suppose ici un stockage à 16 bits par paramètre et des unités décimales.

Sur une carte de 32 Go, les 16 Go restants au maximum doivent aussi accueillir le moteur, le cache et les autres calculs. Ces chiffres ne suffisent pas à calculer un nombre d’utilisateurs.

### Narration

Notre demande avance, mais imaginons qu’une deuxième arrive et soit refusée faute de mémoire. Pourtant, le modèle est déjà chargé ! Pour comprendre, commençons par les poids. Notre exemple porte sur un modèle de huit milliards de paramètres. Un paramètre est une valeur numérique. Ici, chaque valeur est stockée sur seize bits, soit deux octets.

Huit milliards de paramètres multipliés par deux octets donnent seize milliards d’octets. Cela représente seize gigaoctets pour les poids seuls, avec les unités décimales utilisées dans cet exemple. Le calcul ne comprend ni le cache des conversations, ni la place nécessaire aux autres calculs, ni celle du moteur.

Prenons maintenant une carte de trente-deux gigaoctets. Après avoir chargé les seize gigaoctets de poids, il reste au maximum seize gigaoctets pour tout le reste. Cette place doit être partagée. On ne peut pas dire qu’elle sera entièrement disponible pour les conversations, puisque le moteur et ses calculs en utilisent aussi une partie.

Voilà pourquoi le fait de réussir à charger un modèle ne suffit pas à garantir que le service fonctionnera bien. Une nouvelle demande peut manquer de mémoire alors que les poids sont déjà chargés. Pour savoir combien de demandes peuvent passer en même temps, il faut aussi connaître leur longueur et la manière dont le moteur les traite.

On peut parfois réduire la place des poids en utilisant moins de bits par valeur. Cette famille de techniques s’appelle la quantization. Le gain dépend de la méthode ; il faut aussi vérifier la qualité des réponses. Et réduire la taille des poids ne réduit pas automatiquement tous les autres besoins de mémoire dans la même proportion.

Charger les poids est donc un début, pas toute l’installation. Il faut encore de la place pour servir les demandes. Et il reste une autre question : même si tout tient en mémoire, les données arrivent-elles assez vite jusqu’aux unités de calcul ? Une machine peut avoir assez de place et passer son temps à attendre. Suivons maintenant ces transferts.

### Sources

- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Branche main consultée le 2 décembre 2026. Mémoire du cache ; croissance et limites dépendantes de l’architecture.
- [NVIDIA — CUDA Programming Model](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html) — Documentation consultée le 2 décembre 2026. Organisation CPU/GPU et mémoire : exemple d’architecture, pas dépendance du parcours à CUDA.

## 09 — Comment les données arrivent-elles au calcul ?

Le **CPU — Central Processing Unit** prépare et coordonne le travail. Le **GPU — Graphics Processing Unit** réalise de nombreux calculs en parallèle.

Les **bus de données** transportent les informations entre composants. La capacité mémoire indique combien on stocke ; la bande passante indique combien on peut transférer par seconde. La **HBM — High Bandwidth Memory** offre une grande bande passante près du GPU.

### Narration

La mémoire a assez de place. Pourtant, l’accélérateur attend. Ce qui lui manque cette fois, ce ne sont pas des gigaoctets : ce sont les données nécessaires au prochain calcul, qui n’arrivent pas assez vite. Pour comprendre cette attente, regardons les processeurs, la mémoire et les bus de données qui les relient.

Le CPU prépare et coordonne une partie du travail. CPU signifie Central Processing Unit. GPU signifie Graphics Processing Unit. Il est conçu pour faire de nombreux calculs en parallèle. Le CPU peut organiser les échanges et lancer des opérations que le GPU va exécuter.

Les bus de données relient les composants. Un bus permet, par exemple, de transférer des données entre le processeur et une carte. D’autres connexions relient le GPU à sa mémoire. Il faut toujours préciser de quelle connexion on parle. Tous ces transferts n’ont pas la même vitesse et ne parcourent pas la même distance.

Sur beaucoup d’accélérateurs de data center, une mémoire appelée HBM est placée tout près du calcul. HBM signifie High Bandwidth Memory. Son intérêt est de pouvoir fournir beaucoup de données par seconde. D’autres machines partagent une mémoire entre plusieurs processeurs. Le détail change selon l’architecture.

La capacité et la bande passante répondent à deux questions différentes. La capacité dit combien de données tiennent dans la mémoire. La bande passante dit combien on peut en transférer par seconde. Une grande mémoire peut donc résoudre un problème de place sans résoudre un problème de vitesse.

Si le calcul attend les données, ajouter des unités de calcul ne supprime pas automatiquement l’attente. Il faut trouver le transfert qui ralentit l’ensemble. Mais une seule petite demande n’utilise pas toujours toute la machine. Notre collègue ouvre à son tour Kiro Crew et pose une question. Comment le moteur peut-il faire avancer les deux demandes sur les mêmes ressources ?

### Sources

- [NVIDIA — CUDA Programming Model](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html) — Documentation consultée le 2 décembre 2026. Organisation CPU/GPU et mémoire : exemple d’architecture, pas dépendance du parcours à CUDA.

## 10 — Comment servir plusieurs personnes à la fois ?

Le moteur peut regrouper plusieurs demandes pour les traiter ensemble : c’est le **batching**. Avec le **continuous batching**, une nouvelle demande peut entrer dans le groupe lorsqu’une place se libère.

Il faut mesurer à la fois le nombre de demandes traitées et le délai vécu par chaque personne. Le nombre d’utilisateurs seul ne décrit pas la charge.

### Narration

Nous ne sommes plus seuls : plusieurs collègues utilisent le service. Le moteur doit répartir la mémoire et le travail entre leurs demandes. Il peut en regrouper plusieurs pour mieux occuper l’accélérateur. Ce regroupement s’appelle le batching. Voyons ce que cela change pour notre demande.

Regardez les trois demandes du dessin. Elles commencent à des moments différents et ne produisent pas toutes une réponse de la même longueur. Le moteur peut faire avancer plusieurs demandes dans un même groupe de calcul. Elles ne deviennent pas pour autant une seule conversation : chacune garde ses propres données.

Quand une demande se termine, une autre peut entrer dans le groupe. C’est le continuous batching. Le moteur n’est pas obligé d’attendre que toutes les autres réponses soient finies pour ajouter du travail. Cette organisation peut aider à mieux utiliser les accélérateurs, mais le résultat dépend du modèle et des demandes.

Il faut alors regarder deux résultats. Combien de travail le service termine-t-il au total ? Et combien de temps chaque personne attend-elle ? Une organisation peut augmenter le débit global sans améliorer le délai de toutes les demandes. Il faut choisir un réglage adapté au besoin, puis le mesurer sur des exemples représentatifs.

Si la mémoire ne suffit plus, le moteur doit faire un choix. Il peut attendre qu’une place se libère, limiter le nombre de demandes en cours ou en refuser une. Ce refus ne prouve pas forcément que les poids sont trop gros : les demandes déjà actives peuvent occuper la mémoire disponible.

Trois utilisateurs ne décrivent donc pas une charge précise. Trois petites questions et trois longs documents ne demandent pas le même travail. Il faut connaître les usages pour choisir la capacité du service. Et si une machine ne suffit plus ? On peut en ajouter, mais il existe deux façons très différentes de les faire travailler. C’est notre prochaine étape.

### Sources

- [Transformers — Continuous batching](https://huggingface.co/docs/transformers/main/en/continuous_batching) — Branche main consultée le 2 décembre 2026. Des demandes peuvent entrer et sortir du lot pendant le service.
- [vLLM — Production Metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 2 décembre 2026. Mesurer attente, prefill, decode, temps au premier token et bout en bout ; périmètres à préciser.

## 11 — Du serveur à l’armoire de calcul

Un serveur peut contenir plusieurs accélérateurs. Un **rack** est une armoire qui accueille des serveurs et d’autres équipements.

Il y a deux façons différentes d’utiliser plusieurs accélérateurs : répartir un modèle entre eux, ou faire fonctionner plusieurs copies du modèle. Les connexions et le logiciel doivent organiser les échanges.

### Narration

Une machine ne suffit plus pour nos collègues. Faut-il une autre copie du modèle pour répondre à davantage de personnes ? Ou plusieurs accélérateurs pour faire tenir et fonctionner un seul modèle plus grand ? Ces deux besoins conduisent à des organisations différentes. Regardons d’abord où se trouvent les composants.

Commençons par un serveur. Il peut contenir un ou plusieurs processeurs, plusieurs accélérateurs et leur mémoire. Les composants communiquent grâce à des bus et à d’autres connexions rapides. Si le modèle est trop grand pour un seul accélérateur, le logiciel peut répartir ses calculs et ses données entre plusieurs. Ils devront alors échanger des informations pendant le traitement.

Élargissons le dessin à l’armoire. Un rack est une armoire physique. Elle accueille des serveurs, mais aussi des équipements de réseau, d’alimentation et parfois de refroidissement. Dans notre schéma, leur nombre est choisi pour expliquer l’organisation, pas pour reproduire une machine vendue par un constructeur.

Les accélérateurs qui travaillent ensemble forment un groupe de calcul. Ce groupe peut tenir dans un serveur, occuper une armoire ou traverser plusieurs armoires. L’armoire est donc le meuble ; le groupe dépend du travail organisé par le logiciel et des connexions disponibles. Chaque accélérateur peut garder sa mémoire locale. Ces mémoires ne deviennent pas automatiquement une seule grande mémoire.

Il existe aussi une autre façon d’ajouter de la capacité : faire fonctionner plusieurs copies du même modèle pour traiter des demandes différentes. C’est différent de répartir une seule demande entre plusieurs accélérateurs. Dans le premier cas, on sert davantage de demandes ; dans le second, plusieurs composants coopèrent sur un même traitement.

Ajouter des machines ajoute donc aussi des échanges à organiser. Des processeurs rapides peuvent attendre un résultat venant d’un autre serveur. Et ces serveurs doivent recevoir de l’électricité et évacuer leur chaleur. Notre trajet nous conduit maintenant au bâtiment qui rend leur fonctionnement possible : le data center.

### Sources

- [NVIDIA Dynamo — Disaggregated Serving](https://docs.nvidia.com/dynamo/v1.6.2/knowledge-base/concepts/system-architecture/disaggregated-serving) — v1.6.2 ; page latest identifiée comme stable à la consultation. Séparer les ressources prefill/decode et transférer les états ; exemple, pas obligation de produit.

## 12 — Pourquoi faut-il un data center adapté ?

Le data center fournit l’électricité, le refroidissement, le réseau et les autres services nécessaires aux machines.

Dans notre exemple inventé : **10 équipements × 1 kW = 10 kW** de puissance. Pendant **2 heures**, ils consomment **20 kWh**. Ce calcul concerne ces équipements seuls, sans le refroidissement ni les autres installations.

### Narration

Nous avons les serveurs et leurs connexions. Il reste à les faire fonctionner sans interruption. Le data center leur apporte l’électricité, évacue leur chaleur et les relie au réseau. Il assure aussi la sécurité physique et la surveillance des équipements. Regardons ce qui se passe derrière les armoires.

Suivez d’abord l’électricité. Elle arrive jusqu’aux armoires, puis aux alimentations et aux composants. Il faut que chaque partie de cette distribution supporte la puissance demandée. Une prise disponible ne garantit pas que toute l’installation puisse accueillir une nouvelle machine très puissante.

Suivez ensuite la chaleur. Les composants chauffent pendant le travail. Cette chaleur doit être récupérée et envoyée vers l’extérieur du bâtiment. Du liquide peut la recueillir près des puces. Des circuits et des échangeurs la transportent ensuite. Mais refroidir les puces avec du liquide ne précise pas encore comment la chaleur est rejetée dehors, ni combien d’eau sera consommée. Il faut suivre l’ensemble du circuit.

Prenons un calcul simple avec des valeurs inventées. Dix équipements demandent chacun un kilowatt, de façon constante, pendant deux heures. Ensemble, cela fait dix kilowatts de puissance. Au bout des deux heures, ils ont consommé vingt kilowattheures d’énergie. Nous n’avons pas compté ici le refroidissement, le réseau supplémentaire ni les autres installations.

Le kilowatt mesure une puissance : le rythme auquel on utilise l’énergie. Le kilowattheure mesure la quantité utilisée pendant une durée. Dix kilowatts pendant une heure font dix kilowattheures ; pendant deux heures, ils en font vingt. Cette différence permet de lire correctement les annonces sur les cartes, les armoires et les bâtiments.

Le modèle dépend donc de toute cette chaîne : de la mémoire disponible, des transferts, de l’électricité et du refroidissement. Revenons à notre écran. Pendant que nous suivions les machines, notre collègue attendait sa réponse. Nous pouvons maintenant comprendre ce temps d’attente, en séparant ce qui se passe avant le premier token et ce qui vient après.

### Sources

- [US Department of Energy — Data Center Design](https://www.energy.gov/sites/default/files/2024-07/best-practice-guide-data-center-design.pdf) — Révision juillet 2024 ; consultée le 2 décembre 2026. Distribution électrique, refroidissement et rejet de chaleur. Référence technique de fond, pas état du marché 2026.

## 13 — Qu’attend-on avant de lire la réponse ?

Exemple inventé : 0,3 s pour préparer et transporter la demande, 0,5 s d’attente, puis 0,7 s jusqu’au premier token. **Premier token : 1,5 s**.

Pour 40 tokens de sortie, il reste 39 intervalles. À 0,05 s par intervalle, cela ajoute 1,95 s. **Dernier token : 3,45 s**. Vérifier la réponse peut ensuite prendre du temps.

### Narration

Revenons dans Kiro Crew. La réponse commence à apparaître. Vous avez attendu quelques secondes, mais où sont-elles passées ? Il faut séparer le temps avant le premier token, le temps nécessaire pour produire la suite, puis votre propre vérification du résultat. Reprenons le trajet avec des nombres.

Voici un exemple avec des durées inventées. La préparation et le transport prennent trois dixièmes de seconde. La demande attend ensuite cinq dixièmes de seconde. Le travail jusqu’au premier token prend encore sept dixièmes de seconde. Au total, le premier token arrive après une seconde et demie.

La réponse contient maintenant quarante tokens dans notre exemple. Le premier est déjà arrivé. Il reste donc trente-neuf intervalles avant le dernier. Supposons que chaque intervalle dure cinq centièmes de seconde. La suite de la génération prend alors une seconde quatre-vingt-quinze. On n’ajoute pas un intervalle supplémentaire pour le premier token, puisque son arrivée a déjà été comptée.

Le dernier token arrive à trois secondes quarante-cinq : une seconde et demie avant le premier, puis une seconde quatre-vingt-quinze pour la suite. Cette addition montre deux façons d’améliorer l’expérience. Réduire la file d’attente fait commencer la réponse plus tôt. Accélérer la génération aide surtout lorsque la réponse est longue. L’une de ces améliorations ne garantit pas l’autre.

Il reste encore votre travail de vérification. La réponse décrit-elle bien le code fourni ? A-t-elle inventé un contrôle absent de la fonction ? Faut-il rouvrir le fichier ou demander une correction ? Une réponse rapide mais fausse peut vous faire perdre du temps ensuite.

Le temps total est maintenant décomposé. Une attente avant le premier token et une génération lente ne conduisent pas à la même enquête. Et même une réponse rapide doit être vérifiée. Retrouvons donc notre fonction de calcul de total et utilisons ce trajet pour comprendre trois problèmes que vous pourriez vraiment rencontrer.

### Sources

- [vLLM — Production Metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 2 décembre 2026. Mesurer attente, prefill, decode, temps au premier token et bout en bout ; périmètres à préciser.

## 14 — Par où commencer quand cela ne fonctionne pas ?

- **Le modèle explique le mauvais code :** vérifier le fichier lu et les informations envoyées.
- **Le début tarde, puis le texte arrive vite :** mesurer les outils, le réseau, l’attente et le prefill.
- **La demande est refusée faute de mémoire :** regarder aussi le cache et les calculs, au-delà des seuls poids.

Pour notre fonction, une bonne réponse décrit le calcul et signale que l’extrait ne contrôle pas les quantités négatives.

### Narration

Premier cas : la réponse est très claire, mais elle décrit une autre version de votre fonction. Par où commencer ? Par le fichier. L’agent a-t-il lu le bon chemin ? La lecture a-t-elle réussi ? Ce contenu est-il arrivé au modèle ? Une carte plus rapide ne corrigera pas un extrait absent ou périmé.

Deuxième cas : vous attendez longtemps avant de voir le début, puis le texte arrive vite. Regardez ce qui se passe avant le premier token. L’outil a peut-être mis du temps à lire un document. La demande a pu attendre dans une file. Le contexte peut être long à traiter. Le réseau peut aussi intervenir. Pour choisir la bonne explication, il faut les durées des étapes, par exemple dans une trace d’exécution.

Troisième cas : le modèle est chargé, mais une nouvelle demande est refusée faute de mémoire. Les poids ne sont pas les seuls à prendre de la place. Regardez aussi le cache des conversations actives et les autres calculs. Réduire le nombre de demandes simultanées ou raccourcir les entrées peut aider, mais il faut le vérifier sur la configuration utilisée.

Reprenons enfin notre fonction de calcul de total. Une bonne explication doit dire qu’elle multiplie chaque prix par sa quantité, puis additionne les montants. Si le code ne contrôle pas les quantités négatives, la réponse doit le signaler. Elle ne doit pas inventer ce contrôle. Proposer de l’ajouter serait un autre travail, avec une modification à examiner et des tests à lancer.

Notre enquête se termine là où elle avait commencé : devant une réponse sur votre code. Vous savez maintenant remonter de cette réponse au contexte, aux outils, au moteur et aux machines. Chaque étape explique ce que la suivante peut faire, ou ce qui peut la bloquer. Les exercices permettent d’essayer ce raisonnement avec d’autres nombres et d’autres symptômes. Dans la 102, nous entrerons dans le modèle pour comprendre plus précisément ce qu’il fait avec le texte.

### Sources

- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 2 décembre 2026. Exécution et contrôle des outils ; le comportement dépend aussi du harness. Aucune garantie universelle de filtrage pour tous les backends.
- [vLLM — Production Metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 2 décembre 2026. Mesurer attente, prefill, decode, temps au premier token et bout en bout ; périmètres à préciser.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Branche main consultée le 2 décembre 2026. Mémoire du cache ; croissance et limites dépendantes de l’architecture.

## Exercices facultatifs

### L’agent explique une ancienne version de votre fonction. Que vérifiez-vous en premier ?

Le fichier lu et le code envoyé au modèle.

Vérifiez que l’agent a lu le bon fichier, puis que le modèle a reçu ce contenu.

### Un modèle a 6 milliards de paramètres, stockés sur 16 bits chacun. Quelle place prennent ses poids ?

12 Go ; il faut aussi de la place pour le cache et les calculs.

6 milliards × 2 octets = 12 Go en unités décimales. Le moteur, le cache et les calculs demandent aussi de la place.

### Le début de la réponse tarde, puis le texte arrive vite. Où chercher ?

Dans les étapes avant le premier token : outils, réseau, attente et prefill.

Mesurez les étapes avant le premier token pour trouver celle qui prend du temps.

### Quatre équipements utilisent chacun 1,5 kW constants pendant 3 heures. Quelles sont la puissance totale et l’énergie consommée ?

6 kW et 18 kWh.

4 × 1,5 = 6 kW. Pendant 3 heures : 6 × 3 = 18 kWh. Le refroidissement et les autres installations ne sont pas comptés.

### La fonction multiplie les prix par les quantités sans vérifier leur signe. Quelle explication est correcte ?

Elle additionne les montants ; le code affiché ne contrôle pas les quantités négatives.

Décrivez le calcul présent et signalez le contrôle absent. On pourra proposer de l’ajouter dans un autre travail.

## Glossaire

- **Inference** : Utiliser un modèle déjà entraîné pour obtenir une réponse à partir de nouvelles données.
- **LLM** : Large Language Model : modèle de langage de grande taille. Il peut notamment produire du texte à partir du contexte reçu.
- **Token** : Morceau de texte reconnu par le tokenizer. Cela peut être un mot, une partie de mot, un espace ou un signe.
- **Contexte** : Informations fournies au modèle pour cet appel : question, instructions, code et messages retenus.
- **Runtime** : Programme qui fait fonctionner l’agent et organise ses appels aux outils.
- **API** : Application Programming Interface : règles communes qui permettent à deux logiciels de communiquer.
- **Prefill** : Étape pendant laquelle le modèle traite les informations déjà fournies et prépare le début de la réponse.
- **Decode** : Étape pendant laquelle le modèle produit la suite de la réponse en tenant compte de ce qui précède.
- **KV cache** : Key/Value cache : mémoire qui garde des calculs de l’attention pour pouvoir les réutiliser.
- **CPU** : Central Processing Unit : processeur généraliste qui prépare et coordonne une partie du travail.
- **GPU** : Graphics Processing Unit : processeur conçu pour effectuer de nombreux calculs en parallèle.
- **HBM** : High Bandwidth Memory : mémoire proche du calcul, capable de transférer beaucoup de données par seconde.
- **Bus de données** : Connexion qui transporte des données entre composants. Sa bande passante indique combien de données peuvent passer par seconde.
- **Batching** : Regrouper des demandes pour les traiter ensemble. Le continuous batching peut en ajouter lorsqu’une place se libère.
- **Rack** : Armoire qui accueille des serveurs et d’autres équipements. Un groupe de calcul peut occuper plusieurs armoires.
- **kW et kWh** : Le kilowatt mesure une puissance. Le kilowattheure mesure une énergie : 1 kW utilisé pendant 1 heure représente 1 kWh.

## Registre des sources

- [Kiro Crew — architecture et démarrage](https://kiro.dev/docs/crew/) — Documentation consultée le 2 décembre 2026. Interfaces et gateway ; illustration du trajet, pas démonstration exécutée.
- [Kiro Crew — Chat](https://kiro.dev/docs/crew/chat/) — Documentation consultée le 2 décembre 2026. Contexte, fichiers, sessions ; les contrôles précis dépendent de la version.
- [Kiro Crew — Security](https://kiro.dev/docs/crew/security/) — Documentation consultée le 2 décembre 2026. Exécution et contrôle des outils ; le comportement dépend aussi du harness. Aucune garantie universelle de filtrage pour tous les backends.
- [vLLM — Online Serving](https://docs.vllm.ai/en/latest/serving/online_serving/) — Documentation consultée le 2 décembre 2026. Exemple concret d’un moteur ouvert avec interface compatible ; pas équivalence de toutes les fonctions.
- [Transformers — Tokenization algorithms](https://huggingface.co/docs/transformers/main/en/tokenizer_summary) — Branche main consultée le 2 décembre 2026 ; notions, pas procédure d’installation. Découpage variable ; le dessin de la leçon est fictif.
- [Transformers — How caching works](https://huggingface.co/docs/transformers/main/en/cache_explanation) — Branche main consultée le 2 décembre 2026. Génération autoregressive et états Key/Value réutilisés.
- [Transformers — Cache strategies](https://huggingface.co/docs/transformers/main/en/kv_cache) — Branche main consultée le 2 décembre 2026. Mémoire du cache ; croissance et limites dépendantes de l’architecture.
- [vLLM — Automatic Prefix Caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) — Documentation consultée le 2 décembre 2026. Réutiliser un préfixe calculé ; ce n’est pas recopier une réponse.
- [Transformers — Continuous batching](https://huggingface.co/docs/transformers/main/en/continuous_batching) — Branche main consultée le 2 décembre 2026. Des demandes peuvent entrer et sortir du lot pendant le service.
- [NVIDIA Dynamo — Disaggregated Serving](https://docs.nvidia.com/dynamo/v1.6.2/knowledge-base/concepts/system-architecture/disaggregated-serving) — v1.6.2 ; page latest identifiée comme stable à la consultation. Séparer les ressources prefill/decode et transférer les états ; exemple, pas obligation de produit.
- [NVIDIA — CUDA Programming Model](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html) — Documentation consultée le 2 décembre 2026. Organisation CPU/GPU et mémoire : exemple d’architecture, pas dépendance du parcours à CUDA.
- [vLLM — Production Metrics](https://docs.vllm.ai/en/latest/usage/metrics/) — Documentation consultée le 2 décembre 2026. Mesurer attente, prefill, decode, temps au premier token et bout en bout ; périmètres à préciser.
- [US Department of Energy — Data Center Design](https://www.energy.gov/sites/default/files/2024-07/best-practice-guide-data-center-design.pdf) — Révision juillet 2024 ; consultée le 2 décembre 2026. Distribution électrique, refroidissement et rejet de chaleur. Référence technique de fond, pas état du marché 2026.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
