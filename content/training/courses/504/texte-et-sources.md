# 504 — Agents : usages, produits et concurrence

Une équipe de cent personnes sert de fil conducteur. Comparons les offres réellement utiles, leurs dépendances et la manière de répartir le budget entre accès courant, délégation cloud et solutions ouvertes.

## Objectif

Comparer ce que les produits apportent aux différents utilisateurs, leur coût et leurs dépendances.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Choisir pour une équipe réelle

Cas fil rouge inventé : **100 personnes**, réparties en **8 usages intensifs, 22 ciblés, 50 courants et 20 sans usage agentique**. Le diagnostic recommande un portefeuille : accès courant, travail délégué et actifs récupérables. Le chiffre de 50 millions d’utilisateurs Copilot est une déclaration Microsoft, pas un nombre d’actifs payants.

### Narration

Votre équipe compte cent personnes dans notre exemple inventé : huit power users, vingt-deux utilisateurs qui transforment un travail précis, cinquante utilisateurs courants et vingt personnes qui n’utilisent pas d’agent, par choix ou faute d’accès adapté. Ces nombres ne décrivent pas une moyenne du marché. Ils nous servent à suivre la même décision : quels outils donner à qui, pour quel travail et avec quelle possibilité de changer ensuite ?

La question est donc celle du portefeuille de l’équipe, pas du gagnant universel. Nous allons conserver les atouts du socle installé, puis comparer les autres chemins sur des tâches réelles. Chaque produit doit avoir une place recommandée et une limite visible. Un outil excellent pour une personne technique ne devient pas automatiquement la plateforme unique de tous les métiers.

Quel diagnostic doit guider le choix ? Copilot est installé à grande échelle : Microsoft annonce cinquante millions d’utilisateurs dans son rapport annuel deux mille vingt-six. Sa force est cette distribution, l’intégration aux dépôts et le multimodèle. L’impulsion des nouveaux usages vient davantage des agents intensifs et des plateformes de travail délégué. Claude Code a fortement accéléré leur adoption en début d’année ; Codex est revenu au premier plan sur le code et l’efficacité.

Mais choisir leur offre intégrée revient encore à s’appuyer principalement sur le laboratoire qui fournit leurs modèles. Pour déléguer des travaux cloud et les reprendre en équipe, Devin constitue une option particulièrement convaincante à examiner. Pour conserver son espace de travail et changer les moteurs derrière, Kiro Crew et les agents ouverts offrent un autre chemin.

La politique utile est donc un portefeuille cohérent : un accès courant, une capacité de travail délégué et des actifs qui restent récupérables.

### Sources

