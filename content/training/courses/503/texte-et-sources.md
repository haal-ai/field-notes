# 503 — Modèles : offre, prix et possibilités de déploiement

Revolut montre une voie praticable. Notre entreprise doit maintenant choisir les tâches, les modèles et les volumes qui rendent un portefeuille ouvert ou hybride utile.

## Objectif

Comparer modèles fermés et open weight à partir des tâches utiles, des licences, des coûts et des moyens nécessaires.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Choisir un portefeuille plutôt qu’un champion

Choisir selon **trois tâches**, avec une séparation entre laboratoire, opérateur et produit. Les mécanismes de densification sont traités ailleurs ; la question est leur disponibilité de service.

### Narration

Notre entreprise a obtenu deux chemins possibles pour servir ses ingénieurs. Elle peut appeler une API de pointe et elle peut déployer des poids ouverts sur une capacité louée. Reste la question qui décide de la valeur du projet : quel modèle doit faire quel travail ? Acheter le modèle qui gagne un classement ne donne pas encore cette réponse.

Nous gardons trois activités comme fil conducteur : expliquer une fonction, préparer une modification de code et analyser un dossier documentaire. Une même personne peut pratiquer les trois. Le modèle le plus coûteux peut être utile sur un dossier difficile et superflu pour une explication simple. Le choix doit se faire au niveau du travail accepté, avec le contexte et les outils qui seront réellement disponibles.

Cette formation regarde l’offre au début de décembre deux mille vingt-six. Elle sépare le laboratoire qui publie un modèle, l’opérateur qui le fait tourner et le produit que l’utilisateur manipule. Cette séparation devient une possibilité commerciale importante lorsque les poids sont accessibles. Plusieurs opérateurs peuvent alors produire les réponses d’une même version, avec des prix et des garanties différents.

Nous partons d’un retour d’entreprise, celui de Revolut. Il montre qu’un service interne peut déjà servir de nombreux ingénieurs. Nous examinerons ensuite l’offre, les droits et les moyens nécessaires, avant de calculer les conditions économiques d’un portefeuille. Les progrès de densité et les boucles ont leur formation technique ; ici, nous nous intéressons à ce qu’ils changent dans les options réellement déployables.

Le résultat attendu est une décision de service, pas un palmarès de modèles. Notre équipe doit savoir quelle charge confier à un candidat, quelle capacité conserver pour les exceptions et quand revoir ce choix. Une nouveauté annoncée ne remplace le candidat qu’après avoir été essayée sur les mêmes travaux, avec son moteur et son budget. Gardons ce fil : un meilleur modèle pour une tâche n’est utile que si le service peut effectivement le produire.

### Sources

- [Modèles et poids : dépôt officiel GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) — Source consultée le 2026-12-04. Version du candidat et accès aux fichiers ; aucune supériorité générale déduite.

## 02 — Revolut : la faisabilité devient un cas d’entreprise

Revolut rapporte un service pour environ **2 000 ingénieurs**, une facture proche d’un dixième et un coût mélangé d’environ **0,30 $/million de tokens**. Ces ordres de grandeur décrivent ce déploiement.

### Narration

David Abitbol, responsable des opérations IA chez Revolut, décrit un service GLM auto-hébergé devenu le choix courant pour environ deux mille  ingénieurs. Le parcours passe par GLM-cinq virgule un puis GLM-cinq virgule trois. Les services d’Anthropic et d’OpenAI restent accessibles pour les exceptions : l’entreprise choisit où leur capacité supplémentaire justifie la dépense.

Le retour présenté à AI Engineer en octobre deux mille vingt six fait état d’une facture proche d’un dixième des dépenses antérieures auprès d’Anthropic et d’OpenAI. Abitbol annonce aussi environ zéro virgule trente dollar par million de tokens, en moyenne mélangée, pour son déploiement. Ce chiffre décrit sa combinaison de trafic, de cache et d’infrastructure ; le budget d’un autre projet doit inclure son propre matériel ou loyer, ses équipes et ses charges.

La leçon économique est double : l’inférence interne peut fonctionner à grande échelle et un coût marginal plus prévisible permet de déléguer davantage d’activités. Le choix du modèle devient aussi un choix de capacité de travail disponible.

### Sources

