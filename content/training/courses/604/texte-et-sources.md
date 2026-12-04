# 604 — Décider : tester, investir, louer ou préparer un repli

Transformer le parcours en décision : financer un pilote borné, comparer quelques chemins, mesurer le travail utile puis décider quoi étendre, spécialiser, modifier ou arrêter.

## Objectif

Construire une décision d’entreprise à partir des usages, des essais et de la situation du marché.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — La décision à financer est un apprentissage borné

Cas de travail inventé : **4 semaines, 20 volontaires, plafond 12 000 €**. Deux activités et un nombre limité de candidats.

### Narration

Notre entreprise a terminé le parcours technique, regardé le marché et réévalué ses risques. Elle veut maintenant décider : doit-elle acheter des GPU, louer une capacité, utiliser un opérateur ou garder seulement un repli ? La première décision utile peut être beaucoup plus petite qu’un investissement complet. Elle consiste à financer une qualification qui produira les informations manquantes.

Nous prenons un pilote fictif de quatre semaines, avec vingt utilisateurs volontaires et un plafond de douze mille euros. Ces nombres ne sont ni un devis ni un budget conseillé à toute entreprise. Ils donnent un cadre à notre raisonnement. Le responsable doit pouvoir arrêter l’expérience, limiter les données et décider ce qui sera fait des résultats. Sans ces conditions, le pilote risque de devenir un service permanent sans décision explicite.

Deux activités sont retenues : préparer une correction de code et produire une synthèse documentaire sourcée. Le service actuel sert de référence. Une première alternative est un modèle ouvert chez un opérateur européen. Une seconde, si elle est réalisable dans le budget et le délai, place notre moteur sur des GPU loués. Nous n’essayons pas simultanément tous les modèles et tous les clouds.

L’objectif est une réponse pour l’entreprise : quelles tâches peut-elle servir avec quelle qualité, quel coût complet et quelle continuité ? Le pilote doit aussi dire qui sait exploiter le chemin retenu. Une démonstration réussie par une seule personne ne répond pas encore à ce besoin de service collectif.

Nous allons construire la décision dans cet ordre : critères de sortie, prérequis, chemins à comparer, mesures, exercice de reprise et arbitrage. Chaque étape produit un document court et un résultat observable. À la fin, l’entreprise pourra étendre, spécialiser, modifier ou arrêter le projet avec des raisons compréhensibles, plutôt que conclure seulement que le modèle semble intéressant.

### Sources

