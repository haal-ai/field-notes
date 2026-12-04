# 502 — Inférence : hyperscalers, clouds spécialisés et offres européennes

Une entreprise sans GPU interne doit choisir comment acheter son service : API, capacité dédiée ou moteur sur GPU loués. Suivons les acteurs et les responsabilités jusqu’à une offre réellement exploitable.

## Objectif

Comparer les services disponibles, les capacités accessibles et ce qu’une entreprise doit encore exploiter elle-même.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Un service pour le premier trimestre

Une entreprise fictive de **100 ingénieurs** cherche un service au T1 2027. Trois chemins : **API, dédié managé, GPU loués**. Les comparer sur la répartition des responsabilités et la charge réelle.

### Narration

Notre entreprise a terminé une première étude de matériel. Elle doit maintenant servir cent ingénieurs au premier trimestre deux mille vingt-sept. Certains travaillent avec un agent de code, d’autres demandent des analyses documentaires. Elle ne possède pas encore de serveur GPU. Doit-elle attendre une livraison pour commencer ? Non. Plusieurs offres permettent déjà de louer le calcul ou de consommer un service complet.

La question de cette formation est précise : qui peut prendre en charge quelle partie du service, et que garde l’entreprise à exploiter ? Nous n’allons pas refaire la description des moteurs. Nous allons regarder comment ces composants sont vendus, assemblés et accompagnés. Le même besoin peut conduire à trois contrats très différents.

Avec une API, l’équipe transmet ses requêtes à un modèle proposé par l’opérateur. Avec une capacité dédiée managée, elle achète aussi un environnement affecté à son besoin, dans les limites du contrat. Avec des GPU loués, elle peut garder la main sur le moteur et les poids, mais elle reprend davantage d’exploitation. Ces chemins ne se classent pas simplement du moins cher au plus cher.

Prenons une semaine fictive : la moitié des demandes arrive en deux heures le lundi matin. Le reste est réparti sur les jours ouvrés. Un tarif à l’heure et un tarif au token ne réagissent pas de la même façon à cette charge. L’équipe doit fournir cette distribution aux vendeurs, avec ses longueurs de contexte et les délais acceptables. Le nombre de personnes ne suffit pas à dimensionner une offre.

Nous commencerons par les acteurs qui détiennent le contrat client. Nous verrons ensuite pourquoi les logiciels ouverts permettent de nouvelles offres, puis comment les opérateurs européens occupent cet espace. Enfin, nous reviendrons à notre entreprise : elle doit obtenir une capacité attribuable et une répartition claire des responsabilités, pas seulement choisir un logo.

### Sources