- [Rapport annuel Microsoft 2026](https://www.microsoft.com/investor/reports/ar26/) — Documentation revue le 4 décembre 2026. 50 millions d’utilisateurs GitHub Copilot ; pas utilisateurs actifs payants et pas part de marché.
- [Devin Desktop, 2 juin 2026](https://cognition.com/blog/introducing-devin-desktop) — Source du dossier initial, consultée le 2026-12-01. Gestion des agents locaux et cloud, espaces partagés et accueil d’agents ACP.
- [Fusion Desktop/CLI — 11 septembre, MAJ octobre 2026](https://cognition.com/blog/local-fusion) — Documentation revue le 4 décembre 2026. Association lead/sidekick. Gain de 31 % attaché à la configuration et à l’indice cités, pas remise universelle.
- [GPT-6.2 Astra et Sol : résultats publiés](https://openai.com/index/introducing-gpt-6-2-astra-sol/) — Documentation revue le 4 décembre 2026. Benchmarks fournisseur avec réglages et périmètres ; aucune supériorité générale de 30 % déduite.
- [Kiro Crew : dépôt, licence et fonctions](https://github.com/kirodotdev/KiroCrew) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; état et inférence peuvent être hébergés à des endroits différents.
- [Fournisseurs goose, dont Ollama](https://goose-docs.ai/docs/getting-started/providers/) — Documentation revue le 4 décembre 2026. Voies distantes et locales documentées ; qualité des appels d’outils à tester par modèle.

## 02 — Copilot : un socle installé

Copilot conserve sa distribution, son intégration et le **multimodèle**. Positionnement proposé : socle courant, avec mesure distincte des tâches longues. Le changement de facturation de juin 2026 explique le besoin de visibilité des charges ; il ne suffit pas à quantifier un exode ou la rentabilité autonome du produit.

### Narration

Quelle place garder à GitHub Copilot ? Sa première force est d’être déjà dans le travail : dépôts, éditeur, revue et habitudes des équipes. Dans notre lecture du marché, Copilot joue surtout le rôle d’un intégrateur capable de reprendre rapidement les fonctions devenues utiles chez les concurrents. Il se distingue moins aujourd’hui par l’innovation de rupture dans les agents autonomes.

Son multimodèle reste un avantage concret : une équipe peut utiliser des modèles d’Anthropic, d’OpenAI et de Google sans changer toute son interface. Depuis juin deux mille vingt-six, la facturation à l’usage rend cependant les tâches intensives plus coûteuses et moins prévisibles pour certaines équipes. Pour l’entreprise, la bonne place de Copilot est donc celle d’un socle courant dont on mesure le coût réel.

Sa présence ne suffit pas à en faire le meilleur choix pour tous les travaux longs ou cloud. Son rattrapage futur reste une possibilité ; les décisions d’aujourd’hui se prennent sur les fonctions effectivement disponibles.

Revenons à notre équipe. Le socle déjà déployé évite un changement d’environnement à chaque personne. Nous pouvons le conserver pour le travail courant tout en ouvrant une évaluation distincte sur les tâches longues. Les droits, les modèles disponibles et la mesure de consommation de cette évaluation doivent rester explicites. Le multimodèle réduit une dépendance aux modèles ; il ne rend pas les règles commerciales de la plateforme négociables à chaque appel.

### Sources

- [Modèles pris en charge par Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models) — Documentation revue le 4 décembre 2026. Catalogue multi-fournisseurs ; accès selon le forfait et la surface. Le rôle d’intégrateur/suiveur est l’analyse du dossier.
- [Copilot passe à la facturation à l’usage](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/) — Source du dossier initial, consultée le 2026-12-01. Objectif de soutenabilité exprimé par le fournisseur ; aucune marge autonome prouvée.
- [Facturation à l’usage active au 1er juin 2026](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/) — Documentation revue le 4 décembre 2026. Date et modalités du basculement ; pas mesure du départ des utilisateurs.
- [Retours sur les crédits et les usages Copilot](https://github.com/orgs/community/discussions/197089) — Source du dossier initial, consultée le 2026-12-01. Retours publics d’utilisateurs et de personnes décrivant leurs équipes, non échantillonnés ; pas estimation d’un mouvement global.
- [Rapport annuel Microsoft 2026](https://www.microsoft.com/investor/reports/ar26/) — Documentation revue le 4 décembre 2026. 50 millions d’utilisateurs GitHub Copilot ; pas utilisateurs actifs payants et pas part de marché.

## 03 — Claude Code et Codex : efficacité et dépendance

Claude Code et Codex méritent une évaluation sur le travail intensif. Distinguer **lieu d’inférence**, **laboratoire du modèle**, **client ouvert** et **offre intégrée**. Le client Codex est inspectable et adaptable ; cela ne supprime pas les dépendances de son service intégré. ChatGPT vocal répond aussi à des usages moins techniques.

### Narration

Pourquoi Claude Code a-t-il pris autant de place, et pourquoi son déploiement en entreprise est-il plus discuté ? En début de deux mille vingt-six, l’association de bons modèles et d’un agent efficace a entraîné une forte adoption chez les utilisateurs intensifs. Anthropic annonçait en février des abonnements professionnels quadruplés depuis le début de l’année. Deux freins pèsent ensuite dans les choix d’entreprise.

Le premier est économique : un forfait individuel et un contrat Enterprise facturé à l’usage n’ont pas la même facture. Le second est stratégique : Claude Code reste centré sur les modèles Claude. Passer par Bedrock, Google ou Microsoft peut changer le contrat et le lieu d’inférence, sans transformer ces modèles en offre indépendante d’Anthropic.

La conclusion est directe : c’est un outil de travail performant, mais un choix engageant si toute l’entreprise y concentre ses méthodes et ses budgets. Il faut apprécier ce coût et cette dépendance avant d’en faire l’unique environnement.

Pourquoi réévaluer Codex après l’avance initiale de Claude Code ? Les générations récentes l’ont ramené au premier plan sur le code et l’efficacité. La compétition ne permet plus de conserver automatiquement Claude Code comme référence unique. Un exemple publié par OpenAI illustre le rapport qualité-coût : sur FrontierCode deux, Sol six point deux arrive à un demi-point d’Astra six point deux pour environ un cinquième du coût, au même effort maximal.

Ce cas ne classe pas tous les modèles sur tous les travaux, mais montre l’intérêt d’une configuration plus économique. Le client Codex en ligne de commande est ouvert : l’entreprise peut l’inspecter et l’adapter. Cela ne rend pas les modèles distants ni l’offre intégrée indépendants d’OpenAI. Les prix, quotas et évolutions du service restent des décisions du fournisseur.

Pour les utilisateurs moins techniques, une autre force de ChatGPT est son interface vocale : expliquer un besoin, préciser et corriger à l’oral peut transformer l’accès à l’IA. Cette valeur d’usage justifie un choix adapté, pas la concentration de toutes les dépendances dans la même offre.

### Sources

- [Développement commercial Claude Code — 12 février 2026](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) — Source du dossier initial, consultée le 2026-12-01. Plus de 2,5 Md$ annualisés à cette date, pas revenu annuel réalisé ni photographie de décembre.
- [Forfaits Claude](https://claude.com/pricing) — Documentation revue le 4 décembre 2026. Prix publics en dollars, hors taxes, lecture au 1 décembre 2026. Contrats et anciennes formules distincts.
- [Enterprise : accès et usage séparés](https://support.claude.com/en/articles/9797531-what-is-the-enterprise-plan) — Source du dossier initial, consultée le 2026-12-01. Page du 1 septembre 2026 ; aucun multiplicateur universel entreprise/particulier.
- [Tarifs et changement de tokenizer](https://platform.claude.com/docs/en/about-claude/pricing) — Source du dossier initial, consultée le 2026-12-01. Environ +30 % de tokens pour le même texte selon contenu ; ne reconstitue pas la facture complète.
- [Modes de déploiement entreprise de Claude Code](https://code.claude.com/docs/en/third-party-integrations) — Documentation revue le 4 décembre 2026. Anthropic direct ou services cloud ; changer d’hébergement ne donne pas un catalogue libre de modèles d’autres auteurs.
- [Codex CLI : dépôt et licence](https://github.com/openai/codex) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 pour le dépôt ; pas pour tous les services et modèles.
- [GPT-6.2 Astra et Sol : résultats publiés](https://openai.com/index/introducing-gpt-6-2-astra-sol/) — Documentation revue le 4 décembre 2026. Benchmarks fournisseur avec réglages et périmètres ; aucune supériorité générale de 30 % déduite.
- [ChatGPT Work et Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) — Source du dossier initial, consultée le 2026-12-01. Description des surfaces et du travail cloud ; ne transforme pas les services en logiciel entièrement ouvert.
- [Conversation vocale ChatGPT](https://help.openai.com/en/articles/20001274-chatgpt-voice) — Source du dossier initial, consultée le 2026-12-01. Conversation naturelle, texte et sorties visuelles selon fonctionnalités disponibles. Valeur pour les métiers : analyse d’usage du dossier.

## 04 — Devin : évaluer la délégation cloud

Devin est un candidat prioritaire pour la **délégation cloud et la reprise en équipe**. Évaluer environnement, traces, tests, coordination et coût du travail accepté. Fusion associe un lead et un sidekick ; le gain de 31 % cité par Cognition reste attaché à son indice et à sa configuration.

### Narration

Pour cette évaluation, nous choisissons une tâche qui se prête vraiment au cloud : préparer un changement sur une branche de test, exécuter les vérifications et livrer un résultat que l’équipe peut reprendre. Nous observons l’environnement, les traces, le coût et le passage de relais. Une démonstration de chat sur le bureau ne remplace pas ce travail délégué, et une bonne autonomie ne supprime pas la responsabilité sur le dépôt et les droits confiés.

Pour quel besoin Devin est-il particulièrement intéressant ? Pour déléguer un travail cloud, le suivre et le reprendre en équipe. Dans notre lecture de l’offre actuelle, c’est son principal avantage face à un assistant installé dans l’éditeur. Devin combine des machines de travail persistantes, les dépôts, les tests, les revues et la coordination de plusieurs agents.

Depuis juin deux mille vingt-six, son application de bureau permet aussi de gérer des agents locaux et cloud depuis un même espace ; une interface en ligne de commande complète l’offre. Le multimodèle est un autre atout. Avec Fusion, un modèle avancé prépare et vérifie le travail, tandis qu’un modèle plus économique exécute. Cognition publie notamment un coût inférieur de trente et un pour cent à une configuration Claude Code dans l’indice cité.

Ce chiffre reste attaché à son test. La recommandation est claire : pour le travail cloud et collectif, Devin doit être évalué comme une plateforme complète, pas comme un simple substitut de modèle. GitHub peut poursuivre son rattrapage ; l’achat doit comparer ce que chacun livre aujourd’hui.

Pourquoi le cloud devient-il le terrain de différenciation ? Parce qu’un agent peut travailler longtemps, exécuter ses tests et préparer un résultat sans garder le poste d’un utilisateur occupé. Devin illustre cette délégation avec ses environnements persistants et la reprise en équipe. Grok Bot pousse la logique vers des bots et applications utilisés comme un service. Pour une petite entreprise, acheter cette exploitation peut être beaucoup plus accessible que construire et maintenir toute l’infrastructure.

Pour une grande organisation, les questions deviennent le lieu où partent les dépôts, les accès accordés et la continuité de ses processus. La recommandation est de distinguer le pilotage, la machine d’exécution et l’inférence. Ces trois fonctions peuvent être achetées ensemble ou séparées. La commodité du cloud a de la valeur ; les dépôts, les méthodes et les résultats doivent rester récupérables.

### Sources

- [Devin Desktop, 2 juin 2026](https://cognition.com/blog/introducing-devin-desktop) — Source du dossier initial, consultée le 2026-12-01. Gestion des agents locaux et cloud, espaces partagés et accueil d’agents ACP.
- [Devin : fonctions et intégrations](https://docs.devin.ai/get-started/devin-intro) — Source du dossier initial, consultée le 2026-12-01. Sessions, outils, équipes, bots, applications et intégrations ; priorité proposée au cloud = jugement d’adéquation, pas rang universel.
- [Devin : déploiements et contrôles entreprise](https://docs.devin.ai/enterprise/overview) — Documentation revue le 4 décembre 2026. Documentation produit ; modalités exactes dépendent du déploiement et du contrat.
- [Fusion Desktop/CLI — 11 septembre, MAJ octobre 2026](https://cognition.com/blog/local-fusion) — Documentation revue le 4 décembre 2026. Association lead/sidekick. Gain de 31 % attaché à la configuration et à l’indice cités, pas remise universelle.
- [Devin délègue à plusieurs Devins — mars 2026](https://cognition.com/blog/devin-can-now-manage-devins) — Source du dossier initial, consultée le 2026-12-01. Fonctions de délégation ; ne prouve pas un classement général des agents.
- [Grok Bot : lancement — 11 août 2026](https://forum.cursor.com/t/introducing-grok-bot/168053) — Source du dossier initial, consultée le 2026-12-01. Ordinateurs persistants et bots ; description du lancement, pas palmarès.
- [Extension des offres — 26 août 2026](https://x.ai/news/grok-bot-more-plans) — Source du dossier initial, consultée le 2026-12-01. Disponibilité élargie ; ne pas figer les seuls plans de lancement.
- [ChatGPT Work et Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) — Source du dossier initial, consultée le 2026-12-01. Description des surfaces et du travail cloud ; ne transforme pas les services en logiciel entièrement ouvert.
- [Kiro Web en préversion — 7 mai 2026](https://kiro.dev/changelog/web/introducing-kiro-web-preview/) — Source du dossier initial, consultée le 2026-12-01. Modes collaboratif et autonome ; calendrier ne prouve pas l’adoption relative.
- [Antigravity dans Gemini Enterprise](https://antigravity.google/docs/enterprise) — Source du dossier initial, consultée le 2026-12-01. Produits et extensions pris en charge distincts ; pas généralisation à toutes les surfaces.

## 05 — Les autres offres changent les options

Cursor/Grok Build : conserver la valeur d’usage en suivant la direction de plateforme. Factory : alternative multimodèle à examiner. Kiro et Antigravity : sélectionner sur un gain réel d’intégration ou d’usage. Une migration générale exige un avantage démontré pour l’équipe. Le nouvel accord OpenAI–SpaceX du 2 décembre maintient les modèles OpenAI dans Grok Build ; la coupure annoncée auparavant ne doit pas être présentée comme réalisée.

### Narration

Quelle place garder à Cursor ? Son expérience de développement a fidélisé des utilisateurs, notamment grâce à l’intégration et au choix de modèles. Son rattachement à SpaceX et son évolution vers Grok Build changent la lecture stratégique. Le deux décembre deux mille vingt-six, OpenAI a annoncé un nouvel accord maintenant ses modèles dans Grok Build, avec une extension annoncée de l’accès aux modèles Astra. Il ne faut donc pas présenter une coupure comme réalisée.

L’offre reste une option multimodèle à examiner. La direction de la plateforme, ses conditions d’accès et la récupération du travail restent les questions utiles pour une entreprise. Le nouvel accord améliore la continuité d’accès annoncée aujourd’hui ; il ne rend pas les contrats ou le catalogue immuables.

La conséquence n’est pas de déplacer immédiatement toutes les équipes. Elle est de comparer l’expérience réellement disponible, les conditions d’accès aux modèles et la récupération du travail. Une équipe satisfaite peut conserver Cursor, tout en évitant de traiter son catalogue actuel comme une garantie permanente d’indépendance.

Pourquoi garder Factory Droid dans la comparaison ? Parce que le choix des modèles fait partie de sa proposition de valeur. Son catalogue inclut Anthropic, OpenAI et Google, mais aussi des familles ouvertes comme Mistral Large quatre et Nemotron trois point cinq Super. Une entreprise peut tester plusieurs combinaisons sur le même travail sans réorganiser toute l’expérience à chaque fois. C’est un avantage face à un agent essentiellement centré sur les modèles de son propre laboratoire.

La sélection doit néanmoins porter sur les outils utilisables, les coûts, les intégrations et la visibilité du modèle effectivement choisi. Factory est donc une alternative multimodèle crédible à évaluer, particulièrement pour les équipes qui veulent garder plusieurs fournisseurs en concurrence dans un même environnement.

Faut-il basculer une équipe vers Kiro ou Antigravity parce que ces outils viennent d’AWS ou de Google ? Leur intérêt est d’abord l’intégration à un environnement déjà utilisé : identité, services cloud, achats et exploitation. Cela peut être décisif pour certains travaux. Cela ne donne pas automatiquement une raison de remplacer un outil que l’équipe maîtrise. Kiro est l’agent et l’offre de travail d’AWS ; Kiro Crew est la surface ouverte que nous examinons séparément.

Antigravity s’inscrit dans l’écosystème Google. Notre lecture est de les sélectionner sur un gain concret d’intégration ou d’usage. Leur arrivée élargit la concurrence, mais une migration générale exige un avantage démontré sur le travail de l’équipe, pas seulement une nouvelle marque.

### Sources

- [Acquisition finalisée — 14 août 2026](https://prod.cursor.com/blog/joining-spacex) — Source du dossier initial, consultée le 2026-12-01. Acquisition de la société ; pas preuve d’un achat de données distinct.
- [Cursor devient Grok Build — 30 novembre 2026](https://forum.cursor.com/t/cursor-is-now-grok-build/179623) — Documentation revue le 4 décembre 2026. Nom mis à jour à la date du dossier ; ancien nom gardé comme repère.
- [Modèles selon les forfaits Grok Build](https://docs.grok.com/build/agents-window/help/models-and-usage/available-models) — Source du dossier initial, consultée le 2026-12-01. Tiers encore présents selon forfait ; pools propres et tiers distingués. Disponibilité à vérifier par compte.
- [Contrat Cursor : mise à jour du 12 novembre](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) — Source du dossier initial, consultée le 2026-12-01. Prolongation temporaire annoncée : ne pas traiter le 12 novembre comme coupure générale réalisée.
- [Modèles Factory : catalogue et conditions](https://docs.factory.com/models) — Documentation revue le 4 décembre 2026. Catalogue natif et multiplicateurs ; pas preuve d’exclusivité face à toutes les offres.
- [OpenCode : fournisseurs et connexions](https://opencode.ai/docs/providers/) — Source du dossier initial, consultée le 2026-12-01. Multi-fournisseur et configuration ; conditions et authentification propres à chaque fournisseur.
- [Fournisseurs goose, dont Ollama](https://goose-docs.ai/docs/getting-started/providers/) — Documentation revue le 4 décembre 2026. Voies distantes et locales documentées ; qualité des appels d’outils à tester par modèle.
- [Kiro Web en préversion — 7 mai 2026](https://kiro.dev/changelog/web/introducing-kiro-web-preview/) — Source du dossier initial, consultée le 2026-12-01. Modes collaboratif et autonome ; calendrier ne prouve pas l’adoption relative.
- [Intégrations ACP de Kiro](https://kiro.dev/docs/acp/) — Source du dossier initial, consultée le 2026-12-01. Interface agent-client ; distincte du service de modèles Bedrock.
- [Antigravity 2.0 — 19 mai 2026](https://antigravity.google/blog/introducing-google-antigravity-2-0) — Source du dossier initial, consultée le 2026-12-01. Évolution de produit ; aucune part de marché déduite.
- [Antigravity dans Gemini Enterprise](https://antigravity.google/docs/enterprise) — Source du dossier initial, consultée le 2026-12-01. Produits et extensions pris en charge distincts ; pas généralisation à toutes les surfaces.
- [Prix et voies entreprise Antigravity](https://www.antigravity.google/pricing) — Source du dossier initial, consultée le 2026-12-01. Catalogue évolutif au 1 décembre 2026.
- [OpenAI : accord du 2 décembre avec SpaceX pour Grok Build](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) — Mise à jour du 2 décembre 2026. Accès maintenu ; ne pas présenter la coupure prévue comme réalisée.

## 06 — Quatre profils, plusieurs usages

Les profils sont des pratiques, pas des catégories fixes de personnes. Les moyens suivent les activités et l’apprentissage. Eurostat 2025 : **17 % / 30,4 % / 55 %** des petites/moyennes/grandes entreprises déclarent une technologie IA dans le champ étudié ; cela ne mesure ni les seuls agents ni la rapidité de transformation.

### Narration

Un même accès IA donne lieu à des pratiques très différentes. Quels utilisateurs accompagner, pour transformer quels travaux ? Les utilisateurs intensifs organisent une grande partie de leur activité au travers des outils IA. Les utilisateurs focalisés transforment un ensemble précis de tâches. Les utilisateurs courants améliorent des tâches ponctuelles tout en gardant leur organisation. Enfin, certaines personnes n’utilisent pas encore les agents, par choix ou faute de conditions adaptées.

La même personne peut changer de profil selon l’activité. Cette lecture permet d’adapter l’accompagnement et les budgets. Le potentiel le plus immédiat peut se trouver chez des spécialistes prêts à transformer une activité bien délimitée. Dans une équipe fictive, une personne pilote un agent qui développe et teste ; une autre automatise seulement la préparation des campagnes de test ; une troisième demande une explication ponctuelle ; une quatrième reste sur un outil manuel adapté à sa tâche.

Ces quatre pratiques appellent des budgets et un accompagnement différents, pas quatre jugements de valeur.

L’intérêt d’un agent se juge sur un travail utile. Quels cas d’usage permettent de transformer concrètement l’activité ? Pour le développement, le résultat est une modification acceptée et maintenable. Pour les tests ou la sécurité, ce sont des scénarios pertinents, des problèmes confirmés et des corrections utiles. Pour les besoins et les documents, c’est un dossier plus complet et exploitable.

L’exploitation et les fonctions métier offrent d’autres possibilités, notamment pour traiter des informations ou créer un petit outil interne. Le choix du produit vient après la définition du travail et de sa validation. Cette démarche permet de concentrer les moyens sur les activités qui bénéficient réellement des agents.

Quelques utilisateurs avancés peuvent ouvrir la voie à toute une équipe. Quelles conditions rendent leurs pratiques transmissibles ? Un résultat concret donne envie d’essayer. L’accompagnement permet ensuite de reproduire la méthode et de l’adapter au métier. Les équipes autonomes peuvent avancer vite, dans une entreprise moyenne comme dans une unité d’un grand groupe. Il faut leur donner du temps, les bons accès et un espace pour expérimenter.

Les grandes entreprises utilisent plus souvent l’IA dans les statistiques européennes ; une équipe plus petite peut néanmoins transformer un usage plus rapidement. L’important est donc de regarder les conditions locales de décision et de transmission, plutôt que la seule taille du groupe.

Les données Eurostat donnent un autre repère pour l’année deux mille vingt-cinq. Les petites entreprises affichent dix-sept pour cent d’adoption. Pour les moyennes, le taux atteint trente virgule quatre pour cent. Pour les grandes, il atteint cinquante-cinq pour cent.

L’enquête porte sur l’usage d’au moins une technologie IA. Elle ne mesure ni la vitesse de transformation ni l’utilisation des seuls agents.

### Sources

- [Work Trend Index 2026 : usages et organisation](https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization) — Source du dossier initial, consultée le 2026-12-01. Enquête de 20 000 travailleurs utilisant l’IA dans 10 pays, plus télémétrie de produits. Déclarations et corrélations, pas taux mondial des quatre profils proposés.
- [Working with AI — 23 novembre 2026](https://www.anthropic.com/research/working-with-ai) — Source du dossier initial, consultée le 2026-12-01. 66 entretiens auprès de 58 entreprises clientes ; qualitatif et sélection de clients, pas échantillon universel.
- [IA générative et salariés des PME — 2025](https://www.oecd.org/en/publications/generative-ai-and-the-sme-workforce_2d08b99d-en.html) — Source du dossier initial, consultée le 2026-12-01. Enquête 2024 de plus de 5 000 PME dans sept pays ; obstacles déclarés. Publication 2025, pas mesure universelle de fin 2026.
- [Travail interne chez Anthropic — décembre 2025](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) — Source du dossier initial, consultée le 2026-12-01. Enquête auprès de 132 ingénieurs et chercheurs, 53 entretiens, données internes de 2025. Les 27 % de travaux nouveaux ne sont pas une moyenne entreprise mondiale.
- [DORA 2025 : rôle du système organisationnel](https://dora.dev/research/2025/dora-report/) — Source du dossier initial, consultée le 2026-12-01. Recherche sur le développement logiciel ; associations et organisation, pas garantie causale pour tout déploiement.
- [Devin 2.2 — 24 février 2026](https://cognition.com/blog/introducing-devin-2-2) — Source du dossier initial, consultée le 2026-12-01. Bureau et tests décrits par le fournisseur.
- [Kiro Crew : dépôt, licence et fonctions](https://github.com/kirodotdev/KiroCrew) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; état et inférence peuvent être hébergés à des endroits différents.
- [Usage de l’IA par taille d’entreprise — 2025](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises) — Source du dossier initial, consultée le 2026-12-01. UE, entreprises à partir de 10 personnes, secteurs couverts : 17,0 / 30,36 / 55,03 %. Au moins une technologie IA, pas seuls agents ni vitesse de transformation.

## 07 — Allouer le budget au travail utile

Comparer le travail terminé, la qualité, le temps humain et les attentes. Cas inventé : **48 h = 4 h de réalisation + 44 h ailleurs** ; réalisation ramenée à 1 h → **45 h**, pas 12 h. Budget mensuel du cas de 100 personnes : **8 × 1 000 + 22 × 300 + 50 × 60 = 17 600 €**. Aucun tarif fournisseur repris.

### Narration

Les usages n’ont pas tous les mêmes besoins. Comment répartir les budgets pour obtenir davantage de valeur sans bloquer l’apprentissage ? Le socle commun couvre les tâches courantes et la découverte. Des moyens renforcés financent ensuite les activités qui ont besoin de modèles, de contextes ou de durées plus importants. Une part d’expérimentation permet à de nouveaux utilisateurs de progresser.

Il faut regarder les résultats acceptés, les interruptions et les reprises, plutôt que récompenser le volume de tokens consommés. Un plafond trop faible peut empêcher de terminer un travail utile. Le budget doit donc suivre le besoin de l’activité et évoluer avec les résultats.

Les équipes produisent davantage et approfondissent leurs travaux. Comment rendre cette valeur visible, même lorsque le délai de livraison ne diminue pas ? Des tests auparavant délaissés, une analyse de besoin plus complète ou une revue supplémentaire peuvent améliorer le travail sans réduire le temps total. C’est une partie importante de la valeur des agents. Il faut aussi compter la validation humaine et les reprises.

Le suivi distingue donc le temps, le périmètre, la qualité et le coût complet. La capacité libérée peut être réinvestie dans d’autres travaux utiles. Cette lecture permet de reconnaître les progrès réels et de voir ce qui empêche encore l’équipe de livrer plus vite. Prenons un cas fictif : une modification prenait deux heures sans tests complémentaires ; avec l’agent, elle prend encore deux heures, mais comprend dix tests et une revue de sécurité.

Le gain observé porte d’abord sur la couverture du travail. Pour parler de temps économisé, il faut comparer des livrables de qualité et de périmètre équivalents.

Une équipe peut produire plus vite et continuer à attendre la livraison. Comment convertir le gain de l’agent en gain pour le métier ? Dans une chaîne fictive de quarante-huit heures, quatre heures servent à réaliser le travail et quarante-quatre aux autres étapes et attentes. Si la réalisation passe à une heure, le total devient quarante-cinq heures. Le gain existe, mais il reste limité par les files.

Les preuves peuvent être préparées plus tôt, les ressaisies réduites et les validations adaptées au risque. Les comités gardent leur rôle d’arbitrage sur les changements importants. La transformation consiste à rendre le flux plus rapide et plus fiable dans son ensemble.

Chiffrons une hypothèse budgétaire, uniquement pour apprendre à répartir les moyens. Dans notre équipe fictive, huit usages intensifs reçoivent chacun un budget mensuel de mille euros ; vingt-deux usages ciblés reçoivent trois cents euros ; cinquante usages courants reçoivent soixante euros. Les vingt personnes sans usage agentique n’ont pas de budget de tokens actif dans cet exemple. Le total est de dix-sept mille six cents euros par mois.

Ce calcul ne reprend aucun tarif fournisseur et ne garantit aucune économie. Il montre ce que l’on peut discuter : les travaux prioritaires, les limites par population et les résultats effectivement obtenus. Le budget peut être déplacé après observation. Il ne faut pas bloquer un travail utile pour préserver une répartition égale qui ne correspond plus aux usages.

### Sources

- [Copilot passe à la facturation à l’usage](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/) — Source du dossier initial, consultée le 2026-12-01. Objectif de soutenabilité exprimé par le fournisseur ; aucune marge autonome prouvée.
- [Enterprise : accès et usage séparés](https://support.claude.com/en/articles/9797531-what-is-the-enterprise-plan) — Source du dossier initial, consultée le 2026-12-01. Page du 1 septembre 2026 ; aucun multiplicateur universel entreprise/particulier.
- [DORA 2025 : rôle du système organisationnel](https://dora.dev/research/2025/dora-report/) — Source du dossier initial, consultée le 2026-12-01. Recherche sur le développement logiciel ; associations et organisation, pas garantie causale pour tout déploiement.
- [Skills in the AI age — 2026](https://www.oecd.org/en/publications/skills-in-the-ai-age_972bd15e-en/full-report/component-4.html) — Source du dossier initial, consultée le 2026-12-01. Compétences, formation et accès ; préconisations distinctes de preuves d’un effet chiffré.
- [Travail interne chez Anthropic — décembre 2025](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) — Source du dossier initial, consultée le 2026-12-01. Enquête auprès de 132 ingénieurs et chercheurs, 53 entretiens, données internes de 2025. Les 27 % de travaux nouveaux ne sont pas une moyenne entreprise mondiale.
- [Work Trend Index 2026 : usages et organisation](https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization) — Source du dossier initial, consultée le 2026-12-01. Enquête de 20 000 travailleurs utilisant l’IA dans 10 pays, plus télémétrie de produits. Déclarations et corrélations, pas taux mondial des quatre profils proposés.
- [METR : modification de l’expérience de productivité — février 2026](https://metr.org/blog/2026-02-24-uplift-update/) — Source du dossier initial, consultée le 2026-12-01. Résultat historique de début 2025 et biais de sélection dans le suivi ; pas estimation fiable de la productivité moyenne en décembre 2026.
- [DORA : fluidifier l’approbation des changements](https://dora.dev/capabilities/streamlining-change-approval/) — Source du dossier initial, consultée le 2026-12-01. Synthèse incluant résultats historiques de 2019. Revues par les pairs, automatisation et rôle stratégique des comités ; pas autorisation de supprimer les contrôles requis.
- [Working with AI — 23 novembre 2026](https://www.anthropic.com/research/working-with-ai) — Source du dossier initial, consultée le 2026-12-01. 66 entretiens auprès de 58 entreprises clientes ; qualitatif et sélection de clients, pas échantillon universel.

## 08 — Apprendre à mieux déléguer

Les réserves ont des causes diverses et compréhensibles. Former sur des tâches vérifiables : cadrer, produire un test, inspecter et reprendre. Partager des méthodes et des bots utiles rend un progrès individuel réutilisable.

### Narration

Les outils progressent plus vite que les habitudes de travail. Quel accompagnement permet aux personnes et aux responsables de les utiliser avec confiance ? Les réserves peuvent venir d’un risque réel, d’un manque de temps, de la peur de perdre sa compétence ou d’une charge de vérification mal reconnue. Comprendre ces raisons aide à agir. La formation aux risques gagne à être complétée par des exercices sur les tâches du métier.

L’utilisateur apprend à cadrer, à vérifier et à reprendre la main. Le manager apprend à juger la qualité et à ajuster le processus. Le partage des méthodes et des erreurs transforme alors une réussite individuelle en capacité d’équipe. Un atelier peut par exemple partir d’une correction de bug réelle : préparer la demande, faire ajouter le test qui reproduit le défaut, inspecter le changement et relancer les vérifications. Le responsable compare le résultat au comportement attendu.

C’est un exercice de travail vérifiable, complété par les règles de confidentialité applicables.

Dans notre équipe, une personne apprend à demander une correction vérifiable ; une autre prépare un bot de synthèse réutilisé par tous. Ces deux progrès n’ont pas la même forme. Nous gardons donc des exemples de travaux terminés, avec leurs entrées, leurs contrôles et les difficultés rencontrées. Une formation centrée seulement sur les interdictions ne fournit pas cette expérience pratique.

### Sources

- [IA générative et salariés des PME — 2025](https://www.oecd.org/en/publications/generative-ai-and-the-sme-workforce_2d08b99d-en.html) — Source du dossier initial, consultée le 2026-12-01. Enquête 2024 de plus de 5 000 PME dans sept pays ; obstacles déclarés. Publication 2025, pas mesure universelle de fin 2026.
- [Skills in the AI age — 2026](https://www.oecd.org/en/publications/skills-in-the-ai-age_972bd15e-en/full-report/component-4.html) — Source du dossier initial, consultée le 2026-12-01. Compétences, formation et accès ; préconisations distinctes de preuves d’un effet chiffré.
- [Working with AI — 23 novembre 2026](https://www.anthropic.com/research/working-with-ai) — Source du dossier initial, consultée le 2026-12-01. 66 entretiens auprès de 58 entreprises clientes ; qualitatif et sélection de clients, pas échantillon universel.
- [Assistance IA et acquisition de compétences — janvier 2026](https://www.anthropic.com/research/AI-assistance-coding-skills) — Source du dossier initial, consultée le 2026-12-01. Essai limité sur apprentissage d’une bibliothèque par des développeurs ; ne pas généraliser à toutes les formations ni à tous les modèles.
- [DORA 2025 : rôle du système organisationnel](https://dora.dev/research/2025/dora-report/) — Source du dossier initial, consultée le 2026-12-01. Recherche sur le développement logiciel ; associations et organisation, pas garantie causale pour tout déploiement.

## 09 — Kiro Crew et les chemins ouverts

**Kiro Crew** conserve une surface et des actifs de travail. **ACP** relie la surface à des agents compatibles ; le choix de l’inférence est une autre frontière. Goose, OpenCode, Pi et le client Codex apportent des possibilités distinctes, à tester sur les outils et droits nécessaires. Ouverture ne veut pas dire parité automatique.

### Narration

Les agents ouverts sont-ils une alternative praticable ? Oui, pour une entreprise ou un partenaire capable d’organiser leur exploitation. Goose, porté dans l’écosystème de l’Agentic AI Foundation, abrégée A A I F, propose plusieurs fournisseurs d’inférence et des voies locales. OpenCode privilégie aussi le choix des modèles. Pi fournit une base extensible ; DeepSeek Harness apporte une approche par plugins. Leur intérêt est de pouvoir adapter un comportement, changer un raccordement et conserver les méthodes utiles.

L’inférence peut rester achetée à un grand laboratoire ou être confiée à un service interne adapté. Le coût n’est donc pas nul, mais il se déplace vers un assemblage que l’entreprise peut davantage contrôler. Cette voie est particulièrement intéressante avec une surface commune qui évite de refaire tout l’environnement à chaque changement d’agent.

À quoi sert ACP dans ce choix de marché ? À connecter un agent compatible à une surface de travail sans reconstruire tout l’environnement. JetBrains peut conserver son éditeur ; Kiro Crew peut conserver ses conversations, ses applications et ses méthodes. Devin Desktop annonce également cette ouverture aux agents compatibles. Pour l’entreprise, c’est un mécanisme concret de remplacement et de mise en concurrence.

Il ne garantit pas que tous les agents disposent des mêmes outils ou produisent le même résultat. Il ne décide pas non plus quel modèle l’agent appelle. Il faut donc tester la reprise d’une tâche, les permissions et la récupération des résultats. L’intérêt stratégique est simple : le choix du moteur peut évoluer sans obliger les utilisateurs à abandonner tout leur espace de travail.

Pourquoi donner une place centrale à Kiro Crew ? Parce qu’il traite une dépendance que le seul choix de modèles ne résout pas : l’espace où restent les conversations, les applications, les bots et la mémoire du travail. Le projet ouvert peut être hébergé sur un hôte choisi. ACP permet d’y raccorder différents agents, notamment Kiro, Codex, Claude, goose, Pi ou OpenCode selon les intégrations.

Une entreprise peut donc conserver cette surface et ses méthodes tout en remplaçant le moteur d’une tâche. Il faut distinguer Kiro Crew de l’agent Kiro : utiliser Crew n’impose pas de confier toute l’inférence à AWS. L’intérêt est de garder les actifs de travail et de choisir les fournisseurs utiles. C’est une architecture à éprouver sur les outils, les accès et la reprise des tâches, puis à spécialiser avec les équipes.

Comment aller plus loin que le simple multimodèle d’une plateforme commerciale ? En séparant la surface Kiro Crew, l’agent qui exécute le travail et le service qui fournit l’inférence. Goose constitue une voie intéressante, avec plusieurs fournisseurs et des options locales ou internes adaptées. Cette séparation permet de changer le modèle sans déplacer tous les actifs du travail.

Si goose ne répond pas à une fonction, OpenCode, Pi ou le client Codex peuvent offrir d’autres raccordements pris en charge. La parité n’est pas automatique : il faut tester les outils, les autorisations et le résultat. Un premier cas peut être une analyse de dépôt ou la production d’une procédure interne. La décision porte alors sur une tâche et un service réellement maîtrisés, pas sur une promesse générale d’indépendance.

### Sources

- [goose : code, gouvernance et licence](https://github.com/aaif-goose/goose) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; pas preuve de qualification entreprise de toute configuration.
- [Fondation AAIF et projets fondateurs](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) — Source du dossier initial, consultée le 2026-12-01. Goose, MCP et AGENTS.md ; ne pas assimiler tous les standards à un même protocole.
- [goose : nouveau dépôt AAIF — avril 2026](https://goose.vcorp.ai/blog/2026/04/07/goose-moves-to-aaif/) — Source du dossier initial, consultée le 2026-12-01. Migration du projet ; AAIF annoncée en décembre 2025, migration distincte.
- [Fournisseurs goose, dont Ollama](https://goose-docs.ai/docs/getting-started/providers/) — Documentation revue le 4 décembre 2026. Voies distantes et locales documentées ; qualité des appels d’outils à tester par modèle.
- [OpenCode : dépôt public](https://github.com/anomalyco/opencode) — Source du dossier initial, consultée le 2026-12-01. Projet ouvert ; services et options de fournisseurs distincts.
- [OpenCode : fournisseurs et connexions](https://opencode.ai/docs/providers/) — Source du dossier initial, consultée le 2026-12-01. Multi-fournisseur et configuration ; conditions et authentification propres à chaque fournisseur.
- [Pi : moteur extensible et licence MIT](https://github.com/earendil-works/pi) — Source du dossier initial, consultée le 2026-12-01. Le dépôt badlogic/pi-mono redirige vers ce dépôt ; fonctions de base et extensions à distinguer.
- [DeepSeek Harness : code et licence MIT](https://github.com/deepseek-ai/deepseek-harness) — Source du dossier initial, consultée le 2026-12-01. Plugins et logiciel public ; ne rend pas tous les services de modèles ouverts.
- [Agent Client Protocol : spécification](https://agentclientprotocol.com/get-started/introduction) — Documentation revue le 4 décembre 2026. Client-agent ; local et distant ; pas barrière d’isolation automatique.
- [ACP dans les IDE JetBrains](https://www.jetbrains.com/help/ai-assistant/acp.html) — Source du dossier initial, consultée le 2026-12-01. Connexion sans abonnement JetBrains AI ; frais des agents et restrictions de l’organisation distincts.
- [Kiro Crew : dépôt, licence et fonctions](https://github.com/kirodotdev/KiroCrew) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; état et inférence peuvent être hébergés à des endroits différents.
- [Devin Desktop, 2 juin 2026](https://cognition.com/blog/introducing-devin-desktop) — Source du dossier initial, consultée le 2026-12-01. Gestion des agents locaux et cloud, espaces partagés et accueil d’agents ACP.
- [Kiro Crew ouvert — 4 août 2026](https://kiro.dev/changelog/crew/0-1/) — Source du dossier initial, consultée le 2026-12-01. Annonce datée ; état des fonctions actuelles précisé par le dépôt, pas priorité historique.
- [Kiro Crew : moteurs ACP et restrictions](https://github.com/kirodotdev/KiroCrew/blob/main/src/kiro_crew/docs/configuration.md) — Source du dossier initial, consultée le 2026-12-01. Codex, Pi, goose et OpenCode documentés ; parité et permissions non garanties. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [Kiro Crew : architecture de la passerelle](https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/overview.md) — Source du dossier initial, consultée le 2026-12-01. État, politiques et agents séparés ; lu dans le checkout local. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [Kiro Crew : modèle de sécurité et limites](https://github.com/kirodotdev/KiroCrew/blob/main/src/kiro_crew/docs/security-model.md) — Source du dossier initial, consultée le 2026-12-01. Lu localement ; approbation par défaut et capacités natives dépendent des moteurs et plateformes. Pas audit complet. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [Lecture locale Kiro Crew — commit 9ec2acba36](https://github.com/kirodotdev/KiroCrew/tree/9ec2acba36) — Source du dossier initial, consultée le 2026-12-01. README, configuration, architecture et modèle de sécurité lus ; aucun déploiement ou test d’inférence rejoué pour ce dossier. Aucune donnée personnelle incluse.

## 10 — Construire un portefeuille réversible

Retenir un portefeuille, pas une dépendance implicite à l’outil momentanément dominant. Un changement de tokens et de tarif se combine : **100 × 1,30 × 0,70 = 91** dans l’exercice. La décision compare résultat accepté, temps humain, coût et reprise ailleurs.

### Narration

Comment lire le comparatif ? Trois axes suffisent pour commencer. Pour le travail quotidien déjà intégré aux dépôts, Copilot conserve un avantage d’installation et propose des modèles d’OpenAI, d’Anthropic et de Google. Pour le travail intensif, Claude Code et Codex associent étroitement l’agent et les modèles de leur laboratoire. Pour un travail délégué dans le cloud puis repris sur le poste, Devin présente une combinaison plus complète de ce dont une équipe a besoin.

Factory offre aussi un large choix de modèles. Enfin, l’entreprise peut choisir une surface ouverte comme Kiro Crew et remplacer les agents par ACP. Ces axes ne doivent pas être confondus : avoir plusieurs modèles dans un produit ne signifie pas pouvoir récupérer facilement ses sessions ou changer de plateforme. Le tableau présente donc le service à rechercher et la dépendance à garder sous contrôle.

La facturation aux tokens rend les choix techniques visibles dans les budgets. Comment garder le contrôle du coût d’un travail ? Le contexte, le cache, le modèle et le nombre de reprises influencent la facture. Les changements de tokenizer modifient aussi la quantité de tokens pour un même contenu. Prenons un exemple fictif avec un coût de départ de cent. Une hausse de trente pour cent des tokens le porte à cent trente.

Une baisse du tarif de trente pour cent le ramène à quatre-vingt-onze. Pour choisir, il faut donc regarder les effets combinés et le travail accepté. L’environnement, les intégrations et la fiabilité font aussi partie de la valeur achetée.

Que retenir pour une politique d’entreprise ? Copilot peut rester un socle quotidien grâce à son intégration et au choix des modèles. Pour les travaux cloud longs ou repris en équipe, Devin mérite une évaluation prioritaire ; Factory apporte un autre choix multimodèle. Claude Code et Codex restent des capacités performantes à affecter aux travaux qui justifient leur coût, sans leur confier par défaut toute la continuité du travail.

Pour une personne non technique, ChatGPT vocal peut être une excellente porte d’entrée. Enfin, Kiro Crew et les agents ouverts fournissent un chemin pour conserver les méthodes, les résultats et le choix de l’inférence. Le pilote peut comparer une maintenance de dépôt et un dossier documentaire, avec des critères communs : résultat accepté, temps humain, coût et reprise par un autre moteur.

Notre décision peut maintenant tenir sur une page. Nous gardons un chemin courant facile d’accès, un chemin de délégation cloud à évaluer et un chemin ouvert qui permet de reprendre des travaux avec un autre moteur. Pour chacun, nous nommons les utilisateurs, les tâches, le budget et la manière de récupérer les fichiers et les résultats.

Le prochain essai compare un travail complet, pas une impression après cinq minutes. Le même besoin, les mêmes fichiers et les mêmes critères permettent de voir la place de chaque outil. L’équipe conserve ainsi les bénéfices des produits appréciés tout en préparant une alternative utilisable. C’est une stratégie de portefeuille : des choix explicites et révisables, plutôt qu’un outil imposé à tous les usages.

### Sources

- [Codex CLI : dépôt et licence](https://github.com/openai/codex) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 pour le dépôt ; pas pour tous les services et modèles.
- [Modèles Factory : catalogue et conditions](https://docs.factory.com/models) — Documentation revue le 4 décembre 2026. Catalogue natif et multiplicateurs ; pas preuve d’exclusivité face à toutes les offres.
- [Modèles selon les forfaits Grok Build](https://docs.grok.com/build/agents-window/help/models-and-usage/available-models) — Source du dossier initial, consultée le 2026-12-01. Tiers encore présents selon forfait ; pools propres et tiers distingués. Disponibilité à vérifier par compte.
- [Kiro Web en préversion — 7 mai 2026](https://kiro.dev/changelog/web/introducing-kiro-web-preview/) — Source du dossier initial, consultée le 2026-12-01. Modes collaboratif et autonome ; calendrier ne prouve pas l’adoption relative.
- [Antigravity dans Gemini Enterprise](https://antigravity.google/docs/enterprise) — Source du dossier initial, consultée le 2026-12-01. Produits et extensions pris en charge distincts ; pas généralisation à toutes les surfaces.
- [Agent Client Protocol : spécification](https://agentclientprotocol.com/get-started/introduction) — Documentation revue le 4 décembre 2026. Client-agent ; local et distant ; pas barrière d’isolation automatique.
- [Copilot passe à la facturation à l’usage](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/) — Source du dossier initial, consultée le 2026-12-01. Objectif de soutenabilité exprimé par le fournisseur ; aucune marge autonome prouvée.
- [Enterprise : accès et usage séparés](https://support.claude.com/en/articles/9797531-what-is-the-enterprise-plan) — Source du dossier initial, consultée le 2026-12-01. Page du 1 septembre 2026 ; aucun multiplicateur universel entreprise/particulier.
- [Tarifs et changement de tokenizer](https://platform.claude.com/docs/en/about-claude/pricing) — Source du dossier initial, consultée le 2026-12-01. Environ +30 % de tokens pour le même texte selon contenu ; ne reconstitue pas la facture complète.
- [Fusion Desktop/CLI — 11 septembre, MAJ octobre 2026](https://cognition.com/blog/local-fusion) — Documentation revue le 4 décembre 2026. Association lead/sidekick. Gain de 31 % attaché à la configuration et à l’indice cités, pas remise universelle.
- [Kiro Crew : dépôt, licence et fonctions](https://github.com/kirodotdev/KiroCrew) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; état et inférence peuvent être hébergés à des endroits différents.
- [Kiro Crew : moteurs ACP et restrictions](https://github.com/kirodotdev/KiroCrew/blob/main/src/kiro_crew/docs/configuration.md) — Source du dossier initial, consultée le 2026-12-01. Codex, Pi, goose et OpenCode documentés ; parité et permissions non garanties. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [Kiro Crew : modèle de sécurité et limites](https://github.com/kirodotdev/KiroCrew/blob/main/src/kiro_crew/docs/security-model.md) — Source du dossier initial, consultée le 2026-12-01. Lu localement ; approbation par défaut et capacités natives dépendent des moteurs et plateformes. Pas audit complet. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [goose : code, gouvernance et licence](https://github.com/aaif-goose/goose) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; pas preuve de qualification entreprise de toute configuration.
- [OpenCode : dépôt public](https://github.com/anomalyco/opencode) — Source du dossier initial, consultée le 2026-12-01. Projet ouvert ; services et options de fournisseurs distincts.
- [Pi : moteur extensible et licence MIT](https://github.com/earendil-works/pi) — Source du dossier initial, consultée le 2026-12-01. Le dépôt badlogic/pi-mono redirige vers ce dépôt ; fonctions de base et extensions à distinguer.
- [DeepSeek Harness : code et licence MIT](https://github.com/deepseek-ai/deepseek-harness) — Source du dossier initial, consultée le 2026-12-01. Plugins et logiciel public ; ne rend pas tous les services de modèles ouverts.

## Exercices facultatifs

### Dans le cas fictif, combien représentent 8 budgets de 1 000 €, 22 de 300 € et 50 de 60 € par mois ?

17 600 €.

8 000 + 6 600 + 3 000 = 17 600 €, simple allocation inventée à confronter aux travaux utiles.

### Un cycle fait 60 h : 6 h de réalisation, 54 h d’autres étapes. L’agent ramène la réalisation à 2 h. Quel total si rien d’autre ne change ?

56 h.

54 + 2 = 56 h ; le processus devient une partie du prochain travail d’amélioration.

### L’entreprise choisit plusieurs modèles dans une plateforme. Quelle indépendance a-t-elle déjà démontrée ?

Seulement le choix de modèles permis par ce produit ; la récupération du travail reste à tester.

Le multimodèle est utile mais distinct de la réversibilité de la surface et du travail.

### À travail identique dans un calcul fictif, les tokens facturés augmentent de 25 % et leur prix baisse de 20 %. Que devient un coût initial de 100 ?

100.

100 × 1,25 × 0,80 = 100. Il faut composer les facteurs, pas soustraire les pourcentages.

## Glossaire

- **AAIF** : Agentic AI Foundation : fondation de projets d’agents, dont goose.
- **Portefeuille d’outils** : Choix explicite de plusieurs chemins selon les utilisateurs et travaux, avec budgets et reprises définis.
- **Lead / sidekick** : Répartition entre un modèle de préparation/revue et un modèle d’exécution plus économique dans Fusion.
- **Reprise du travail** : Possibilité testée de récupérer les fichiers, résultats et informations nécessaires pour continuer avec un autre environnement.

## Registre des sources

- [Rapport annuel Microsoft 2026](https://www.microsoft.com/investor/reports/ar26/) — Documentation revue le 4 décembre 2026. 50 millions d’utilisateurs GitHub Copilot ; pas utilisateurs actifs payants et pas part de marché.
- [Devin Desktop, 2 juin 2026](https://cognition.com/blog/introducing-devin-desktop) — Source du dossier initial, consultée le 2026-12-01. Gestion des agents locaux et cloud, espaces partagés et accueil d’agents ACP.
- [Fusion Desktop/CLI — 11 septembre, MAJ octobre 2026](https://cognition.com/blog/local-fusion) — Documentation revue le 4 décembre 2026. Association lead/sidekick. Gain de 31 % attaché à la configuration et à l’indice cités, pas remise universelle.
- [GPT-6.2 Astra et Sol : résultats publiés](https://openai.com/index/introducing-gpt-6-2-astra-sol/) — Documentation revue le 4 décembre 2026. Benchmarks fournisseur avec réglages et périmètres ; aucune supériorité générale de 30 % déduite.
- [Kiro Crew : dépôt, licence et fonctions](https://github.com/kirodotdev/KiroCrew) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; état et inférence peuvent être hébergés à des endroits différents.
- [Fournisseurs goose, dont Ollama](https://goose-docs.ai/docs/getting-started/providers/) — Documentation revue le 4 décembre 2026. Voies distantes et locales documentées ; qualité des appels d’outils à tester par modèle.
- [Modèles pris en charge par Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models) — Documentation revue le 4 décembre 2026. Catalogue multi-fournisseurs ; accès selon le forfait et la surface. Le rôle d’intégrateur/suiveur est l’analyse du dossier.
- [Copilot passe à la facturation à l’usage](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/) — Source du dossier initial, consultée le 2026-12-01. Objectif de soutenabilité exprimé par le fournisseur ; aucune marge autonome prouvée.
- [Facturation à l’usage active au 1er juin 2026](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/) — Documentation revue le 4 décembre 2026. Date et modalités du basculement ; pas mesure du départ des utilisateurs.
- [Retours sur les crédits et les usages Copilot](https://github.com/orgs/community/discussions/197089) — Source du dossier initial, consultée le 2026-12-01. Retours publics d’utilisateurs et de personnes décrivant leurs équipes, non échantillonnés ; pas estimation d’un mouvement global.
- [Développement commercial Claude Code — 12 février 2026](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) — Source du dossier initial, consultée le 2026-12-01. Plus de 2,5 Md$ annualisés à cette date, pas revenu annuel réalisé ni photographie de décembre.
- [Forfaits Claude](https://claude.com/pricing) — Documentation revue le 4 décembre 2026. Prix publics en dollars, hors taxes, lecture au 1 décembre 2026. Contrats et anciennes formules distincts.
- [Enterprise : accès et usage séparés](https://support.claude.com/en/articles/9797531-what-is-the-enterprise-plan) — Source du dossier initial, consultée le 2026-12-01. Page du 1 septembre 2026 ; aucun multiplicateur universel entreprise/particulier.
- [Tarifs et changement de tokenizer](https://platform.claude.com/docs/en/about-claude/pricing) — Source du dossier initial, consultée le 2026-12-01. Environ +30 % de tokens pour le même texte selon contenu ; ne reconstitue pas la facture complète.
- [Modes de déploiement entreprise de Claude Code](https://code.claude.com/docs/en/third-party-integrations) — Documentation revue le 4 décembre 2026. Anthropic direct ou services cloud ; changer d’hébergement ne donne pas un catalogue libre de modèles d’autres auteurs.
- [Codex CLI : dépôt et licence](https://github.com/openai/codex) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 pour le dépôt ; pas pour tous les services et modèles.
- [ChatGPT Work et Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) — Source du dossier initial, consultée le 2026-12-01. Description des surfaces et du travail cloud ; ne transforme pas les services en logiciel entièrement ouvert.
- [Conversation vocale ChatGPT](https://help.openai.com/en/articles/20001274-chatgpt-voice) — Source du dossier initial, consultée le 2026-12-01. Conversation naturelle, texte et sorties visuelles selon fonctionnalités disponibles. Valeur pour les métiers : analyse d’usage du dossier.
- [Devin : fonctions et intégrations](https://docs.devin.ai/get-started/devin-intro) — Source du dossier initial, consultée le 2026-12-01. Sessions, outils, équipes, bots, applications et intégrations ; priorité proposée au cloud = jugement d’adéquation, pas rang universel.
- [Devin : déploiements et contrôles entreprise](https://docs.devin.ai/enterprise/overview) — Documentation revue le 4 décembre 2026. Documentation produit ; modalités exactes dépendent du déploiement et du contrat.
- [Devin délègue à plusieurs Devins — mars 2026](https://cognition.com/blog/devin-can-now-manage-devins) — Source du dossier initial, consultée le 2026-12-01. Fonctions de délégation ; ne prouve pas un classement général des agents.
- [Grok Bot : lancement — 11 août 2026](https://forum.cursor.com/t/introducing-grok-bot/168053) — Source du dossier initial, consultée le 2026-12-01. Ordinateurs persistants et bots ; description du lancement, pas palmarès.
- [Extension des offres — 26 août 2026](https://x.ai/news/grok-bot-more-plans) — Source du dossier initial, consultée le 2026-12-01. Disponibilité élargie ; ne pas figer les seuls plans de lancement.
- [Kiro Web en préversion — 7 mai 2026](https://kiro.dev/changelog/web/introducing-kiro-web-preview/) — Source du dossier initial, consultée le 2026-12-01. Modes collaboratif et autonome ; calendrier ne prouve pas l’adoption relative.
- [Antigravity dans Gemini Enterprise](https://antigravity.google/docs/enterprise) — Source du dossier initial, consultée le 2026-12-01. Produits et extensions pris en charge distincts ; pas généralisation à toutes les surfaces.
- [Acquisition finalisée — 14 août 2026](https://prod.cursor.com/blog/joining-spacex) — Source du dossier initial, consultée le 2026-12-01. Acquisition de la société ; pas preuve d’un achat de données distinct.
- [Cursor devient Grok Build — 30 novembre 2026](https://forum.cursor.com/t/cursor-is-now-grok-build/179623) — Documentation revue le 4 décembre 2026. Nom mis à jour à la date du dossier ; ancien nom gardé comme repère.
- [Modèles selon les forfaits Grok Build](https://docs.grok.com/build/agents-window/help/models-and-usage/available-models) — Source du dossier initial, consultée le 2026-12-01. Tiers encore présents selon forfait ; pools propres et tiers distingués. Disponibilité à vérifier par compte.
- [Contrat Cursor : mise à jour du 12 novembre](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) — Source du dossier initial, consultée le 2026-12-01. Prolongation temporaire annoncée : ne pas traiter le 12 novembre comme coupure générale réalisée.
- [Modèles Factory : catalogue et conditions](https://docs.factory.com/models) — Documentation revue le 4 décembre 2026. Catalogue natif et multiplicateurs ; pas preuve d’exclusivité face à toutes les offres.
- [OpenCode : fournisseurs et connexions](https://opencode.ai/docs/providers/) — Source du dossier initial, consultée le 2026-12-01. Multi-fournisseur et configuration ; conditions et authentification propres à chaque fournisseur.
- [Intégrations ACP de Kiro](https://kiro.dev/docs/acp/) — Source du dossier initial, consultée le 2026-12-01. Interface agent-client ; distincte du service de modèles Bedrock.
- [Antigravity 2.0 — 19 mai 2026](https://antigravity.google/blog/introducing-google-antigravity-2-0) — Source du dossier initial, consultée le 2026-12-01. Évolution de produit ; aucune part de marché déduite.
- [Prix et voies entreprise Antigravity](https://www.antigravity.google/pricing) — Source du dossier initial, consultée le 2026-12-01. Catalogue évolutif au 1 décembre 2026.
- [Work Trend Index 2026 : usages et organisation](https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization) — Source du dossier initial, consultée le 2026-12-01. Enquête de 20 000 travailleurs utilisant l’IA dans 10 pays, plus télémétrie de produits. Déclarations et corrélations, pas taux mondial des quatre profils proposés.
- [Working with AI — 23 novembre 2026](https://www.anthropic.com/research/working-with-ai) — Source du dossier initial, consultée le 2026-12-01. 66 entretiens auprès de 58 entreprises clientes ; qualitatif et sélection de clients, pas échantillon universel.
- [IA générative et salariés des PME — 2025](https://www.oecd.org/en/publications/generative-ai-and-the-sme-workforce_2d08b99d-en.html) — Source du dossier initial, consultée le 2026-12-01. Enquête 2024 de plus de 5 000 PME dans sept pays ; obstacles déclarés. Publication 2025, pas mesure universelle de fin 2026.
- [Travail interne chez Anthropic — décembre 2025](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) — Source du dossier initial, consultée le 2026-12-01. Enquête auprès de 132 ingénieurs et chercheurs, 53 entretiens, données internes de 2025. Les 27 % de travaux nouveaux ne sont pas une moyenne entreprise mondiale.
- [DORA 2025 : rôle du système organisationnel](https://dora.dev/research/2025/dora-report/) — Source du dossier initial, consultée le 2026-12-01. Recherche sur le développement logiciel ; associations et organisation, pas garantie causale pour tout déploiement.
- [Devin 2.2 — 24 février 2026](https://cognition.com/blog/introducing-devin-2-2) — Source du dossier initial, consultée le 2026-12-01. Bureau et tests décrits par le fournisseur.
- [Usage de l’IA par taille d’entreprise — 2025](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises) — Source du dossier initial, consultée le 2026-12-01. UE, entreprises à partir de 10 personnes, secteurs couverts : 17,0 / 30,36 / 55,03 %. Au moins une technologie IA, pas seuls agents ni vitesse de transformation.
- [Skills in the AI age — 2026](https://www.oecd.org/en/publications/skills-in-the-ai-age_972bd15e-en/full-report/component-4.html) — Source du dossier initial, consultée le 2026-12-01. Compétences, formation et accès ; préconisations distinctes de preuves d’un effet chiffré.
- [METR : modification de l’expérience de productivité — février 2026](https://metr.org/blog/2026-02-24-uplift-update/) — Source du dossier initial, consultée le 2026-12-01. Résultat historique de début 2025 et biais de sélection dans le suivi ; pas estimation fiable de la productivité moyenne en décembre 2026.
- [DORA : fluidifier l’approbation des changements](https://dora.dev/capabilities/streamlining-change-approval/) — Source du dossier initial, consultée le 2026-12-01. Synthèse incluant résultats historiques de 2019. Revues par les pairs, automatisation et rôle stratégique des comités ; pas autorisation de supprimer les contrôles requis.
- [Assistance IA et acquisition de compétences — janvier 2026](https://www.anthropic.com/research/AI-assistance-coding-skills) — Source du dossier initial, consultée le 2026-12-01. Essai limité sur apprentissage d’une bibliothèque par des développeurs ; ne pas généraliser à toutes les formations ni à tous les modèles.
- [goose : code, gouvernance et licence](https://github.com/aaif-goose/goose) — Source du dossier initial, consultée le 2026-12-01. Apache 2.0 ; pas preuve de qualification entreprise de toute configuration.
- [Fondation AAIF et projets fondateurs](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) — Source du dossier initial, consultée le 2026-12-01. Goose, MCP et AGENTS.md ; ne pas assimiler tous les standards à un même protocole.
- [goose : nouveau dépôt AAIF — avril 2026](https://goose.vcorp.ai/blog/2026/04/07/goose-moves-to-aaif/) — Source du dossier initial, consultée le 2026-12-01. Migration du projet ; AAIF annoncée en décembre 2025, migration distincte.
- [OpenCode : dépôt public](https://github.com/anomalyco/opencode) — Source du dossier initial, consultée le 2026-12-01. Projet ouvert ; services et options de fournisseurs distincts.
- [Pi : moteur extensible et licence MIT](https://github.com/earendil-works/pi) — Source du dossier initial, consultée le 2026-12-01. Le dépôt badlogic/pi-mono redirige vers ce dépôt ; fonctions de base et extensions à distinguer.
- [DeepSeek Harness : code et licence MIT](https://github.com/deepseek-ai/deepseek-harness) — Source du dossier initial, consultée le 2026-12-01. Plugins et logiciel public ; ne rend pas tous les services de modèles ouverts.
- [Agent Client Protocol : spécification](https://agentclientprotocol.com/get-started/introduction) — Documentation revue le 4 décembre 2026. Client-agent ; local et distant ; pas barrière d’isolation automatique.
- [ACP dans les IDE JetBrains](https://www.jetbrains.com/help/ai-assistant/acp.html) — Source du dossier initial, consultée le 2026-12-01. Connexion sans abonnement JetBrains AI ; frais des agents et restrictions de l’organisation distincts.
- [Kiro Crew ouvert — 4 août 2026](https://kiro.dev/changelog/crew/0-1/) — Source du dossier initial, consultée le 2026-12-01. Annonce datée ; état des fonctions actuelles précisé par le dépôt, pas priorité historique.
- [Kiro Crew : moteurs ACP et restrictions](https://github.com/kirodotdev/KiroCrew/blob/main/src/kiro_crew/docs/configuration.md) — Source du dossier initial, consultée le 2026-12-01. Codex, Pi, goose et OpenCode documentés ; parité et permissions non garanties. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [Kiro Crew : architecture de la passerelle](https://github.com/kirodotdev/KiroCrew/blob/main/docs/architecture/overview.md) — Source du dossier initial, consultée le 2026-12-01. État, politiques et agents séparés ; lu dans le checkout local. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [Kiro Crew : modèle de sécurité et limites](https://github.com/kirodotdev/KiroCrew/blob/main/src/kiro_crew/docs/security-model.md) — Source du dossier initial, consultée le 2026-12-01. Lu localement ; approbation par défaut et capacités natives dépendent des moteurs et plateformes. Pas audit complet. Lecture fondée sur le checkout local 9ec2acba36 ; le lien public main peut évoluer. La page figée à ce commit n’a pas pu être récupérée par le navigateur de recherche.
- [Lecture locale Kiro Crew — commit 9ec2acba36](https://github.com/kirodotdev/KiroCrew/tree/9ec2acba36) — Source du dossier initial, consultée le 2026-12-01. README, configuration, architecture et modèle de sécurité lus ; aucun déploiement ou test d’inférence rejoué pour ce dossier. Aucune donnée personnelle incluse.
- [OpenAI : accord du 2 décembre avec SpaceX pour Grok Build](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) — Mise à jour du 2 décembre 2026. Accès maintenu ; ne pas présenter la coupure prévue comme réalisée.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