- [How Revolut Cut AI Coding Costs 90% — David Abitbol](https://www.youtube.com/watch?v=Ok6QdZHCcI8) — Source consultée le 2026-12-01. Retour de déploiement présenté par l’entreprise ; prix mélangé, flotte de 56 B200, environ 2 000 ingénieurs. Le ratio n’est pas un devis universel.

## 03 — L’offre ouverte crée plusieurs chemins de production

DeepSeek, GLM, Qwen, Kimi, Mistral, Nemotron et Inkling élargissent les candidats. Une famille n’est pas un niveau unique ni un classement.

### Narration

Les modèles chinois occupent une place centrale dans l’offre à poids accessibles. DeepSeek propose des variantes Pro et Flash ; DeepSeek-Vquatre virgule un-Flash constitue un candidat actuel à évaluer. Z.ai publie GLM-cinq virgule trois pour le code et les tâches longues. Qwen combine plusieurs tailles, dont Qwentrois virgule huit-vingt septB, un modèle dense multimodal de vingt sept milliards de paramètres.

Moonshot publie Kimi Ktrois virgule un Pro, un modèle multimodal de deux mille huit cent  milliards de paramètres dont environ cent quatre milliards sont actifs par token.

Ces familles ne constituent pas une échelle unique allant du meilleur au moins bon. Kimi peut viser des activités exigeantes ; Qwen comporte des petits et de très grands modèles. Le choix dépend de la variante, du travail demandé, de la langue, des outils, du contexte et du matériel. DeepSeek et GLM sont des candidats sérieux pour réduire la dépendance à un seul laboratoire, avec des tests sur les travaux réels.

L’offre ouverte existe aussi en Europe et aux États-Unis. Les poids de Mistral Large quatre sont publiés ; NVIDIA propose Nemotron et Thinking Machines Lab propose notamment Inkling deux Mini. Cette diversité permet d’organiser un portefeuille : capacité courante, traitement compact à gros volume et recours ponctuel à une capacité de pointe.

Le changement de marché est concret : le développeur du modèle peut être distinct de l’opérateur qui le fait tourner et du fournisseur qui facture le service. Plusieurs entreprises peuvent donc proposer du calcul à partir des mêmes poids et se différencier par le prix, les garanties et l’exploitation.

### Sources

- [DeepSeek-V4.1-Flash — fiche et poids](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) — Source consultée le 2026-12-01. Variante actuelle d’exemple, multimodale ; licence MIT. N’implique pas que toutes les variantes DeepSeek ont le même support moteur.
- [GLM-5.3 — fiche du modèle](https://huggingface.co/zai-org/GLM-5.3) — Source consultée le 2026-12-01. Poids publiés ; progrès de post-entraînement sur la base de GLM-5.2 ; résultats fournisseurs, non classement général.
- [Qwen3.8-27B — fiche du modèle](https://huggingface.co/Qwen/Qwen3.8-27B) — Source consultée le 2026-12-01. 27 B, modèle dense multimodal hybride, Apache 2.0 ; un exemple compact dans une famille comportant aussi de très grands modèles.
- [Kimi K3.1 Pro — fiche du modèle](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) — Source consultée le 2026-12-01. 2,8 T total / 104 B actifs ; modèle multimodal, poids disponibles. Forte capacité et grande empreinte totale peuvent coexister.
- [Mistral Large 4 : publication des poids](https://mistral.ai/news/mistral-large-4-oss/) — Source consultée le 2026-12-01. Poids publiés après la préversion ; modèle européen, niveaux de raisonnement et efficacité. Revendications de benchmark attribuées au fournisseur.
- [NVIDIA Nemotron 3 Super](https://research.nvidia.com/labs/nemotron/Nemotron-3-Super/) — Source consultée le 2026-12-01. Exemple documenté : 120 B total / 12 B actifs, hybride Mamba-Transformer, checkpoints BF16/FP8/NVFP4. Ce n’est pas une liste exhaustive des versions de novembre.
- [Inkling 2 Mini — model card](https://thinkingmachines.ai/model-card/inkling-2-mini/) — Source consultée le 2026-12-01. Modèle compact ouvert et limites d’usage ; performances de recherche et de déploiement local distinctes d’un service multiutilisateur.

## 04 — Les droits et les actifs que l’entreprise récupère

Les poids permettent de choisir où produire. Les licences diffèrent ; conserver aussi tokenizer, configuration, moteur et tests.

### Narration

Les poids sont les nombres appris pendant l’entraînement. Les télécharger permet de charger le modèle sur une infrastructure choisie, de maintenir une version et, selon les droits accordés, de l’adapter. Cela change le pouvoir de négociation : le fournisseur d’origine n’est plus nécessairement l’unique producteur des réponses.

Le contrat compte. DeepSeek-Vquatre virgule un-Flash affiche une licence MIT ; Qwentrois virgule huit-vingt septB affiche Apache deux virgule zéro. GLM-cinq virgule trois et Kimi Ktrois virgule un Pro disposent de licences propres. Pour GLM-cinq virgule trois, une condition vise certains très grands groupes exploitant un service de modèles pour des tiers. La licence Kimi distingue explicitement l’usage interne de certaines offres commerciales à des tiers.

L’accès aux poids ne signifie donc pas que tous les projets ont les mêmes droits.

Ces différences se traitent dans le choix d’offre, comme celles de support et de maintenance. Pour un service interne, il faut aussi pouvoir conserver les fichiers, la configuration, le tokenizer et la version du moteur nécessaires à sa reproduction. Une archive de poids ne suffit pas à recréer une exploitation fiable.

L’opportunité est de disposer d’une vraie option de sortie : transférer l’hébergement, changer de modèle progressivement et éviter qu’une modification de prix ou de service rende un usage impossible. Un pilote peut vérifier cette réversibilité sur un flux métier complet.

### Sources

- [DeepSeek-V4.1-Flash — fiche et poids](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) — Source consultée le 2026-12-01. Variante actuelle d’exemple, multimodale ; licence MIT. N’implique pas que toutes les variantes DeepSeek ont le même support moteur.
- [Qwen3.8-27B — fiche du modèle](https://huggingface.co/Qwen/Qwen3.8-27B) — Source consultée le 2026-12-01. 27 B, modèle dense multimodal hybride, Apache 2.0 ; un exemple compact dans une famille comportant aussi de très grands modèles.
- [GLM-5.3 — licence](https://huggingface.co/zai-org/GLM-5.3/raw/main/LICENSE) — Source consultée le 2026-12-01. Licence propre ; condition spécifique pour certains très grands groupes opérant du Model as a Service. Lire le texte pour le projet envisagé.
- [Kimi K3.1 Pro — licence](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/LICENSE) — Source consultée le 2026-12-01. Conditions de service tiers et de taille commerciale ; exception explicite pour l’usage strictement interne. Ne pas confondre avec Apache 2.0.

## 05 — Répartir le travail au lieu de tout uniformiser

Affecter le modèle aux tâches qualifiées et garder un chemin pour les exceptions.

### Narration

Une extraction de champs, un classement de tickets, une reformulation ou un résumé balisé n’ont pas toujours besoin du même modèle qu’une migration complexe ou une analyse inhabituelle. Un modèle compact correctement alimenté peut rendre le premier groupe très économique. Un modèle plus puissant reste précieux lorsqu’il réduit les erreurs ou les essais successifs sur le second.

Le routage affecte la demande à un modèle selon des critères explicites : type de document, besoin de vision, niveau de difficulté, confidentialité et temps de réponse. Il peut aussi prévoir une escalade après échec d’un contrôle. Chaque appel supplémentaire a un coût ; une tentative économique suivie systématiquement d’un appel cher n’apporte pas forcément d’économie.

Le dispositif doit être évalué au niveau du travail achevé : taux d’acceptation, reprise humaine, délai et coût total. À titre d’exemple fictif, quatre vingt  dossiers courants à zéro virgule zéro deux euro et vingt dossiers complexes à zéro virgule vingt euro coûtent cinq virgule soixante euros pour cent  dossiers, contre vingt euros si tous passent au tarif élevé. Ce gain suppose une qualité comparable et inclut ici seulement l’inférence, avant routage, contrôles et exploitation.

La spécialisation peut porter sur le modèle, mais aussi sur le contexte fourni, les outils autorisés et les formats de sortie. L’entreprise peut commencer par ces moyens simples avant d’envisager un entraînement d’adaptation.

Exemple illustratif : Exemple fictif pour cent dossiers : quatre-vingts dossiers courants à deux centimes et vingt dossiers complexes à vingt centimes coûtent cinq euros soixante. Faire passer les cent dossiers au tarif élevé coûterait vingt euros. Le résultat suppose que le routage conserve la qualité et que les reprises n’annulent pas l’économie.

### Sources

- [Revolut : réglages et architecture du service](https://ai.engineer/talks/Ok6QdZHCcI8-revolut-cut-ai-coding-costs-90-self) — Source consultée le 2026-12-01. Les améliorations de productivité décrivent le déploiement global, pas un effet causal isolé du changement de modèle.
- [Qwen3.8-27B — fiche du modèle](https://huggingface.co/Qwen/Qwen3.8-27B) — Source consultée le 2026-12-01. 27 B, modèle dense multimodal hybride, Apache 2.0 ; un exemple compact dans une famille comportant aussi de très grands modèles.
- [Kimi K3.1 Pro — fiche du modèle](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) — Source consultée le 2026-12-01. 2,8 T total / 104 B actifs ; modèle multimodal, poids disponibles. Forte capacité et grande empreinte totale peuvent coexister.

## 06 — Faire parler le coût du travail accepté

Calcul inventé : A coûte **400 €** avec reprise, B **580 €**, selon les hypothèses du schéma. Ce n’est pas une comparaison entre modèles ouverts et fermés.

### Narration

Passons à un exemple entièrement fictif. L’équipe envoie cent dossiers à deux services, avec les mêmes données et les mêmes critères. Le service A facture deux cents euros d’inférence et produit quatre-vingts dossiers directement acceptés. Le service B facture quatre-vingts euros mais n’en produit que cinquante d’acceptés. Comparer les seules factures donne une image incomplète.

Pour les dossiers acceptés directement, le calcul donne deux euros cinquante pour A et un euro soixante pour B. Ce premier résultat reste utile, mais il laisse de côté les dossiers refusés et leur reprise. Si le besoin est de terminer cent dossiers, ces échecs font partie du travail à payer. L’équipe relève donc aussi les minutes humaines et les appels supplémentaires nécessaires.

Ajoutons une reprise moyenne fictive de dix minutes par dossier refusé. A en demande vingt, soit deux cents minutes. B en demande cinquante, soit cinq cents minutes. L’écart atteint trois cents minutes, donc cinq heures. Avec un coût conventionnel de soixante euros par heure, cela représente trois cents euros de travail humain supplémentaire pour B. Le tarif d’inférence le moins élevé n’est plus le coût total le plus faible dans ce cas.

Nous n’avons pas montré qu’un modèle ouvert demande davantage de reprise. A et B peuvent être deux services ouverts, deux API fermées ou deux réglages du même modèle. L’exemple montre ce qui doit être mesuré avant de faire cette comparaison. Un candidat plus économique peut tout à fait conserver une qualité suffisante sur les tâches courantes. C’est précisément l’opportunité à rechercher.

Le portefeuille permet un autre montage. Le service B prend les demandes qu’il sait traiter ; les cas difficiles suivent un chemin plus capable, défini à l’avance. Le routage a lui-même un coût : reconnaître la difficulté, transférer le contexte et éviter de répéter inutilement tout le travail. On mesure le résultat du parcours complet, pas seulement la première réponse peu chère.

Une équipe peut commencer sans routeur sophistiqué. Elle définit une liste de tâches courantes validées, garde un recours explicite pour les exceptions et observe les erreurs de classement. Cette méthode laisse les utilisateurs comprendre le choix. Elle évite qu’un routage opaque réduise la qualité sans que personne ne sache quel modèle a réellement travaillé.

### Sources

- [Modèles et poids : dépôt officiel GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) — Source consultée le 2026-12-04. Version du candidat et accès aux fichiers ; aucune supériorité générale déduite.

## 07 — Un candidat existe quand la chaîne fonctionne

Qualifier la combinaison exacte et ses fonctionnalités. Un support de famille ne garantit pas toutes ses variantes et tous ses outils.

### Narration

vLLM et SGLang rendent l’offre ouverte exploitable sur une base partagée. Les familles récentes GLM, DeepSeek, Qwen, Kimi et Mistral font l’objet de prises en charge et de recettes.

Le niveau utile est toutefois précis : une variante du modèle, une version de moteur, un format de poids, une génération de matériel et les fonctionnalités nécessaires au service.

Une recette SGLang pour GLM-cinq virgule trois décrit par exemple des choix de noyaux et de cache liés à l’attention sparse, dite DeepSeek Sparse Attention. Cela explique pourquoi la simple mention « compatible » n’établit pas le débit, la concurrence ou toutes les options de précision. Le bon achat porte sur une configuration reproduite avec un support et un responsable identifié.

NVIDIA renforce aussi cet ensemble ouvert avec des modèles Nemotron, les outils de quantification et Dynamo pour coordonner l’inférence distribuée. Cette stratégie élargit la capacité de ses clients et partenaires à produire de l’inférence en dehors des seules API propriétaires. Pour NVIDIA, elle peut également soutenir la demande de matériel : la valeur ne se capte pas au même étage que chez un vendeur de tokens.

Un poste local peut suffire à un assistant spécialisé ; un serveur mutualisé permet des usages d’équipe ; une flotte apporte davantage de concurrence et de continuité. Il faut mesurer le délai au premier token, le délai de fin, la qualité, la capacité en pointe et la reprise après incident. Ces mesures relient les promesses du modèle à une offre de service.

### Sources

- [Modèles pris en charge par vLLM](https://vllm.ai/) — Source consultée le 2026-12-01. Prise en charge de familles récentes DeepSeek, GLM, Qwen, Kimi et Mistral ; vérifier la variante et les fonctionnalités concrètes.
- [GLM-5.3 — recette SGLang](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/autoregressive/GLM/GLM-5.3.mdx) — Source consultée le 2026-12-01. Recettes et optimisations propres à l’attention DSA, aux noyaux et aux GPU. Épingler une version avant production.
- [Quantization — formats et matériel](https://docs.vllm.ai/en/latest/features/quantization/) — Source consultée le 2026-12-01. La compatibilité dépend du format et de l’architecture matérielle ; réduire les octets n’est pas garantir une accélération.
- [NVIDIA Dynamo v1.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.0) — Source consultée le 2026-12-01. Routage et organisation de l’inférence distribuée ; complément aux moteurs, pas remplacement du modèle ni garantie d’exploitation.
- [NVIDIA Nemotron 3 Super](https://research.nvidia.com/labs/nemotron/Nemotron-3-Super/) — Source consultée le 2026-12-01. Exemple documenté : 120 B total / 12 B actifs, hybride Mamba-Transformer, checkpoints BF16/FP8/NVFP4. Ce n’est pas une liste exhaustive des versions de novembre.

## 08 — À quel volume le service propre devient intéressant ?

Seuil fictif : **50 000 dossiers/mois** sous les hypothèses données. Les coûts fixes et la capacité ne restent pas forcément constants lorsque le volume augmente.

### Narration

Le coût complet rassemble les machines amorties ou louées, l’énergie et l’hébergement s’ils ne sont pas déjà inclus, le réseau, le stockage, le support, le temps d’exploitation et la capacité de secours. On y ajoute l’inférence externe conservée pour certains cas. Le dénominateur est un volume de travail utile accepté, pas le débit théorique maximal.

Voici un scénario fictif, sans valeur de devis : un service interne coûte trente mille  euros fixes par mois, plus zéro virgule dix euro par dossier accepté. Une solution externe de qualité équivalente coûte zéro virgule soixante dix euro par dossier. Le point d’équilibre est trente mille  divisé par zéro virgule soixante, soit cinquante mille  dossiers par mois.

À cent  mille  dossiers, les coûts deviennent quarante mille  contre soixante dix mille  euros ; à dix mille  dossiers, trente et un mille  contre sept mille  euros.

La capacité de servir ces volumes au délai attendu doit être démontrée séparément. Si davantage de serveurs sont nécessaires, les charges fixes augmentent. Si la qualité demande plus de reprise humaine ou davantage d’appels, le coût par dossier change aussi. Le modèle chiffré sert à expliciter les facteurs de décision.

Cette économie explique la segmentation du marché : achat d’API pour l’accès souple et les pointes, capacité dédiée pour des volumes réguliers, opérateur managé pour partager la charge d’exploitation. Un montage hybride peut capter une partie des gains sans faire dépendre tous les usages d’un investissement unique.

### Sources

- [How Revolut Cut AI Coding Costs 90% — David Abitbol](https://www.youtube.com/watch?v=Ok6QdZHCcI8) — Source consultée le 2026-12-01. Retour de déploiement présenté par l’entreprise ; prix mélangé, flotte de 56 B200, environ 2 000 ingénieurs. Le ratio n’est pas un devis universel.
- [Modèles pris en charge par vLLM](https://vllm.ai/) — Source consultée le 2026-12-01. Prise en charge de familles récentes DeepSeek, GLM, Qwen, Kimi et Mistral ; vérifier la variante et les fonctionnalités concrètes.

## 09 — Ce que les modèles compacts changent à l’offre

Densité et compacité peuvent réduire le ticket d’entrée ou améliorer l’utilisation. Le débit collectif et la qualité se vérifient séparément.

### Narration

Le marché évolue aussi par la taille des moyens nécessaires. Un modèle plus compact peut ouvrir un service spécialisé à un opérateur qui ne peut pas réserver un très grand groupe de GPU. Il peut aussi permettre plus de concurrence sur une capacité déjà achetée. Ce sont deux occasions différentes : réduire le ticket d’entrée et mieux utiliser une installation existante.

Mais le nombre de paramètres actifs ne donne pas la mémoire totale à réserver. Nos formations précédentes ont distingué poids, cache et mémoire de travail. Ici, cette distinction devient une question d’offre : le fournisseur garantit-il un service de vingt requêtes simultanées, ou montre-t-il seulement que le modèle peut démarrer ? Une démonstration individuelle ne se transforme pas par multiplication en capacité collective.

La quantization peut modifier le matériel accessible. Elle peut aussi modifier la qualité, les kernels utilisables et le débit. Notre équipe demande donc une combinaison nommée : poids, format, moteur et accélérateur. Le mot quatre bits ne suffit pas à définir un service, et un fichier plus petit n’établit pas à lui seul un temps de réponse plus court.

Le matériel local garde un rôle pour les petits travaux, les essais et certains besoins hors connexion. Il ne faut pas transformer un mauvais résultat sur une longue tâche en verdict sur tout modèle local. Inversement, faire tenir un gros modèle avec du déport ne garantit pas une attente compatible avec le travail quotidien. La mesure doit conserver la longueur réelle du dossier et le délai acceptable par l’utilisateur.

La conséquence commerciale est positive : l’entreprise peut chercher une gamme, pas une machine universelle. Une capacité compacte traite une tâche bornée ; un service partagé porte les usages réguliers ; une capacité de pointe reste disponible pour les exceptions. L’équipe réutilise les résultats et les évaluations pour attribuer chaque travail au bon chemin.

Les annonces de recherche alimentent cette gamme sans fixer un calendrier certain. Nous n’achetons pas une réduction future de mémoire comme si elle était déjà livrée dans le moteur retenu. Nous suivons l’arrivée de poids, de recettes et de support, puis nous relançons le même test métier. C’est ainsi que les progrès techniques deviennent un gain de négociation ou une nouvelle option de déploiement.

### Sources

- [Modèles et poids : dépôt officiel GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) — Source consultée le 2026-12-04. Version du candidat et accès aux fichiers ; aucune supériorité générale déduite.

## 10 — Pourquoi les acteurs défendent des modèles économiques différents

Intégration et ouverture coexistent dans plusieurs pays. Évaluer les offres et les droits plutôt que supposer une stratégie nationale uniforme.

### Narration

Un service propriétaire intégré vend une capacité toujours mise à jour, les outils associés et la facilité d’accès. Sa valeur peut justifier un prix élevé pour les travaux difficiles ou pour les équipes qui souhaitent déléguer l’exploitation. La concurrence des poids ouverts offre une autre voie : conserver une version, choisir où produire et mettre plusieurs opérateurs en concurrence.

Les laboratoires défendent leurs investissements par l’avance des modèles, l’expérience produit, les contrats et la protection contre l’extraction non autorisée de leurs capacités. Anthropic décrit ainsi des mesures contre les campagnes de distillation et met en avant des enjeux de sécurité. La lecture économique est que le contrôle des capacités et des conditions d’accès soutient aussi leur position commerciale. Cette interprétation complète leurs arguments déclarés ; elle ne prétend pas établir une motivation unique.

Il existe parallèlement des acteurs américains qui soutiennent l’ouverture. NVIDIA, Thinking Machines Lab et d’autres publient des modèles ; une lettre collective sur les poids ouverts rassemble de nombreux acteurs. Pour un fabricant de matériel ou un hébergeur, une offre de modèles largement déployables crée des clients et des charges de calcul. Le marché américain n’a donc pas une stratégie homogène.

L’opportunité pour l’entreprise est de séparer les décisions : quel modèle pour le travail, quel opérateur pour le produire, quelle interface pour l’utiliser ? Une capacité de substitution crédible améliore la négociation, même lorsque des services propriétaires restent dans le portefeuille. Les fournisseurs doivent alors se différencier par la qualité, le prix ou les garanties.

### Sources

- [Strengthening our defenses against distillation attacks](https://www.anthropic.com/news/distillation-defenses) — Source consultée le 2026-12-01. Position et mesures annoncées par Anthropic ; distinguer protection contractuelle, arguments de sécurité et lecture économique.
- [Open Weights and American AI Leadership](https://www.microsoft.com/en-us/corporate-responsibility/topics/open-weight/) — Source consultée le 2026-12-01. Soutiens américains et internationaux à l’ouverture ; pas de stratégie américaine unique ni de motivations exclusives déduites.
- [NVIDIA Nemotron 3 Super](https://research.nvidia.com/labs/nemotron/Nemotron-3-Super/) — Source consultée le 2026-12-01. Exemple documenté : 120 B total / 12 B actifs, hybride Mamba-Transformer, checkpoints BF16/FP8/NVFP4. Ce n’est pas une liste exhaustive des versions de novembre.
- [Inkling 2 Mini — model card](https://thinkingmachines.ai/model-card/inkling-2-mini/) — Source consultée le 2026-12-01. Modèle compact ouvert et limites d’usage ; performances de recherche et de déploiement local distinctes d’un service multiutilisateur.

## 11 — 2027–2028 : des possibilités à convertir en services

Les scénarios 2027–2028 dépendent de poids publiés, moteurs exploitables, matériel et charge.

### Narration

En deux mille vingt six, le cas Revolut et la diversité des poids publiés montrent déjà une voie. Pour deux mille vingt sept, le scénario central est un élargissement des déploiements sélectifs : modèles compacts pour certaines activités, capacité dédiée pour un trafic régulier, routage vers des services plus puissants pour les exceptions. Les recettes moteurs et les offres managées jouent un rôle décisif dans le passage du pilote au service.

Pour deux mille vingt huit, une poursuite des gains de densité et de maturité des moteurs pourrait rendre des capacités aujourd’hui coûteuses accessibles à davantage d’organisations. Le même budget pourrait financer plus de travail ou permettre une architecture plus autonome. Cette perspective dépend de la qualité conservée, du coût du matériel, de la disponibilité de mémoire et de compétences d’exploitation.

Trois trajectoires aident à préparer les choix. Dans une diffusion rapide, poids ouverts et moteurs réduisent fortement les seuils de déploiement. Dans une industrialisation progressive, les gains arrivent surtout sur les usages courants et la mutualisation. Dans une trajectoire plus contrainte, la hausse des demandes, la complexité des modèles ou les limites matérielles absorbent une partie des économies.

Ces trois trajectoires gardent un point commun. L’entreprise doit pouvoir changer de composant. Elle doit aussi mesurer le résultat sur ses propres tâches.

Les indicateurs à suivre sont concrets : qualité sur le lot interne, coût par dossier accepté, gigaoctets et machines nécessaires, délai sous charge, disponibilité des poids et des recettes, et effort de maintien. Une amélioration sur ces indicateurs justifie l’extension ; un calendrier marketing seul ne suffit pas à dimensionner un investissement.

### Sources

- [Densing Law : résultats actualisés](https://www.cs.tsinghua.edu.cn/csen/info/1084/4656.htm) — Source consultée le 2026-12-01. Le maximum de densité observé de février 2023 à avril 2025 double approximativement tous les 3,5 mois dans ce protocole.
- [GLM-5.4 : First Loop Transformer](https://z.ai/blog/glm-5.4) — Source consultée le 2026-12-01. Annonce : réutilisation de 28 couches du modèle de base ; publication responsable des poids annoncée après durcissement. Distinguer annonce et poids déjà exploitables.
- [Modèles pris en charge par vLLM](https://vllm.ai/) — Source consultée le 2026-12-01. Prise en charge de familles récentes DeepSeek, GLM, Qwen, Kimi et Mistral ; vérifier la variante et les fonctionnalités concrètes.
- [How Revolut Cut AI Coding Costs 90% — David Abitbol](https://www.youtube.com/watch?v=Ok6QdZHCcI8) — Source consultée le 2026-12-01. Retour de déploiement présenté par l’entreprise ; prix mélangé, flotte de 56 B200, environ 2 000 ingénieurs. Le ratio n’est pas un devis universel.

## 12 — La prochaine décision porte sur une capacité de choix

Un pilote borné doit produire une capacité de choix : tâche acceptée, coût complet et reprise sur une alternative.

**Cas complémentaire — Conserver les résultats qui permettent de changer de candidat**

Notre équipe veut pouvoir reprendre cette décision dans trois mois. Elle conserve donc davantage qu’une liste de scores. Pour chaque famille de tâches, elle garde un exemple accepté, un exemple refusé et la raison de cette différence. Un futur candidat pourra être confronté à ces cas sans reconstruire toute l’étude ni dépendre du souvenir des premiers testeurs.

### Narration

La priorité est de choisir un travail réel dont on connaît le volume, les erreurs, le coût et le délai. On compare ensuite une solution propriétaire de référence, un modèle ouvert capable et une option plus compacte ou spécialisée. Les mêmes documents et critères d’acceptation permettent d’évaluer la qualité finale et la reprise humaine.

Le pilote inclut le moteur, le matériel et l’exploitation, même lorsque certaines couches sont déléguées. On en mesure la capacité en pointe et le coût complet, puis on teste un changement de modèle ou d’opérateur. Cette expérience vérifie la liberté de choix que promet l’architecture.

À l’issue, trois décisions sont possibles : étendre le service ouvert là où il apporte de la valeur, améliorer un point de la chaîne avant extension, ou conserver l’offre externe pour cet usage. Ces voies peuvent coexister dans un même portefeuille. Le bénéfice est une décision fondée sur le service rendu plutôt que sur un classement de modèles.

Notre équipe veut pouvoir reprendre cette décision dans trois mois. Elle conserve donc davantage qu’une liste de scores. Pour chaque famille de tâches, elle garde un exemple accepté, un exemple refusé et la raison de cette différence. Un futur candidat pourra être confronté à ces cas sans reconstruire toute l’étude ni dépendre du souvenir des premiers testeurs.

Prenons une synthèse documentaire qui paraît excellente mais oublie une réserve importante. Si la grille ne vérifie que la présence d’un résumé et de liens, elle acceptera ce défaut. L’équipe ajoute la réserve attendue au critère de cette tâche. Elle évite ensuite de modifier discrètement la grille pour favoriser le modèle suivant. Le critère reste lié au besoin du lecteur.

Un changement de prix peut justifier un nouvel essai sans imposer une migration immédiate. L’équipe compare l’économie possible au travail de reprise et au risque sur les tâches importantes. Une baisse modeste peut être intéressante sur un volume régulier ; un gain spectaculaire annoncé sur une autre charge peut ne rien changer à son propre service.

Le portefeuille garde ainsi une mémoire de décision. Les utilisateurs savent pourquoi une tâche suit le chemin courant et quand demander une autre capacité. Les exploitants savent quelle version a été qualifiée. Les responsables disposent de résultats qu’ils peuvent expliquer et réviser, au lieu de devoir choisir à nouveau sur la dernière annonce du marché.

Le marché ouvre ainsi une possibilité durable : transformer une partie du budget de tokens en capacité maîtrisée et réutilisable. Les progrès de deux mille vingt sept à deux mille vingt huit pourront étendre cette capacité. Les compétences, les interfaces et les mesures construites aujourd’hui permettront d’en profiter plus rapidement.

### Sources

- [How Revolut Cut AI Coding Costs 90% — David Abitbol](https://www.youtube.com/watch?v=Ok6QdZHCcI8) — Source consultée le 2026-12-01. Retour de déploiement présenté par l’entreprise ; prix mélangé, flotte de 56 B200, environ 2 000 ingénieurs. Le ratio n’est pas un devis universel.
- [Modèles pris en charge par vLLM](https://vllm.ai/) — Source consultée le 2026-12-01. Prise en charge de familles récentes DeepSeek, GLM, Qwen, Kimi et Mistral ; vérifier la variante et les fonctionnalités concrètes.
- [Mistral Large 4 : publication des poids](https://mistral.ai/news/mistral-large-4-oss/) — Source consultée le 2026-12-01. Poids publiés après la préversion ; modèle européen, niveaux de raisonnement et efficacité. Revendications de benchmark attribuées au fournisseur.

## Exercices facultatifs

### Deux offres ont la même facture mais demandent 2 h et 7 h de reprise. Que manque-t-il à la comparaison ?

Le coût humain et les résultats effectivement acceptés.

Le travail utile comprend ce qui reste à terminer ou vérifier.

### Fixe fictif : 12 000 €/mois ; variable propre 0,20 € ; externe 0,80 € par dossier équivalent. Quel seuil, sous capacité suffisante ?

20 000 dossiers.

12 000 ÷ (0,80 − 0,20) = 20 000.

### Le dépôt permet de télécharger les poids. Quelle conclusion suffit pour une offre commerciale à des tiers ?

Aucune : lire la licence exacte et l’usage envisagé.

L’usage interne, la redistribution et le service tiers peuvent avoir des conditions différentes.

### Que montre le retour Revolut pour une autre entreprise ?

Une faisabilité et des facteurs à tester avec sa propre charge.

C’est un point de départ concret, pas une économie transférable sans mesure.

## Glossaire

- **Coût par travail accepté** : Coût de l’inférence, des reprises et de l’exploitation rapporté aux résultats qui satisfont le besoin.
- **Open weight** : Poids accessibles sous une licence à examiner ; ce terme ne garantit pas les mêmes droits pour toutes les variantes.

## Registre des sources

- [Modèles et poids : dépôt officiel GLM-5.3](https://huggingface.co/zai-org/GLM-5.3) — Source consultée le 2026-12-04. Version du candidat et accès aux fichiers ; aucune supériorité générale déduite.
- [How Revolut Cut AI Coding Costs 90% — David Abitbol](https://www.youtube.com/watch?v=Ok6QdZHCcI8) — Source consultée le 2026-12-01. Retour de déploiement présenté par l’entreprise ; prix mélangé, flotte de 56 B200, environ 2 000 ingénieurs. Le ratio n’est pas un devis universel.
- [DeepSeek-V4.1-Flash — fiche et poids](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) — Source consultée le 2026-12-01. Variante actuelle d’exemple, multimodale ; licence MIT. N’implique pas que toutes les variantes DeepSeek ont le même support moteur.
- [GLM-5.3 — fiche du modèle](https://huggingface.co/zai-org/GLM-5.3) — Source consultée le 2026-12-01. Poids publiés ; progrès de post-entraînement sur la base de GLM-5.2 ; résultats fournisseurs, non classement général.
- [Qwen3.8-27B — fiche du modèle](https://huggingface.co/Qwen/Qwen3.8-27B) — Source consultée le 2026-12-01. 27 B, modèle dense multimodal hybride, Apache 2.0 ; un exemple compact dans une famille comportant aussi de très grands modèles.
- [Kimi K3.1 Pro — fiche du modèle](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) — Source consultée le 2026-12-01. 2,8 T total / 104 B actifs ; modèle multimodal, poids disponibles. Forte capacité et grande empreinte totale peuvent coexister.
- [Mistral Large 4 : publication des poids](https://mistral.ai/news/mistral-large-4-oss/) — Source consultée le 2026-12-01. Poids publiés après la préversion ; modèle européen, niveaux de raisonnement et efficacité. Revendications de benchmark attribuées au fournisseur.
- [NVIDIA Nemotron 3 Super](https://research.nvidia.com/labs/nemotron/Nemotron-3-Super/) — Source consultée le 2026-12-01. Exemple documenté : 120 B total / 12 B actifs, hybride Mamba-Transformer, checkpoints BF16/FP8/NVFP4. Ce n’est pas une liste exhaustive des versions de novembre.
- [Inkling 2 Mini — model card](https://thinkingmachines.ai/model-card/inkling-2-mini/) — Source consultée le 2026-12-01. Modèle compact ouvert et limites d’usage ; performances de recherche et de déploiement local distinctes d’un service multiutilisateur.
- [GLM-5.3 — licence](https://huggingface.co/zai-org/GLM-5.3/raw/main/LICENSE) — Source consultée le 2026-12-01. Licence propre ; condition spécifique pour certains très grands groupes opérant du Model as a Service. Lire le texte pour le projet envisagé.
- [Kimi K3.1 Pro — licence](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/LICENSE) — Source consultée le 2026-12-01. Conditions de service tiers et de taille commerciale ; exception explicite pour l’usage strictement interne. Ne pas confondre avec Apache 2.0.
- [Revolut : réglages et architecture du service](https://ai.engineer/talks/Ok6QdZHCcI8-revolut-cut-ai-coding-costs-90-self) — Source consultée le 2026-12-01. Les améliorations de productivité décrivent le déploiement global, pas un effet causal isolé du changement de modèle.
- [Modèles pris en charge par vLLM](https://vllm.ai/) — Source consultée le 2026-12-01. Prise en charge de familles récentes DeepSeek, GLM, Qwen, Kimi et Mistral ; vérifier la variante et les fonctionnalités concrètes.
- [GLM-5.3 — recette SGLang](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/autoregressive/GLM/GLM-5.3.mdx) — Source consultée le 2026-12-01. Recettes et optimisations propres à l’attention DSA, aux noyaux et aux GPU. Épingler une version avant production.
- [Quantization — formats et matériel](https://docs.vllm.ai/en/latest/features/quantization/) — Source consultée le 2026-12-01. La compatibilité dépend du format et de l’architecture matérielle ; réduire les octets n’est pas garantir une accélération.
- [NVIDIA Dynamo v1.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v1.7.0) — Source consultée le 2026-12-01. Routage et organisation de l’inférence distribuée ; complément aux moteurs, pas remplacement du modèle ni garantie d’exploitation.
- [Strengthening our defenses against distillation attacks](https://www.anthropic.com/news/distillation-defenses) — Source consultée le 2026-12-01. Position et mesures annoncées par Anthropic ; distinguer protection contractuelle, arguments de sécurité et lecture économique.
- [Open Weights and American AI Leadership](https://www.microsoft.com/en-us/corporate-responsibility/topics/open-weight/) — Source consultée le 2026-12-01. Soutiens américains et internationaux à l’ouverture ; pas de stratégie américaine unique ni de motivations exclusives déduites.
- [Densing Law : résultats actualisés](https://www.cs.tsinghua.edu.cn/csen/info/1084/4656.htm) — Source consultée le 2026-12-01. Le maximum de densité observé de février 2023 à avril 2025 double approximativement tous les 3,5 mois dans ce protocole.
- [GLM-5.4 : First Loop Transformer](https://z.ai/blog/glm-5.4) — Source consultée le 2026-12-01. Annonce : réutilisation de 28 couches du modèle de base ; publication responsable des poids annoncée après durcissement. Distinguer annonce et poids déjà exploitables.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