- [Google Cloud : service de modèles avec vLLM](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin documenté sur GPU ; ne vaut pas accord sur une variante de modèle et une région données.
- [Generative APIs : Serverless et Dedicated Deployment](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Modèles de responsabilité, facturation et localisation ; conditions propres au service.

## 02 — Qui veut produire et vendre l’inférence ?

Les opérateurs cherchent à maîtriser calcul et distribution. La substitution de certaines charges et la concurrence pour le contrat client peuvent coexister avec une hausse des ventes NVIDIA.

### Narration

Première proposition : ils cherchent à réduire une dépendance. Les programmes Trainium, TPU et Maia, ainsi que l’effort d’OpenAI avec Broadcom, créent des alternatives de calcul. L’objectif économique cohérent est de mieux maîtriser coût, disponibilité et trajectoire technique. Microsoft va jusqu’à présenter Maia comme futur système principal d’inférence de ses propres produits et services. Notre conclusion est que la réduction de dépendance est une trajectoire sérieuse, pas une simple crainte abstraite.

Mais le remplacement sera sélectif. Les usages sont divers et le coût de portage compte. Les mêmes groupes continuent d’acheter des GPU. Des charges peuvent migrer vers une puce interne pendant que les volumes NVIDIA augmentent pour d’autres besoins. La croissance de NVIDIA ne réfute donc pas la substitution ciblée ; elle ne permet pas non plus de mesurer la part qui aurait été achetée sans alternative.

Deuxième proposition : ils cherchent à capter la production et la vente d’inférence. Les offres Bedrock, Microsoft et Google vendent déjà des modèles à l’usage ou de la capacité dédiée. En contrôlant puces, exploitation, modèles distribués et contrats clients, un opérateur peut garder davantage d’étages de valeur. Notre analyse est que cette intégration constitue l’un des mouvements structurants du marché.

La limite de l’hypothèse est la concentration finale. Les laboratoires vendent aussi directement, les modèles circulent sur plusieurs clouds et les neoclouds progressent. L’auto-hébergement et les offres européennes restent des débouchés concurrents. Il n’existe pas, dans les données rassemblées, de preuve que les trois grands finiront par contrôler toute la vente de tokens.

Ce qu’il faudra mesurer : la part des charges transférées vers les puces internes, les volumes et coûts effectivement servis, les remises et les conditions d’engagement, puis la faculté du client à changer de modèle ou d’hébergeur. Les revenus cloud agrégés ne suffisent pas à isoler cette capture de valeur.

Verdict : réduction de dépendance et montée dans la chaîne de valeur sont des interprétations fortement étayées. L’abandon général de NVIDIA et un monopole futur de l’inférence restent non démontrés.

Amazon Bedrock, Microsoft Foundry et Vertex AI chez Google commercialisent déjà l’accès à des modèles. Face à eux, Mistral, OVHcloud AI Endpoints et Scaleway Generative APIs représentent d’autres voies de distribution. L’analyse doit donc suivre à la fois qui produit le calcul et qui conserve le contrat client.

### Sources

- [Microsoft : Maia en production et extension annoncée](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/) — Source consultée le 2026-12-01. Intentions pour 2027 centrées sur les produits et services Microsoft ; ne pas généraliser à tous les clients Azure.
- [TPU Google chez Oracle : début annoncé pour 2027](https://cloud.google.com/blog/products/infrastructure/bringing-google-tpus-to-oracle-cloud-infrastructure) — Source consultée le 2026-12-01. Annonce du 27 octobre 2026, pas preuve de disponibilité générale avant 2027.
- [Jalapeño : présentation du concepteur](https://openai.com/index/openai-broadcom-jalapeno-inference-chip/) — Source consultée le 2026-12-01. Puce spécialisée présentée ; ne pas assimiler test matériel et adoption généralisée.
- [Amazon : résultats du troisième trimestre 2026](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx) — Source consultée le 2026-12-01. Prévision de dépenses d’investissement du groupe, pas uniquement IA ni AWS.
- [Tarification Amazon Bedrock](https://aws.amazon.com/bedrock/pricing/) — Source consultée le 2026-12-01. Exemples de modèles économiques par tokens ou capacité ; aucun tarif ponctuel extrapolé.
- [Facturation des modèles Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/billing-concepts) — Source consultée le 2026-12-01. Facturation à l’usage et capacité provisionnée ; services annexes distincts.
- [Tarification des modèles chez Google](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing) — Source consultée le 2026-12-01. Tokens d’entrée, sortie et cache ; périmètre dépendant du service.
- [Anthropic : distribution et architecture multi-plateforme](https://www.anthropic.com/news/anthropic-amazon-compute) — Source consultée le 2026-12-01. Capacité et distribution multi-cloud annoncées par le fournisseur.
- [Cloud Q3 2026 : croissance et parts de marché](https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion) — Source consultée le 2026-12-01. Publication du 29 octobre 2026 ; 167,7 Md$ et +55 % annoncés. IaaS, PaaS et cloud privé hébergé ; pas un marché des seuls tokens. Les comparaisons de parts reprennent les publications annuelles, avec arrondis et révisions possibles.
- [NVIDIA : trimestre clos en octobre 2026](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) — Source consultée le 2026-12-01. Résultat publié et perspectives séparées ; aucun calcul de part de marché.
- [Mistral Compute : offre et jalons de production](https://mistral.ai/cloud/) — Source consultée le 2026-12-01. Page consultée le 1 décembre 2026 ; selon le fournisseur : production GB200 en février et premiers clients externes en mars 2026. Offre de capacité dédiée ; aucun stock libre ou devis individualisé publié ici.
- [AI Endpoints : offre d’inférence](https://www.ovhcloud.com/en/public-cloud/ai-endpoints/) — Source consultée le 2026-12-01. API à l’usage ; confirmer région, modèle et garanties du service choisi.
- [Generative APIs : documentation et modalités](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-01. Inférence partagée ou dédiée managée ; vérifier l’offre et les engagements précis.

## 03 — Des moteurs partagés abaissent la barrière d’entrée

Les moteurs ouverts abaissent la barrière d’entrée. La validation métier, la compatibilité et l’exploitation restent à financer et à attribuer.

### Narration

Oui : une entreprise peut réutiliser des moteurs existants. vLLM et SGLang fournissent du code d’exécution et de service, avec des mécanismes de gestion des requêtes et de la mémoire, des optimisations et des intégrations matérielles. Leurs dépôts indiquent une licence Apache deux virgule zéro. Elle n’a donc pas à réinventer ces fonctions pour un modèle et une configuration pris en charge.

Conséquence de marché : l’accès à une capacité d’inférence n’est plus réservé aux organisations capables de concevoir un moteur. Une entreprise, un opérateur régional ou un intégrateur peut construire sur les mêmes fondations, puis se différencier par le service rendu, la proximité, les garanties et l’exploitation. Cette conclusion est une analyse de la baisse de la barrière technique, pas une preuve de rentabilité de chaque nouvel entrant.

Le coût se déplace : choix et licence du modèle, validation métier, configuration matérielle, sécurité, contrôle des accès, observation, tests de charge, mises à jour et astreinte demeurent. Un moteur ne fournit pas automatiquement une application documentaire ni un service complet garanti. Tous les modèles et formats ne sont pas pris en charge de façon équivalente sur tous les accélérateurs.

Ce qui confirme la tendance : l’apparition d’offres commerciales qui reprennent ces composants plutôt que de demander au client de les développer. Ce qui l’infirmerait partiellement : des adaptations propres à chaque modèle ou matériel si coûteuses qu’elles annuleraient l’avantage de réutilisation.

### Sources

- [vLLM : code et licence Apache 2.0](https://github.com/vllm-project/vllm) — Source consultée le 2026-12-01. Fonctions et licence ; aucune part de marché déduite des étoiles ou téléchargements.
- [SGLang : code et licence Apache 2.0](https://github.com/sgl-project/sglang) — Source consultée le 2026-12-01. Fonctions et compatibilité ; déclarations du projet, pas mesure indépendante de pénétration.
- [AI Inference 3.4 : fiche du système — juillet 2026](https://access.redhat.com/ai/system-card/red-hat-ai-inference) — Source consultée le 2026-12-01. vLLM, llm-d et optimisation ; périmètre produit, pas certification de souveraineté.
- [NIM LLM/VLM : architecture 2.1.7](https://docs.nvidia.com/nim/large-language-models/about-nim-llm/overview) — Source consultée le 2026-12-01. Documentation consultée au 1 décembre 2026 : vLLM ou SGLang par conteneur. Vérifier matrice et offre de support.

## 04 — Les grands acteurs mêlent commun et spécifique

Les publications décrivent des développements internes et des chemins ouverts précis. Une API ne révèle pas la pile complète de son fournisseur.

### Narration

Les composants internes existent, mais l’inventaire public est incomplet. Les publications d’OpenAI sur Jalapeño décrivent une co-conception du matériel et de logiciels d’exécution. Les postes d’ingénierie publiés par Anthropic attestent du travail interne sur l’inférence. Ces éléments ne révèlent pas la liste exhaustive des moteurs, bibliothèques et modifications utilisés pour chaque service.

Les grands clouds proposent aussi des chemins ouverts. AWS documente des conteneurs Large Model Inference fondés sur vLLM et une intégration SGLang à Neuron sur Trainium, annoncée en préversion. Google expose des solutions vLLM pour TPU. Microsoft décrit vLLM dans certaines offres Foundry Local sur Azure Local. Ce sont des périmètres produits précis, pas une description de tout Bedrock, Gemini ou Azure.

Le modèle économique explique le mélange. Réutiliser une base partagée réduit la duplication d’effort et attire les développeurs. Des adaptations maison peuvent ensuite optimiser un modèle propriétaire, une puce ou une charge massive. À cette échelle, un petit gain d’utilisation peut financer une ingénierie qui ne serait pas rentable pour une entreprise ordinaire.

Conclusion : l’opposition « petits acteurs sur moteurs publics, grands acteurs sur moteurs privés » est trop simple. Les briques ouvertes peuvent participer aux offres des grands acteurs ; leurs optimisations internes ne sont pas toutes accessibles. Une API compatible ne permet pas de déduire le moteur caché derrière elle. L’avantage final doit se mesurer sur le service et ses conditions, pas sur cette seule étiquette.

### Sources

- [Jalapeño : conception de l’infrastructure](https://openai.com/index/openai-broadcom-jalapeno-inference-chip/) — Source consultée le 2026-12-01. Développement interne de composants de la pile, sans inventaire complet de tous les services.
- [Jalapeño : premiers résultats et kernels](https://openai.com/index/jalapeno-first-results/) — Source consultée le 2026-12-01. Déclarations du concepteur sur son infrastructure ; aucune comparaison de performance reprise.
- [Équipe Inference Infrastructure : responsabilités publiées](https://job-boards.greenhouse.io/anthropic/jobs/5411560008) — Source consultée le 2026-12-01. Offre d’emploi sur contrôle du parc et chemin de requête ; indice de fonctions internes, pas inventaire certifié de production.
- [Équipe Inference : plateformes logicielles](https://job-boards.greenhouse.io/anthropic/jobs/5453262008) — Source consultée le 2026-12-01. Description d’ingénierie sur GPU, TPU et Trainium ; ne révèle pas toutes les bibliothèques utilisées.
- [SageMaker Large Model Inference : conteneur v20](https://builder.aws.com/content/39X1GuDEp9QR6pUj55UmP4g3vvs/large-model-inference-container-v20-launched) — Source consultée le 2026-12-01. Exemple daté de février 2026 documentant vLLM ; ne désigne pas le moteur de chaque modèle Bedrock.
- [SGLang sur Trainium : annonce AWS](https://aws.amazon.com/blogs/machine-learning/deploy-frontier-ai-models-on-aws-trainium-with-sglang-neuron/) — Source consultée le 2026-12-01. Annonce de disponibilité publique en novembre 2026 ; conserver la limite de statut indiquée par la documentation.
- [Inférence TPU : vLLM et JetStream](https://cloud.google.com/blog/products/compute/ai-hypercomputer-inference-updates-for-google-cloud-tpu-and-gpu) — Source consultée le 2026-12-01. Article du 9 mai 2025 décrivant des chemins ouverts ; pas un inventaire de la pile Gemini.
- [Moteurs de Foundry Local sur Azure Local](https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/private/foundry-local/concept-inference-runtimes) — Source consultée le 2026-12-01. ONNX Runtime et vLLM dans ce produit précis ; ne pas étendre à tout Azure.

## 05 — Ce qui se vend autour du moteur

Red Hat vend notamment un ensemble logiciel maintenu ; les opérateurs vendent capacité et exploitation ; les intégrateurs adaptent la mise en service.

### Narration

Red Hat illustre le conditionnement d’entreprise. Sa fiche produit technique AI Inference trois virgule quatre associe vLLM, optimisation des modèles et orchestration distribuée llm-d pour un déploiement sur infrastructure propre. L’acheteur évalue donc un ensemble et son cycle de vie, pas seulement la disponibilité d’un dépôt de code. Les garanties précises relèvent du produit, de la version et du contrat.

Les fournisseurs de calcul vendent une autre réduction de complexité. Mistral propose notamment des API, de l’inférence régionale et du calcul dédié ; ses pages de déploiement présentent aussi des voies dans l’environnement du client. Le projet llm-d cite Mistral parmi ses utilisateurs en production pour des modèles ouverts ; cette attribution provient du projet. Un acteur qui développe ses modèles peut donc également industrialiser des briques partagées.

Trois positions économiques se dessinent : l’éditeur/distributeur vend l’assemblage validé et son entretien ; l’opérateur vend la capacité et son exploitation ; l’intégrateur vend la mise en service adaptée au client. Une même société peut combiner ces fonctions. Il faut vérifier qui porte l’astreinte, les mises à jour et la reprise après incident.

Conclusion concurrentielle : les moteurs ouverts ouvrent un espace aux fournisseurs régionaux et aux prestataires. Les grands clouds conservent des avantages de capacité et de distribution, mais ne sont pas la seule façon d’accéder à une offre exploitable. Les marges et parts de ces activités logicielles ne sont pas publiées de manière comparable dans les sources examinées.

### Sources

- [AI Inference 3.4 : fiche du système — juillet 2026](https://access.redhat.com/ai/system-card/red-hat-ai-inference) — Source consultée le 2026-12-01. vLLM, llm-d et optimisation ; périmètre produit, pas certification de souveraineté.
- [AI Inference 3.4 : notes de version](https://docs.redhat.com/en/documentation/red_hat_ai_inference/3.4/html/release_notes/index) — Source consultée le 2026-12-01. Versions et maturité des fonctions à vérifier pour la combinaison retenue.
- [Inférence régionale et modèles ouverts — août 2026](https://mistral.ai/news/regional-inference-open-models-new-compute/) — Source consultée le 2026-12-01. Offre régionale et capacité européenne. L’usage de llm-d est cité séparément par le projet llm-d, pas affirmé par cette page.
- [Mistral Compute : offre de calcul dédiée](https://mistral.ai/cloud/) — Source consultée le 2026-12-01. Catalogue fournisseur ; capacité disponible et conditions à confirmer par devis.
- [Déploiement et exploitation dans plusieurs environnements](https://mistral.ai/our-method/) — Source consultée le 2026-12-01. Voies de déploiement ; ne prouve pas une offre universelle de construction de bâtiments clients.
- [llm-d 1.0 : exploitation continue — octobre 2026](https://llm-d.ai/blog/llm-d-v1.0-state-of-the-art-inference-ready-for-day-2) — Source consultée le 2026-12-01. Stabilité et fonctions d’exploitation annoncées par le projet ; pas part de marché.

## 06 — L’offre européenne est déjà commerciale

Mistral propose API et **Compute dédié**, avec des capacités actuelles et des projets distincts. OVHcloud, Scaleway et Nebius élargissent les options. Les mégawatts futurs ne sont pas un stock libre.

### Narration

Il existe déjà une offre à acheter. OVHcloud et Scaleway commercialisent des services d’inférence et des capacités dédiées ou GPU ; Mistral propose des points d’accès régionaux ; Nebius fournit infrastructure et inférence managée. Ces acteurs ne relèvent pas tous du même modèle économique : opérateur généraliste, laboratoire devenu fournisseur de plateforme ou spécialiste international de l’IA.

Mistral est aussi un fournisseur d’infrastructure. Mistral Compute propose de la capacité GPU dédiée et managée pour l’entraînement et l’inférence. La page Cloud indique une production sur GBdeux cent  depuis février deux mille vingt six et l’accueil de premiers clients externes en mars, selon la chronologie du fournisseur. L’offre dépasse donc les seules API de modèles. Le lancement de juin deux mille vingt cinq présentait déjà une pile intégrée, du serveur bare metal à la plateforme managée.

Trois modalités doivent être distinguées : consommer une API Mistral ; réserver de la capacité dédiée sur Mistral Compute ; ou déployer la pile Mistral dans le cloud du client, sur site ou à la périphérie. Les modalités publiques de services mentionnent ces chemins, avec un accompagnement d’intégration. Elles ne donnent pas automatiquement au client la propriété du bâtiment ou de l’ensemble du matériel.

Et la construction de centres pour les entreprises ? Mistral rassemble des engagements pluriannuels d’entreprises pour soutenir la construction de ses capacités européennes. Les European Compute Units transforment ces engagements en accès à l’infrastructure sur plusieurs années. C’est une logique de capacité construite pour servir une demande engagée, qui peut associer des partenaires d’hébergement : Digital Realty a annoncé en mai deux mille vingt six un projet d’hébergement de cluster Mistral de dix MW au campus Paris South.

Les pages consultées n’établissent pas une offre générale de construction d’un bâtiment clé en main appartenant à chaque client.

Implication de marché : Mistral concurrence aussi les fournisseurs de capacité et de plateformes privées, au-delà des vendeurs de modèles. Son ambition allant jusqu’à un GW en Europe en deux mille trente reste une trajectoire annoncée, pas un volume libre immédiatement disponible. Ses API régionales sont déjà proposées ; les garanties, la localisation, les transferts vers des sous-traitants et les conditions du dédié se vérifient dans l’offre contractuelle retenue.

OVHcloud a élargi son offre GPU et IA en novembre deux mille vingt six. Il annonce une capacité de centres permettant de fournir jusqu’à soixante mille  Btrois cent  ou trente cinq mille  Rdeux cent  : deux configurations alternatives, pas des stocks à additionner. Son intérêt concurrentiel repose sur une infrastructure existante, la maîtrise des serveurs et de leur refroidissement, et une gamme allant de l’API à l’hébergement dédié. La disponibilité et les garanties se vérifient produit par produit.

Scaleway propose des API de modèles et une inférence dédiée managée. Ce positionnement répond aux entreprises qui veulent déléguer l’exploitation tout en choisissant une offre européenne. Les données consultées n’isolent pas une capacité GPU libre ou un chiffre d’affaires d’inférence permettant de le comparer quantitativement aux deux autres acteurs français.

Nebius illustre la montée commerciale des spécialistes. Au troisième trimestre de deux mille vingt-six, son activité AI Cloud publie près d’un milliard de dollars de revenus. La croissance annoncée atteint six cent quarante-trois pour cent, sur un périmètre mondial. Ses projets de trois cent dix MW en Finlande et de deux cent quarante MW près de Lille sont des capacités finales annoncées.

Son siège à Amsterdam et ses sites européens ne transforment pas l’ensemble de ses revenus mondiaux en capacité souveraine européenne disponible.

Le constat est concret : l’offre européenne se développe réellement et permet déjà de sous-traiter une partie de l’inférence hors des trois grands clouds. Elle n’assure pas une équivalence universelle de volume, de couverture de modèles ou de garantie. Le meilleur critère n’est pas « petit contre grand », mais service attribuable, contrôle contractuel, réversibilité et solidité opérationnelle.

### Sources

- [Inférence régionale et infrastructure européenne](https://mistral.ai/news/regional-inference-open-models-new-compute/) — Source consultée le 2026-12-01. 11 août 2026 ; disponibilité des Regional Endpoints, à distinguer des projets de capacité.
- [Mistral Compute : offre et jalons de production](https://mistral.ai/cloud/) — Source consultée le 2026-12-01. Page consultée le 1 décembre 2026 ; selon le fournisseur : production GB200 en février et premiers clients externes en mars 2026. Offre de capacité dédiée ; aucun stock libre ou devis individualisé publié ici.
- [Mistral Compute : lancement de l’offre](https://mistral.ai/news/mistral-compute/) — Source consultée le 2026-12-01. 11 juin 2025 : pile intégrée du bare metal au service managé ; annonce initiale à distinguer des jalons de production de 2026.
- [Mistral : capacité dédiée, cloud privé et sur site](https://mistral.ai/our-method/) — Source consultée le 2026-12-01. Modalités de déploiement déclarées : API hébergée, Compute dédié, pile dans le cloud client et sur site. Ne démontre pas à elle seule une offre de construction civile de bâtiment pour chaque client.
- [Hébergement d’un cluster Mistral par Digital Realty](https://investor.digitalrealty.com/news-releases/news-release-details/mistral-ai-leverages-digital-realty-expand-its-ai-services) — Source consultée le 2026-12-01. Annonce du 28 mai 2026 : hébergement prévu d’un cluster 10 MW au campus Paris South ; ne pas assimiler à un centre appartenant à une entreprise cliente ni à une mise en service vérifiée.
- [AI Endpoints : offre d’inférence](https://www.ovhcloud.com/en/public-cloud/ai-endpoints/) — Source consultée le 2026-12-01. API à l’usage ; confirmer région, modèle et garanties du service choisi.
- [Nouvelles offres Cloud et IA, novembre 2026](https://corporate.ovhcloud.com/fr/newsroom/news/ovh-ai-turn-55-products/) — Source consultée le 2026-12-01. Communiqué du 19 novembre ; capacité potentielle et annonces, pas stock libre démontré.
- [Stratégie industrielle et perspectives FY2027](https://blog.ovhcloud.com/en/posts/fy2026-annual-results-fy2027-outlook/) — Source consultée le 2026-12-01. Lettre publiée en octobre 2026 ; capacités industrielles et stratégie déclarées, pas un stock GPU attribuable à un nouveau client.
- [Generative APIs : documentation et modalités](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-01. Inférence partagée ou dédiée managée ; vérifier l’offre et les engagements précis.
- [Nebius : lettre aux actionnaires Q3 2026](https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-2.htm) — Source consultée le 2026-12-01. 12 novembre 2026 : revenus AI Cloud mondiaux 973,8 M$, +643 % ; prépaiements des accords du trimestre couvrant plus de 100 % du capex associé. Ne pas généraliser à tous les contrats ou à la seule Europe.
- [Projet d’usine IA en Finlande et site français](https://nebius.com/newsroom/nebius-to-construct-310-mw-ai-factory-in-finland) — Source consultée le 2026-12-01. Annonce du 31 mars 2026 : jusqu’à 310 MW en Finlande et 240 MW près de Lille à plein déploiement ; pas capacité libre actuelle.
- [Offres et présence européenne, octobre 2026](https://nebius.com/newsroom/nebius-brings-compute-pricing-into-the-open-as-europe-s-ai-builders-scale-on-its-cloud) — Source consultée le 2026-12-01. Service de calcul et d’inférence, présence européenne déclarée ; ne pas assimiler siège et souveraineté absolue.
- [SecNumCloud : portée de la qualification](https://cyber.gouv.fr/enjeux-technologiques/cloud/faq-qualification-secnumcloud/) — Source consultée le 2026-12-01. Qualification d’une offre précise, pas d’un fournisseur entier ni automatiquement de l’application cliente.

## 07 — Ce que changent partagé, dédié et GPU loués

Exemple inventé : **10 €/h × 160 h = 1 600 €**, contre **7 200 € pour 720 h**, hors autres frais. Le dédié reste limité par sa capacité et facturé selon ses ressources.

### Narration

Revenons aux cent ingénieurs. Une première proposition leur ouvre une API de modèles. Une deuxième réserve un déploiement dédié. Une troisième fournit des GPU sur lesquels leur équipe installe le moteur. Pour les comparer, nous dessinons la frontière d’exploitation, couche par couche. Le fournisseur répond-il du matériel, du moteur, du modèle, ou du résultat métier ?

Scaleway décrit deux voies : Serverless et Dedicated Deployment. Le dédié accepte des modèles privés dans un environnement affecté au client ; sa facturation suit les ressources provisionnées et leur durée. La FAQ précise qu’un déploiement en fonctionnement reste facturé même sans requête. Le catalogue ne promet donc pas une économie automatique dès que l’on passe au dédié.

Notre calcul est fictif. Une capacité coûte dix euros par heure et fonctionne pendant cent soixante heures ouvrées : elle représente mille six cents euros. La laisser active pendant sept cent vingt heures représente sept mille deux cents euros. Le rapport vient du temps réservé, pas d’une différence de qualité du modèle. Ajouter stockage, réseau, exploitation et éventuel engagement est nécessaire pour obtenir un coût complet.

Le lundi matin pose une autre difficulté. La capacité dédiée peut offrir une base prévisible tout en restant insuffisante pour un pic. Une API partagée peut absorber ce pic seulement dans les quotas et conditions réellement accordés. Notre entreprise demande donc le débit attribué et un essai à plusieurs utilisateurs. Le mot dédié ne signifie pas capacité illimitée ; le mot élastique ne signifie pas capacité instantanément disponible.

Les responsabilités déterminent aussi les compétences nécessaires. Si l’opérateur met à jour le moteur, qui teste la nouvelle version du modèle ? Qui conserve le jeu d’évaluation ? Qui décide de revenir à la version précédente ? L’entreprise peut déléguer une intervention technique tout en conservant la décision d’accepter ses conséquences sur le travail.

Nous avons maintenant un critère de choix simple : retenir la frontière que l’équipe sait réellement tenir. Pour une première qualification, une offre managée peut permettre d’apprendre plus vite. Une équipe qui possède déjà l’exploitation peut préférer les GPU loués. La comparaison doit porter sur le résultat utile et la continuité, avec les mêmes volumes et les mêmes horaires.

### Sources

- [Generative APIs : Serverless et Dedicated Deployment](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Modèles de responsabilité, facturation et localisation ; conditions propres au service.

## 08 — Sans GPU interne : préparer la voie Google

Le chemin Google documenté avec vLLM doit être validé pour le **modèle, la recette, les GPU et la région**. LiteLLM éventuel ne devient pas un composant fourni par défaut.

### Narration

Notre entreprise dispose déjà d’un environnement Google. Elle envisage donc une variante de pilote sur Vertex, dont les pages actuelles sont aussi présentées sous Gemini Enterprise Agent Platform. Cette voie permet de séparer deux décisions : tester sa propre chaîne d’inférence maintenant, puis décider plus tard où elle sera hébergée durablement.

Google documente un chemin de service avec vLLM sur des GPU cloud, notamment pour des modèles ouverts. Ce n’est pas une promesse que n’importe quel modèle fonctionne sur n’importe quelle machine. L’équipe prépare une fiche très concrète : variante du modèle, révision des poids, format, version du moteur, type de GPU, mémoire, région et concurrence attendue.

Prenons GLM comme candidat, sans le présumer accepté. Il faut vérifier la licence pour l’usage envisagé, la recette du moteur, le nombre de GPU nécessaire et l’accès aux ressources dans la région retenue. La présence d’une fiche générique ou d’un exemple de conteneur ne remplace ni cette compatibilité ni une allocation de capacité. Ces points deviennent des questions pour le fournisseur, avec une réponse conservée dans le dossier du pilote.

LiteLLM peut rester une passerelle gérée par l’entreprise, si ce composant a été retenu. vLLM est le moteur qui exécute le modèle dans ce chemin. Ce sont deux rôles distincts. Il ne faut pas écrire que Google fournit les deux par défaut. La proposition indique explicitement les composants opérés par Google, ceux ajoutés par l’équipe et ceux que le contrat de support couvre.

Le test reste limité. L’équipe utilise un corpus autorisé, quelques comptes nominatifs, un budget plafonné et des créneaux de charge. Elle vérifie d’abord que deux ou trois utilisateurs peuvent achever les tâches prévues. Elle relève ensuite le délai, les refus, la reprise humaine et le coût complet. Un démarrage réussi ne vaut pas encore dimensionnement pour cent ingénieurs en parallèle.

Cette voie garde une dépendance à Google pour l’hébergement et la capacité. Elle peut néanmoins réduire la dépendance au service fermé d’un modèle précis. C’est utile si l’objectif du pilote est de maîtriser le modèle, le moteur et les tests. La souveraineté d’hébergement fera l’objet d’un choix séparé, nourri par les résultats et les offres européennes effectivement accessibles.

### Sources

- [Google Cloud : service de modèles avec vLLM](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin documenté sur GPU ; ne vaut pas accord sur une variante de modèle et une région données.

## 09 — Obtenir une proposition qui mène à un service

Demander des offres attribuables et datées : système livré puis mis en service, capacité dédiée ou API. Aucun délai générique ne remplace ce devis.

### Narration

Oui : les entreprises font partie des débouchés visés. Les offres Dell et HPE dédiées à l’IA privée, celles de Lenovo et les solutions Supermicro documentent un marché commercial. Les achats stratégiques de composants décrits par HPE montrent que les constructeurs anticipent une demande. Ils ne prouvent pas un stock non réservé pour n’importe quelle configuration.

Premier canal : l’achat d’équipement. Dell, HPE, Lenovo, Supermicro et leurs partenaires permettent de commander serveurs et systèmes avec intégration. L’intérêt est de s’appuyer sur leur approvisionnement et leur support. La contrepartie est le calendrier de livraison de la configuration exacte, puis la préparation du site. Le projet peut porter sur quelques serveurs d’inférence ; une grande armoire de nouvelle génération n’est pas un passage obligé.

Deuxième canal : une capacité dédiée déjà opérée. Un cloud ou un spécialiste peut affecter des machines existantes à un client. Ce chemin peut éviter certains travaux et transfère une partie du risque d’exploitation. Il impose de vérifier l’exclusivité, le partage du réseau, les quotas, le démarrage effectif et les conditions d’engagement. Une offre au catalogue n’établit pas à elle seule une disponibilité immédiate.

Troisième canal : l’API régionale ou la capacité à l’usage. Elle permet d’essayer et de servir des besoins sans acheter le matériel. L’entreprise dépend davantage du modèle et du service proposés, mais conserve de la souplesse si ses volumes sont incertains. Les déploiements privés ou chez le client proposés par certains opérateurs ajoutent des combinaisons intermédiaires.

Notre recommandation de démarche, compte tenu du marché : solliciter simultanément une proposition d’achat et une capacité dédiée européenne sur le même besoin fonctionnel. La date de démarrage, la capacité attribuée et les conditions de révision du prix doivent apparaître dans les réponses. Comparer plusieurs configurations réduit la dépendance à une génération tendue.

Les sources publiques ne donnent pas un délai européen vérifié pour un serveur précis. Ce dossier ne remplace donc pas des offres datées par une estimation générique de semaines d’attente. Cette absence n’invalide pas la faisabilité commerciale ; elle impose une vérification d’approvisionnement avant l’investissement.

Pour seize GPU, comparer deux serveurs de huit GPU à acheter via Dell ou HPE, une réservation dédiée adaptée chez Mistral Compute ou Scaleway, et l’accès à l’usage via OVHcloud AI Endpoints ou les API Mistral. Ce sont des options à faire chiffrer sur les mêmes charges ; elles n’affirment pas qu’un bloc de seize GPU serait libre immédiatement. L’API se compare sur le service rendu, pas sur un nombre de GPU que le client ne maîtrise pas.

### Sources

- [Dell : plateformes IA pour l’entreprise](https://www.dell.com/en-us/newsroom/announcements/dell-technologies-delivers-the-trusted-data-and-ai-infrastructure-foundation-needed-to-scale-enterprise-ai) — Source consultée le 2026-12-01. Offres sur site et intégration ; existence commerciale, pas preuve de ROI pour toute entreprise.
- [HPE : offres IA entreprise et environnements hybrides](https://www.hpe.com/us/en/newsroom/press-release/2026/10/hpe-teams-with-nvidia-to-advance-secure-agentic-ai-across-enterprises-and-industrial-environments.html) — Source consultée le 2026-12-01. Offres et calendrier fournisseur ; délais de projet spécifiques non garantis.
- [HPE : approvisionnements et clientèle entreprise](https://investors.hpe.com/~/media/Files/H/HP-Enterprise-IR/documents/q4-2026/q4-2026-earnings-transcript.pdf) — Source consultée le 2026-12-01. Achats stratégiques et carnet ; pas une preuve de stock libre pour chaque client.
- [Résultats Lenovo Q2 FY26/27](https://investor.lenovo.com/en/financial/results/press_2627_q2.pdf) — Source consultée le 2026-12-01. Pipeline de 80 milliards de dollars : opportunités, pas carnet ferme comparable.
- [Système d’inférence privée Nutanix et Supermicro](https://www.nutanix.com/press-releases/2026/nutanix-and-supermicro-take-on-runaway-ai-costs-with-jointly-engineered-system) — Source consultée le 2026-12-01. Annonce du 21 octobre 2026 ; livraison annoncée pour début 2027, pas une preuve de stock disponible en 2026.
- [AWS AI Factories : lieu et exploitation](https://aws.amazon.com/about-aws/global-infrastructure/ai-factories/faqs/) — Source consultée le 2026-12-01. Infrastructure chez les clients ou en colocation ; offre fournisseur, périmètre et accès à vérifier.
- [AI Endpoints : offre d’inférence](https://www.ovhcloud.com/en/public-cloud/ai-endpoints/) — Source consultée le 2026-12-01. API à l’usage ; confirmer région, modèle et garanties du service choisi.
- [Generative APIs : documentation et modalités](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-01. Inférence partagée ou dédiée managée ; vérifier l’offre et les engagements précis.
- [Dell : résultats publiés le 24 novembre 2026](https://investors.delltechnologies.com/sec-filings/all-sec-filings/content/0001571996-26-000050/exhibit991earnings8kq3fy27.htm) — Source consultée le 2026-12-01. Revenus trimestriels et carnet de commandes IA ; conditions détaillées non déductibles du seul communiqué.
- [Mistral Compute : offre et jalons de production](https://mistral.ai/cloud/) — Source consultée le 2026-12-01. Page consultée le 1 décembre 2026 ; selon le fournisseur : production GB200 en février et premiers clients externes en mars 2026. Offre de capacité dédiée ; aucun stock libre ou devis individualisé publié ici.
- [Inférence régionale et infrastructure européenne](https://mistral.ai/news/regional-inference-open-models-new-compute/) — Source consultée le 2026-12-01. 11 août 2026 ; disponibilité des Regional Endpoints, à distinguer des projets de capacité.

## 10 — Le dossier que notre acheteur emporte

Livrable : tâches, distribution de charge, acceptation, responsabilités et disponibilité. La 503 examine ensuite les modèles possibles.

### Narration

Nous retrouvons notre entreprise avec trois pistes réalistes. Elle peut commencer sur une API régionale, demander une capacité dédiée managée ou préparer son moteur sur des GPU loués. Elle n’a plus à attendre de posséder un grand rack pour apprendre. En revanche, aucun de ces chemins n’est complet tant que la capacité, les données et l’exploitation restent implicites.

Le document d’achat tient sur quelques pages. Il décrit deux tâches représentatives, leurs données et leurs critères d’acceptation. Il donne une semaine de demande, un pic et le délai attendu. Il distingue le pilote de la généralisation. Il demande au vendeur ce qui est disponible à une date donnée, ce qui doit être réservé et ce qui reste sous la responsabilité du client.

La comparaison des offres ne récompense pas la plus longue liste de modèles. Une liste très large peut ne pas inclure la version, les outils ou la région nécessaires. Nous demandons une démonstration sur les tâches retenues, une proposition de capacité et un support identifiable. Si nous devons changer de modèle, que faudra-t-il adapter ? Et combien de temps faudra-t-il prévoir ?

Le marché ouvre ainsi une possibilité concrète aux entreprises : construire un service propre sans reconstruire toute l’industrie. Les composants partagés, les intégrateurs et les opérateurs spécialisés rendent ce chemin praticable. Les grands clouds restent utiles pour leur capacité et leur intégration ; l’offre européenne fournit d’autres options déjà commerciales. La décision dépend du besoin servi et du contrôle recherché.

Pour l’exercice facultatif, préparez trois colonnes : API, dédié managé, GPU loués. Placez les responsabilités concernant poids, moteur, accès, tests et incident. Ajoutez les éléments absents du devis. Le but n’est pas de deviner un gagnant universel. Il est de savoir à qui poser la prochaine question avant de s’engager. Le module suivant examinera les modèles que l’on peut placer derrière ces services.

### Sources

- [Google Cloud : service de modèles avec vLLM](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin documenté sur GPU ; ne vaut pas accord sur une variante de modèle et une région données.
- [Generative APIs : Serverless et Dedicated Deployment](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Modèles de responsabilité, facturation et localisation ; conditions propres au service.

## Exercices facultatifs

### L’équipe loue des GPU et installe elle-même le moteur. Qu’a-t-elle principalement délégué ?

Le calcul physique, selon le contrat.

Le moteur, les tests et une partie de l’exploitation peuvent rester à sa charge.

### Une ressource fictive à 8 €/h reste active 200 h. Quel montant de calcul, hors autres coûts ?

1 600 €.

8 × 200 = 1 600 €. Ajouter les autres postes pour le coût complet.

### Un projet annonce 200 MW à plein déploiement. Que faut-il demander pour démarrer ?

Une capacité attribuable et une date de service.

C’est l’information pertinente pour le projet du client.

### Une documentation Google montre vLLM sur GPU. Que reste-t-il à qualifier pour un modèle précis ?

Licence, recette, matériel, région, capacité et responsabilités.

Le chemin documenté est un point de départ pour cette validation concrète.

## Glossaire

- **Dédié managé** : Ressources affectées au client avec une exploitation déléguée dont le périmètre est fixé au contrat.
- **Capacité attribuable** : Ressources et droits d’usage qu’un fournisseur peut engager pour ce client à une date donnée.

## Registre des sources

- [Google Cloud : service de modèles avec vLLM](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/vllm/use-vllm) — Source consultée le 2026-12-04. Chemin documenté sur GPU ; ne vaut pas accord sur une variante de modèle et une région données.
- [Generative APIs : Serverless et Dedicated Deployment](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Modèles de responsabilité, facturation et localisation ; conditions propres au service.
- [Microsoft : Maia en production et extension annoncée](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/) — Source consultée le 2026-12-01. Intentions pour 2027 centrées sur les produits et services Microsoft ; ne pas généraliser à tous les clients Azure.
- [TPU Google chez Oracle : début annoncé pour 2027](https://cloud.google.com/blog/products/infrastructure/bringing-google-tpus-to-oracle-cloud-infrastructure) — Source consultée le 2026-12-01. Annonce du 27 octobre 2026, pas preuve de disponibilité générale avant 2027.
- [Jalapeño : présentation du concepteur](https://openai.com/index/openai-broadcom-jalapeno-inference-chip/) — Source consultée le 2026-12-01. Puce spécialisée présentée ; ne pas assimiler test matériel et adoption généralisée.
- [Amazon : résultats du troisième trimestre 2026](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx) — Source consultée le 2026-12-01. Prévision de dépenses d’investissement du groupe, pas uniquement IA ni AWS.
- [Tarification Amazon Bedrock](https://aws.amazon.com/bedrock/pricing/) — Source consultée le 2026-12-01. Exemples de modèles économiques par tokens ou capacité ; aucun tarif ponctuel extrapolé.
- [Facturation des modèles Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/billing-concepts) — Source consultée le 2026-12-01. Facturation à l’usage et capacité provisionnée ; services annexes distincts.
- [Tarification des modèles chez Google](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing) — Source consultée le 2026-12-01. Tokens d’entrée, sortie et cache ; périmètre dépendant du service.
- [Anthropic : distribution et architecture multi-plateforme](https://www.anthropic.com/news/anthropic-amazon-compute) — Source consultée le 2026-12-01. Capacité et distribution multi-cloud annoncées par le fournisseur.
- [Cloud Q3 2026 : croissance et parts de marché](https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion) — Source consultée le 2026-12-01. Publication du 29 octobre 2026 ; 167,7 Md$ et +55 % annoncés. IaaS, PaaS et cloud privé hébergé ; pas un marché des seuls tokens. Les comparaisons de parts reprennent les publications annuelles, avec arrondis et révisions possibles.
- [NVIDIA : trimestre clos en octobre 2026](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) — Source consultée le 2026-12-01. Résultat publié et perspectives séparées ; aucun calcul de part de marché.
- [Mistral Compute : offre et jalons de production](https://mistral.ai/cloud/) — Source consultée le 2026-12-01. Page consultée le 1 décembre 2026 ; selon le fournisseur : production GB200 en février et premiers clients externes en mars 2026. Offre de capacité dédiée ; aucun stock libre ou devis individualisé publié ici.
- [AI Endpoints : offre d’inférence](https://www.ovhcloud.com/en/public-cloud/ai-endpoints/) — Source consultée le 2026-12-01. API à l’usage ; confirmer région, modèle et garanties du service choisi.
- [Generative APIs : documentation et modalités](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-01. Inférence partagée ou dédiée managée ; vérifier l’offre et les engagements précis.
- [vLLM : code et licence Apache 2.0](https://github.com/vllm-project/vllm) — Source consultée le 2026-12-01. Fonctions et licence ; aucune part de marché déduite des étoiles ou téléchargements.
- [SGLang : code et licence Apache 2.0](https://github.com/sgl-project/sglang) — Source consultée le 2026-12-01. Fonctions et compatibilité ; déclarations du projet, pas mesure indépendante de pénétration.
- [AI Inference 3.4 : fiche du système — juillet 2026](https://access.redhat.com/ai/system-card/red-hat-ai-inference) — Source consultée le 2026-12-01. vLLM, llm-d et optimisation ; périmètre produit, pas certification de souveraineté.
- [NIM LLM/VLM : architecture 2.1.7](https://docs.nvidia.com/nim/large-language-models/about-nim-llm/overview) — Source consultée le 2026-12-01. Documentation consultée au 1 décembre 2026 : vLLM ou SGLang par conteneur. Vérifier matrice et offre de support.
- [Jalapeño : conception de l’infrastructure](https://openai.com/index/openai-broadcom-jalapeno-inference-chip/) — Source consultée le 2026-12-01. Développement interne de composants de la pile, sans inventaire complet de tous les services.
- [Jalapeño : premiers résultats et kernels](https://openai.com/index/jalapeno-first-results/) — Source consultée le 2026-12-01. Déclarations du concepteur sur son infrastructure ; aucune comparaison de performance reprise.
- [Équipe Inference Infrastructure : responsabilités publiées](https://job-boards.greenhouse.io/anthropic/jobs/5411560008) — Source consultée le 2026-12-01. Offre d’emploi sur contrôle du parc et chemin de requête ; indice de fonctions internes, pas inventaire certifié de production.
- [Équipe Inference : plateformes logicielles](https://job-boards.greenhouse.io/anthropic/jobs/5453262008) — Source consultée le 2026-12-01. Description d’ingénierie sur GPU, TPU et Trainium ; ne révèle pas toutes les bibliothèques utilisées.
- [SageMaker Large Model Inference : conteneur v20](https://builder.aws.com/content/39X1GuDEp9QR6pUj55UmP4g3vvs/large-model-inference-container-v20-launched) — Source consultée le 2026-12-01. Exemple daté de février 2026 documentant vLLM ; ne désigne pas le moteur de chaque modèle Bedrock.
- [SGLang sur Trainium : annonce AWS](https://aws.amazon.com/blogs/machine-learning/deploy-frontier-ai-models-on-aws-trainium-with-sglang-neuron/) — Source consultée le 2026-12-01. Annonce de disponibilité publique en novembre 2026 ; conserver la limite de statut indiquée par la documentation.
- [Inférence TPU : vLLM et JetStream](https://cloud.google.com/blog/products/compute/ai-hypercomputer-inference-updates-for-google-cloud-tpu-and-gpu) — Source consultée le 2026-12-01. Article du 9 mai 2025 décrivant des chemins ouverts ; pas un inventaire de la pile Gemini.
- [Moteurs de Foundry Local sur Azure Local](https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/private/foundry-local/concept-inference-runtimes) — Source consultée le 2026-12-01. ONNX Runtime et vLLM dans ce produit précis ; ne pas étendre à tout Azure.
- [AI Inference 3.4 : notes de version](https://docs.redhat.com/en/documentation/red_hat_ai_inference/3.4/html/release_notes/index) — Source consultée le 2026-12-01. Versions et maturité des fonctions à vérifier pour la combinaison retenue.
- [Inférence régionale et modèles ouverts — août 2026](https://mistral.ai/news/regional-inference-open-models-new-compute/) — Source consultée le 2026-12-01. Offre régionale et capacité européenne. L’usage de llm-d est cité séparément par le projet llm-d, pas affirmé par cette page.
- [Mistral Compute : offre de calcul dédiée](https://mistral.ai/cloud/) — Source consultée le 2026-12-01. Catalogue fournisseur ; capacité disponible et conditions à confirmer par devis.
- [Déploiement et exploitation dans plusieurs environnements](https://mistral.ai/our-method/) — Source consultée le 2026-12-01. Voies de déploiement ; ne prouve pas une offre universelle de construction de bâtiments clients.
- [llm-d 1.0 : exploitation continue — octobre 2026](https://llm-d.ai/blog/llm-d-v1.0-state-of-the-art-inference-ready-for-day-2) — Source consultée le 2026-12-01. Stabilité et fonctions d’exploitation annoncées par le projet ; pas part de marché.
- [Inférence régionale et infrastructure européenne](https://mistral.ai/news/regional-inference-open-models-new-compute/) — Source consultée le 2026-12-01. 11 août 2026 ; disponibilité des Regional Endpoints, à distinguer des projets de capacité.
- [Mistral Compute : lancement de l’offre](https://mistral.ai/news/mistral-compute/) — Source consultée le 2026-12-01. 11 juin 2025 : pile intégrée du bare metal au service managé ; annonce initiale à distinguer des jalons de production de 2026.
- [Mistral : capacité dédiée, cloud privé et sur site](https://mistral.ai/our-method/) — Source consultée le 2026-12-01. Modalités de déploiement déclarées : API hébergée, Compute dédié, pile dans le cloud client et sur site. Ne démontre pas à elle seule une offre de construction civile de bâtiment pour chaque client.
- [Hébergement d’un cluster Mistral par Digital Realty](https://investor.digitalrealty.com/news-releases/news-release-details/mistral-ai-leverages-digital-realty-expand-its-ai-services) — Source consultée le 2026-12-01. Annonce du 28 mai 2026 : hébergement prévu d’un cluster 10 MW au campus Paris South ; ne pas assimiler à un centre appartenant à une entreprise cliente ni à une mise en service vérifiée.
- [Nouvelles offres Cloud et IA, novembre 2026](https://corporate.ovhcloud.com/fr/newsroom/news/ovh-ai-turn-55-products/) — Source consultée le 2026-12-01. Communiqué du 19 novembre ; capacité potentielle et annonces, pas stock libre démontré.
- [Stratégie industrielle et perspectives FY2027](https://blog.ovhcloud.com/en/posts/fy2026-annual-results-fy2027-outlook/) — Source consultée le 2026-12-01. Lettre publiée en octobre 2026 ; capacités industrielles et stratégie déclarées, pas un stock GPU attribuable à un nouveau client.
- [Nebius : lettre aux actionnaires Q3 2026](https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-2.htm) — Source consultée le 2026-12-01. 12 novembre 2026 : revenus AI Cloud mondiaux 973,8 M$, +643 % ; prépaiements des accords du trimestre couvrant plus de 100 % du capex associé. Ne pas généraliser à tous les contrats ou à la seule Europe.
- [Projet d’usine IA en Finlande et site français](https://nebius.com/newsroom/nebius-to-construct-310-mw-ai-factory-in-finland) — Source consultée le 2026-12-01. Annonce du 31 mars 2026 : jusqu’à 310 MW en Finlande et 240 MW près de Lille à plein déploiement ; pas capacité libre actuelle.
- [Offres et présence européenne, octobre 2026](https://nebius.com/newsroom/nebius-brings-compute-pricing-into-the-open-as-europe-s-ai-builders-scale-on-its-cloud) — Source consultée le 2026-12-01. Service de calcul et d’inférence, présence européenne déclarée ; ne pas assimiler siège et souveraineté absolue.
- [SecNumCloud : portée de la qualification](https://cyber.gouv.fr/enjeux-technologiques/cloud/faq-qualification-secnumcloud/) — Source consultée le 2026-12-01. Qualification d’une offre précise, pas d’un fournisseur entier ni automatiquement de l’application cliente.
- [Dell : plateformes IA pour l’entreprise](https://www.dell.com/en-us/newsroom/announcements/dell-technologies-delivers-the-trusted-data-and-ai-infrastructure-foundation-needed-to-scale-enterprise-ai) — Source consultée le 2026-12-01. Offres sur site et intégration ; existence commerciale, pas preuve de ROI pour toute entreprise.
- [HPE : offres IA entreprise et environnements hybrides](https://www.hpe.com/us/en/newsroom/press-release/2026/10/hpe-teams-with-nvidia-to-advance-secure-agentic-ai-across-enterprises-and-industrial-environments.html) — Source consultée le 2026-12-01. Offres et calendrier fournisseur ; délais de projet spécifiques non garantis.
- [HPE : approvisionnements et clientèle entreprise](https://investors.hpe.com/~/media/Files/H/HP-Enterprise-IR/documents/q4-2026/q4-2026-earnings-transcript.pdf) — Source consultée le 2026-12-01. Achats stratégiques et carnet ; pas une preuve de stock libre pour chaque client.
- [Résultats Lenovo Q2 FY26/27](https://investor.lenovo.com/en/financial/results/press_2627_q2.pdf) — Source consultée le 2026-12-01. Pipeline de 80 milliards de dollars : opportunités, pas carnet ferme comparable.
- [Système d’inférence privée Nutanix et Supermicro](https://www.nutanix.com/press-releases/2026/nutanix-and-supermicro-take-on-runaway-ai-costs-with-jointly-engineered-system) — Source consultée le 2026-12-01. Annonce du 21 octobre 2026 ; livraison annoncée pour début 2027, pas une preuve de stock disponible en 2026.
- [AWS AI Factories : lieu et exploitation](https://aws.amazon.com/about-aws/global-infrastructure/ai-factories/faqs/) — Source consultée le 2026-12-01. Infrastructure chez les clients ou en colocation ; offre fournisseur, périmètre et accès à vérifier.
- [Dell : résultats publiés le 24 novembre 2026](https://investors.delltechnologies.com/sec-filings/all-sec-filings/content/0001571996-26-000050/exhibit991earnings8kq3fy27.htm) — Source consultée le 2026-12-01. Revenus trimestriels et carnet de commandes IA ; conditions détaillées non déductibles du seul communiqué.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