- [Google : vLLM sur GPU cloud](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin à qualifier pour modèle, région, capacité et support précis.
- [Mistral : service d’inférence](https://mistral.ai/cloud/inference/) — Source consultée le 2026-12-04. Exemple de voie opérée, sans présumer la capacité attribuée au pilote.
- [Scaleway : API et déploiement dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Autres voies managées ; périmètre et conditions du service exact.

## 02 — Écrire les critères avant de choisir le gagnant

Écrire les conditions de succès avant le résultat. **18/20** est un seuil interne fictif, pas une preuve de performance générale.

### Narration

Le premier atelier rassemble un responsable métier, un responsable technique et les personnes chargées des données et des risques. Ils choisissent quelques travaux déjà connus. Pour une correction de code, ils demandent un test du défaut, un changement limité et les vérifications attendues. Pour la synthèse, ils définissent les questions, les sources et les informations indispensables. Ce ne sont pas de nouveaux concepts ; ce sont les critères qui décideront du pilote.

L’acceptation distingue les conditions obligatoires et les améliorations souhaitables. Une fuite de données ou une action non autorisée ne devient pas acceptable parce que le modèle répond vite. Une baisse modérée de confort peut être tolérée pour un chemin de repli. La grille de décision doit rendre ces différences visibles avant que les résultats n’arrivent.

Notre hypothèse fictive demande au moins dix-huit tâches acceptées sur vingt dans chaque activité, aucune action hors périmètre et une reprise par un autre membre de l’équipe. Le délai et le temps humain sont relevés séparément. Vingt tâches donnent un premier signal de qualification, pas une estimation précise de performance sur tous les travaux futurs. Les cas rares mais graves sont testés explicitement.

Le choix du corpus compte autant que le seuil. Il contient des tâches ordinaires, des documents longs, des informations absentes et des demandes ambiguës qui doivent provoquer une clarification. Il ne contient pas seulement les exemples que l’auteur du pilote sait déjà faire réussir. Les résultats refusés restent dans les comptes et leurs raisons sont conservées.

Le document final de cette étape tient sur une page : usages, données autorisées, critères, responsables, budget, durée et décisions possibles. L’équipe y note aussi les exclusions. Un pilote documentaire qui ne traite pas les images ne prétend pas avoir qualifié une capacité multimodale. Ce cadrage évite de découvrir à la fin que les participants ne cherchaient pas à répondre à la même question.

### Sources

- [vLLM : benchmark de service](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Source consultée le 2026-12-04. Mesurer une charge de service ; aucun benchmark de modèle exécuté ici.
- [ANSSI : qualification d’offres cloud](https://cyber.gouv.fr/enjeux-technologiques/cloud/faq-qualification-secnumcloud/) — Source consultée le 2026-12-04. Périmètre précis, pas équivalence automatique de tous les services.

## 03 — Trois prérequis qui ne se règlent pas par une commande

Trois prérequis : **responsables et relais ; données et droits ; budget et arrêt**.

### Narration

Le premier prérequis est une responsabilité claire. Une personne porte la décision métier, une autre la conduite technique, et un relais peut reprendre pendant une absence. Les disponibilités sont réelles, pas simplement indiquées dans un organigramme. Le pilote prévoit du temps pour analyser les erreurs, mettre à jour les instructions et expliquer les résultats aux utilisateurs.

Le deuxième prérequis concerne les données et les droits. Les participants savent quels documents et quels dépôts ils peuvent utiliser. La sécurité et les achats examinent le chemin d’hébergement et les conditions du modèle retenu. La licence de GLM cinq point trois, par exemple, doit être lue pour l’usage et le groupe concernés. Le nom open weight ne remplace pas cette vérification.

Le troisième prérequis est un budget contrôlable avec une règle d’arrêt. Les ressources, les durées, le stockage et les services annexes sont identifiés. Une alerte de coût doit arriver assez tôt pour agir. Le responsable peut arrêter une tâche et déprovisionner une ressource selon la procédure autorisée. Un plafond dans une présentation ne constitue pas à lui seul un contrôle de dépense.

Ces trois conditions permettent une expérience utile même avec des moyens modestes. Elles évitent de charger des données non prévues, de laisser des machines facturées après l’essai ou de dépendre d’un seul auteur. Elles s’appliquent aussi lorsque l’opérateur fournit une grande partie de la pile. L’entreprise doit toujours savoir ce qu’elle lui délègue et ce qu’elle conserve.

L’étape se termine par un accord sur la charte du pilote. Il ne s’agit pas de lancer une série d’approbations sans fin : les validations sont rassemblées autour d’un périmètre concret. Si une condition manque, l’équipe peut travailler sur un corpus public ou de démonstration pendant qu’elle la résout. Elle ne présente pas cette préparation limitée comme un test de production achevé.

### Sources

- [GLM-5.3 : licence](https://huggingface.co/zai-org/GLM-5.3/raw/main/LICENSE) — Source consultée le 2026-12-04. Conditions du candidat à vérifier pour l’activité et le groupe.
- [ANSSI : qualification d’offres cloud](https://cyber.gouv.fr/enjeux-technologiques/cloud/faq-qualification-secnumcloud/) — Source consultée le 2026-12-04. Périmètre précis, pas équivalence automatique de tous les services.
- [Scaleway : API et déploiement dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Autres voies managées ; périmètre et conditions du service exact.

## 04 — Sans GPU interne, qualifier une location exploitable

Sans GPU interne, une location peut qualifier poids et moteur. Vérifier avec le fournisseur **modèle, recette, région, capacité et support**.

### Narration

Notre entreprise n’a pas acheté de serveur GPU. Cela n’empêche pas de tester la chaîne logicielle. La variante Google utilise une capacité louée et un chemin documenté de service avec vLLM. Le même raisonnement peut être appliqué à un opérateur offrant les moyens nécessaires. La question est de savoir si le chemin exact peut être mis à disposition dans le délai du pilote.

L’équipe prépare une fiche pour le fournisseur : poids et révision, licence, moteur et version, format, mémoire, nombre de GPU, région, réseau privé et charge attendue. Elle demande qui prend en charge les mises à jour, les incidents et le support. GLM peut être un candidat ; sa présence dans le dossier ne vaut ni accord d’hébergement ni allocation automatique de GPU.

Elle distingue le moteur de la passerelle. Si LiteLLM est choisi pour router et suivre les appels, il apparaît comme un composant identifié avec son exploitant. vLLM ou SGLang exécute le modèle dans le chemin retenu. La proposition ne doit pas laisser croire que le fournisseur fournit par défaut chaque brique parce qu’une documentation montre un exemple d’inférence.

Le premier contrôle est une tâche courte sur données autorisées. Le suivant ajoute deux ou trois utilisateurs en concurrence. Ensuite seulement, l’équipe élargit la charge jusqu’au profil choisi pour l’essai. Elle note la configuration exacte à chaque étape. Un quota accordé, un conteneur démarré et une tâche achevée correspondent à trois preuves différentes.

Cette location conserve une dépendance à l’opérateur pour le matériel, la région et les conditions de capacité. Elle peut néanmoins servir à maîtriser poids, moteur, outils et évaluation avant un achat. Le pilote doit préciser quelle question d’autonomie il teste. Il ne faut pas rejeter un apprentissage utile au motif qu’il ne démontre pas immédiatement une souveraineté industrielle complète.

### Sources

- [Google : vLLM sur GPU cloud](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin à qualifier pour modèle, région, capacité et support précis.
- [vLLM : benchmark de service](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Source consultée le 2026-12-04. Mesurer une charge de service ; aucun benchmark de modèle exécuté ici.
- [SGLang : dépôt officiel](https://github.com/sgl-project/sglang) — Source consultée le 2026-12-04. Moteur partagé, à épingler avec recette et matériel.

## 05 — Comparer des parcours complets sur les mêmes travaux

Mesurer des parcours complets : essais ratés, cache, outils, temps humain et qualité.

### Narration

La référence et les candidats reçoivent maintenant les mêmes tâches, avec les mêmes informations autorisées. Les consignes peuvent nécessiter une adaptation propre au modèle ; cette adaptation est conservée et son temps est compté. Le but n’est pas d’imposer artificiellement le même prompt à tout prix. Il est de comparer des parcours que l’équipe pourrait réellement exploiter.

Les paramètres sont notés : modèle exact, niveau d’effort, limite de sortie, outils, concurrence, cache et version du moteur. Une seule modification importante à la fois facilite l’explication d’un écart. Sinon, une amélioration peut venir du modèle, d’un outil nouveau ou simplement d’un contexte mieux choisi, sans que l’équipe sache quelle partie reproduire.

Le compte rendu contient les résultats acceptés et les échecs. Il relève le temps jusqu’au premier résultat utile, le temps total et les minutes de reprise humaine. Pour le service partagé, l’équipe ajoute la distribution des délais et le comportement pendant un pic. Une bonne moyenne peut cacher quelques attentes incompatibles avec le travail.

Le compte rendu garde également les tâches interrompues. Une requête annulée peut avoir consommé du calcul sans produire un résultat accepté. L’exclure des coûts améliorerait artificiellement le candidat ; l’exclure des erreurs masquerait le travail encore à faire.

L’ordre des essais et les effets de cache sont documentés. Une première exécution froide n’est pas directement équivalente à une répétition chaude. Les mêmes conditions sont utilisées pour la question comparée, ou les deux situations sont présentées séparément. La qualité est appréciée sur des critères conservés, avec une revue indépendante lorsque c’est possible.

Le pilote ne se transforme pas en concours de démonstrations. Si une tâche nécessite plusieurs tentatives, elles restent dans son coût et son délai. Si un humain corrige discrètement le résultat, son intervention est comptée. Le dossier final peut ainsi dire ce que le système a réellement permis de terminer et ce que l’équipe a encore dû faire elle-même.

### Sources

- [vLLM : benchmark de service](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Source consultée le 2026-12-04. Mesurer une charge de service ; aucun benchmark de modèle exécuté ici.
- [SGLang : dépôt officiel](https://github.com/sgl-project/sglang) — Source consultée le 2026-12-04. Moteur partagé, à épingler avec recette et matériel.

## 06 — Passer de la facture au coût de service

Hypothèse : **8 000 € fixes + 0,20 €/dossier**, contre **1 € externe**. Seuil **10 000 dossiers**, sous capacité suffisante et qualité équivalente.

### Narration

Le budget du pilote rassemble les appels, la location, le stockage, le réseau, le support et le temps d’exploitation. Il distingue les dépenses d’apprentissage des charges récurrentes. Une semaine passée à préparer les tests ne se répète pas nécessairement chaque mois ; une astreinte ou une réservation peut en revanche continuer. Cette séparation rend le calcul futur compréhensible.

Prenons un cas fictif après qualification équivalente. Un service propre coûte huit mille euros fixes par mois et vingt centimes par dossier accepté. Une offre externe coûte un euro par dossier. Le point d’équilibre est de dix mille dossiers mensuels, puisque huit mille divisés par quatre-vingts centimes donnent dix mille. Ce calcul ne démontre pas encore la capacité de tenir le volume et le délai.

À cinq mille dossiers, le chemin propre coûte neuf mille euros contre cinq mille pour l’externe. À vingt mille dossiers, il coûte douze mille euros contre vingt mille. Si le service doit doubler son matériel ou sa couverture d’exploitation pour ce volume, les charges fixes changent. La décision utilise donc une plage de volumes, pas un unique point favorable.

L’achat est examiné avec les mêmes responsabilités que la location. Le matériel détenu mobilise du capital, un site, du support et une capacité de reprise. Le loyer peut inclure une partie de ces postes, selon le contrat. Les additionner de nouveau produirait un double compte ; les oublier rendrait l’achat artificiellement favorable.

Le budget garde aussi le recours aux services de pointe pour les cas où ils apportent une valeur. Une solution hybride peut capter une partie des économies sans forcer toutes les tâches sur un seul modèle. Le dossier indique alors la règle de répartition et le coût complet du parcours, y compris les demandes qui passent par plusieurs services avant d’être acceptées.

### Sources

- [Scaleway : API et déploiement dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Autres voies managées ; périmètre et conditions du service exact.
- [Mistral : service d’inférence](https://mistral.ai/cloud/inference/) — Source consultée le 2026-12-04. Exemple de voie opérée, sans présumer la capacité attribuée au pilote.

## 07 — Exercer le repli avant d’en avoir besoin

Exercer la reprise par un relais, avec un mode réduit accepté. Le délai seul ne suffit pas si l’auteur reste indispensable.

### Narration

Le pilote doit maintenant quitter son chemin principal. L’équipe simule une indisponibilité contrôlée, sur ses propres ressources de test. Elle ne provoque pas de panne chez un fournisseur ni dans les autres sessions. Elle reprend deux tâches prioritaires sur l’alternative préparée et mesure le délai de remise au travail.

Le collègue chargé de la reprise dispose des fichiers, des consignes, des tests et des accès autorisés. Il ne doit pas avoir besoin de la mémoire personnelle de l’auteur du pilote. L’exercice montre ce qui manque : contexte conservé dans un compte tiers, identifiant propre au service, outil absent ou autorisation jamais préparée. Chaque écart devient une action précise.

Le mode réduit est décrit à l’avance. Le modèle alternatif peut être plus lent ou ne pas traiter toutes les pièces jointes. Si le métier accepte que certaines analyses attendent, le repli peut rester utile. Il doit néanmoins conserver les conditions obligatoires de droits, de données et de qualité sur les activités ouvertes. Le mot secours ne dispense pas de ces exigences.

Notre scénario fictif demande une reprise en quatre heures. Le test met trois heures et demie mais exige deux heures d’assistance de l’auteur. L’équipe ne conclut pas simplement que le délai est respecté : cette assistance peut être indisponible le jour réel.

Elle améliore les instructions et refait l’essai avec le relais prévu. Le résultat utile est une capacité transférable.

Cet exercice répond à une autre question que le benchmark de débit. Il vérifie la continuité d’un travail complet. Les deux informations sont nécessaires avant une généralisation, avec un effort adapté à la criticité. Une entreprise peut accepter un repli manuel pour une synthèse occasionnelle et demander un chemin beaucoup plus robuste pour une opération client dépendante du modèle.

### Sources

- [Google : vLLM sur GPU cloud](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin à qualifier pour modèle, région, capacité et support précis.
- [Mistral : service d’inférence](https://mistral.ai/cloud/inference/) — Source consultée le 2026-12-04. Exemple de voie opérée, sans présumer la capacité attribuée au pilote.
- [ANSSI : qualification d’offres cloud](https://cyber.gouv.fr/enjeux-technologiques/cloud/faq-qualification-secnumcloud/) — Source consultée le 2026-12-04. Périmètre précis, pas équivalence automatique de tous les services.

## 08 — Quatre décisions possibles, toutes légitimes

Quatre sorties utiles : **étendre, spécialiser, modifier, arrêter**. Le pilote n’oblige pas à poursuivre.

**Cas complémentaire — Présenter la décision avec les limites qui changent son usage**

Écrivons maintenant le court compte rendu de notre cas fictif. Le candidat termine dix-huit corrections sur vingt et dix-neuf synthèses sur vingt. Le seuil initial est atteint pour les deux activités, aucune action hors périmètre n’a été observée et le budget du pilote est respecté. Il reste pourtant à lire les trois refus avant de décider du périmètre à ouvrir.

### Narration

Les résultats arrivent. Le responsable ne doit pas transformer le travail accompli en obligation de poursuivre. Quatre décisions restent possibles : étendre le chemin, le spécialiser, le modifier ou arrêter ce candidat. L’expérience a de la valeur si elle réduit une incertitude importante, même lorsque la première combinaison ne mérite pas une mise en production.

Étendre suppose que les conditions obligatoires sont satisfaites et que la capacité peut suivre le périmètre supplémentaire. Le plan nomme les utilisateurs, l’exploitation, le budget et la date du prochain contrôle. Une montée progressive permet de vérifier que la charge réelle reste proche de celle du pilote. Le support et le relais doivent suivre cette ouverture.

Spécialiser est souvent une bonne décision. Un candidat peut être excellent pour préparer des tests et insuffisant pour une migration complexe. L’équipe lui attribue alors les tâches qualifiées et garde un recours identifié. Elle mesure le routage et les reprises, plutôt que revendiquer une substitution totale qui serait fausse. Le portefeuille devient plus économique ou plus autonome sur ce périmètre précis.

Modifier signifie qu’un obstacle peut être traité dans une enveloppe raisonnable : moteur mal réglé, outil manquant, capacité insuffisante ou instructions de reprise incomplètes. Le dossier propose un nouvel essai ciblé avec une hypothèse et une limite. Il ne relance pas indéfiniment la même expérience en espérant un meilleur résultat.

Arrêter est approprié lorsque les conditions ou la qualité ne conviennent pas, ou lorsque le coût de correction dépasse l’intérêt du chemin. Les ressources sont libérées et les apprentissages conservés. Une autre combinaison pourra être réexaminée si le marché change. Ce qui compte est la décision expliquée, et non le nombre de GPU ou de produits que le pilote a réussi à faire démarrer.

Écrivons maintenant le court compte rendu de notre cas fictif. Le candidat termine dix-huit corrections sur vingt et dix-neuf synthèses sur vingt. Le seuil initial est atteint pour les deux activités, aucune action hors périmètre n’a été observée et le budget du pilote est respecté. Il reste pourtant à lire les trois refus avant de décider du périmètre à ouvrir.

Si les deux corrections refusées touchent un type de composant indispensable aux urgences, l’équipe ne peut pas présenter le candidat comme un repli général de maintenance. Elle peut le réserver aux composants qualifiés et conserver un autre chemin pour les urgences. Si les refus concernent des cas exclus dès le départ, cette exclusion reste visible dans la décision et dans les consignes aux utilisateurs.

La synthèse refusée mérite la même lecture. Une source absente, un document illisible et une mauvaise interprétation ne demandent pas le même remède. Ajouter une source peut relever de la préparation du travail. Corriger l’accès à un document peut relever de l’intégration. Une mauvaise interprétation persistante peut justifier un autre modèle pour cette famille de dossiers. Le mot échec ne suffit pas à choisir la suite.

Le responsable rassemble ensuite les conséquences de la décision. Combien d’utilisateurs seront ouverts ? Quelles tâches suivront le chemin courant ? Qui traitera une exception ? Quel volume est couvert par la capacité mesurée ? Le coût annoncé correspond-il à ce périmètre, ou suppose-t-il déjà une charge plus élevée qui n’a pas été démontrée ? Ces questions transforment le résultat du pilote en service défini.

La dernière ligne du compte rendu fixe la prochaine révision. Elle peut être déclenchée par une hausse de volume, un changement de modèle, un retrait annoncé ou une nouvelle offre réellement disponible. L’équipe n’a pas besoin de remettre toute sa stratégie en débat chaque semaine. Elle doit savoir quel fait rendrait ses hypothèses actuelles moins solides.

Ce document permet à la direction de choisir sans devoir relire tous les journaux techniques. Les preuves restent accessibles, mais la recommandation explique directement l’usage proposé, son intérêt et ses limites. Une bonne décision de spécialisation peut déjà apporter de la valeur. Elle n’a pas besoin d’être présentée comme une indépendance complète pour mériter d’être mise en œuvre.

### Sources

- [vLLM : benchmark de service](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Source consultée le 2026-12-04. Mesurer une charge de service ; aucun benchmark de modèle exécuté ici.
- [Scaleway : API et déploiement dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Autres voies managées ; périmètre et conditions du service exact.
- [Mistral : service d’inférence](https://mistral.ai/cloud/inference/) — Source consultée le 2026-12-04. Exemple de voie opérée, sans présumer la capacité attribuée au pilote.

## 09 — Quatre semaines avec un résultat à chaque étape

Calendrier indicatif : **S1 cadrage ; S2 comparaison ; S3 charge ; S4 reprise et décision**. La capacité et les validations peuvent modifier ce délai.

### Narration

Le calendrier du cas fictif devient maintenant un plan de travail. La première semaine prépare la charte, les accès et le corpus. Elle se termine avec une référence qui sait exécuter les tâches et un accord sur ce qui sera comparé. Si la capacité du candidat n’est pas encore attribuée, ce point reste visible ; on n’annonce pas un pilote démarré parce qu’un devis a été demandé.

La deuxième semaine fait fonctionner les candidats sur quelques tâches puis sur l’ensemble retenu. L’équipe conserve les erreurs et corrige les problèmes d’intégration qui empêchent une comparaison honnête. Elle distingue une correction de configuration et un changement d’objectif. Si elle doit changer le périmètre, elle met à jour la charte au lieu de choisir discrètement les tâches qui donnent le meilleur résultat.

La troisième semaine, le groupe compte vingt participants. Ils utilisent le service à des heures convenues. Nous ne cherchons pas un record de connexions. Nous voulons voir ce qui se passe quand plusieurs personnes travaillent en même temps.

L’équipe prévoit donc quelques créneaux plus chargés, dans les limites autorisées. Elle regarde le temps d’attente avant une réponse, puis le nombre de tâches terminées correctement. Elle compte aussi les interventions humaines et le temps passé à maintenir le service.

Ce travail fait partie du coût total, même s’il ne figure pas sur la facture du fournisseur.

La quatrième semaine exerce la reprise et prépare la décision. Le relais utilise les instructions, les ressources payantes inutiles sont arrêtées et les résultats sont rassemblés. Le responsable compare le périmètre accepté aux conditions initiales. Les limites restent explicites : certaines charges, données ou fonctions n’ont peut-être pas été testées pendant ces quatre semaines.

Ce calendrier n’est pas une promesse de délai pour tous les fournisseurs. Une validation de données, une disponibilité de GPU ou une correction importante peut le modifier. Le point essentiel est de relier chaque semaine à une information qui change la décision. Si l’obstacle rend l’expérience irréalisable dans son enveloppe, l’équipe propose un autre chemin ou arrête proprement. Elle ne laisse pas un pilote sans échéance devenir une dépense permanente.

### Sources

- [Google : vLLM sur GPU cloud](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin à qualifier pour modèle, région, capacité et support précis.
- [vLLM : benchmark de service](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Source consultée le 2026-12-04. Mesurer une charge de service ; aucun benchmark de modèle exécuté ici.
- [Scaleway : API et déploiement dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Autres voies managées ; périmètre et conditions du service exact.

## 10 — Une feuille de route révisable pour 2027

Feuille de route par preuves, veille reliée aux hypothèses et résultats réutilisables. Aucun achat nécessaire pour l’exercice.

### Narration

Notre entreprise peut maintenant construire une feuille de route par résultats. Le premier jalon n’est pas acheter une armoire. C’est disposer d’un corpus, d’un responsable et d’une référence de service. Le suivant est une alternative qui termine les tâches retenues. Puis viennent la capacité collective, le coût complet et la reprise par un autre membre de l’équipe.

L’achat de matériel est comparé lorsque la charge, les contraintes et la responsabilité d’exploitation deviennent suffisamment connues. Une location ou un service managé peut rester le bon choix durable. Un achat peut devenir pertinent pour un volume régulier et des exigences propres. Le marché fournit des options ; les mesures de l’entreprise déterminent l’usage qu’elle peut en faire.

La veille reste reliée à cette feuille de route. Un modèle plus compact peut ouvrir un nouveau matériel. Une recette de moteur peut améliorer le coût du candidat. Une offre européenne disponible peut modifier le risque d’hébergement. Chaque nouveauté est ramenée à la question utile : quelle hypothèse de notre décision change, et quel petit essai permet de le vérifier ?

Les résultats sont partagés pour éviter que chaque équipe reconstruise la même expérience. Le dossier conserve le corpus autorisé, les versions, les paramètres, les erreurs, les coûts et les instructions de reprise. Les conclusions indiquent leur date et leur périmètre. Une autre équipe peut alors réutiliser ce qui reste valable et ne refaire que la partie liée à ses propres usages.

L’exercice facultatif consiste à remplir la charte et la grille de décision fournies, sur une activité de votre équipe. Commencez par une question à laquelle les résultats pourront répondre. Ne réservez aucune ressource payante pour faire cet exercice. Vous devez surtout pouvoir expliquer ce que le pilote autorisera à décider, qui pourra le reprendre et à quel moment il faudra l’arrêter ou le faire évoluer.

### Sources

- [Google : vLLM sur GPU cloud](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin à qualifier pour modèle, région, capacité et support précis.
- [vLLM : benchmark de service](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Source consultée le 2026-12-04. Mesurer une charge de service ; aucun benchmark de modèle exécuté ici.
- [Mistral : service d’inférence](https://mistral.ai/cloud/inference/) — Source consultée le 2026-12-04. Exemple de voie opérée, sans présumer la capacité attribuée au pilote.

## Exercices facultatifs

### Le candidat est moins cher mais réalise une action hors périmètre. Quelle décision ?

Corriger cette condition obligatoire avant d’ouvrir ce périmètre.

Les conditions obligatoires ne se moyennent pas avec un avantage de prix.

### Fixe fictif 6 000 € ; variable 0,10 € ; externe 0,70 €. Quel seuil sous capacité suffisante ?

10 000 dossiers.

6 000 ÷ (0,70 − 0,10) = 10 000.

### Le fournisseur documente un conteneur vLLM. Que faut-il obtenir pour le pilote précis ?

Compatibilité, licence, région, allocation, support et responsabilités.

Cela rend le projet concret et révisable.

### Le candidat échoue sur les tâches importantes et la correction dépasse l’intérêt attendu. Quelle sortie est valable ?

Arrêter ce candidat, libérer les ressources et conserver les résultats.

Une expérience qui évite une mauvaise généralisation a produit une information utile.

## Glossaire

- **Critère de sortie** : Résultat attendu qui permet de conclure l’expérience et de choisir sa suite.
- **Qualification bornée** : Essai limité par des usages, des données, une durée, des responsables et un budget explicites.

## Registre des sources

- [Google : vLLM sur GPU cloud](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin à qualifier pour modèle, région, capacité et support précis.
- [vLLM : benchmark de service](https://docs.vllm.ai/en/latest/cli/bench/serve/) — Source consultée le 2026-12-04. Mesurer une charge de service ; aucun benchmark de modèle exécuté ici.
- [SGLang : dépôt officiel](https://github.com/sgl-project/sglang) — Source consultée le 2026-12-04. Moteur partagé, à épingler avec recette et matériel.
- [Mistral : service d’inférence](https://mistral.ai/cloud/inference/) — Source consultée le 2026-12-04. Exemple de voie opérée, sans présumer la capacité attribuée au pilote.
- [Scaleway : API et déploiement dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Autres voies managées ; périmètre et conditions du service exact.
- [GLM-5.3 : licence](https://huggingface.co/zai-org/GLM-5.3/raw/main/LICENSE) — Source consultée le 2026-12-04. Conditions du candidat à vérifier pour l’activité et le groupe.
- [ANSSI : qualification d’offres cloud](https://cyber.gouv.fr/enjeux-technologiques/cloud/faq-qualification-secnumcloud/) — Source consultée le 2026-12-04. Périmètre précis, pas équivalence automatique de tous les services.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
