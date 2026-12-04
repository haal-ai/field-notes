# 208 — Efficacité : résultats utiles, énergie et eau

Nous relions les ressources au travail réellement obtenu. Des mesures publiées et des calculs séparés apprennent à distinguer puissance, énergie, eau, périmètres et effet du volume des usages.

## Objectif

Lire une mesure de ressources, construire un protocole comparable et calculer la consommation par résultat accepté sans masquer la consommation totale.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Chercher le même résultat avec moins de ressources

Le but technique est de produire le résultat utile avec moins de ressources, ou davantage de résultats utiles avec les mêmes ressources. Qualité, délai et consommation doivent rester liés.

Le cours sépare données publiées, mesures locales possibles et exemples inventés. Une baisse par requête ne garantit pas une baisse de la consommation totale.

### Narration

Une nouvelle installation consomme moins pour chaque résultat, mais sa facture électrique augmente. Les deux observations peuvent être vraies. Nous allons suivre une tâche, sa mesure et son volume pour comprendre où se gagnent réellement l’énergie et les ressources.

Nous savons définir des cas et évaluer leurs résultats. Ajoutons maintenant les ressources nécessaires pour les obtenir. La question pratique devient : pouvons-nous produire le même travail utile avec moins d’énergie, ou davantage de travail utile avec une quantité de ressources donnée ?

Le résultat doit garder son niveau de qualité. Une réponse plus courte mais inutilisable peut consommer moins sans rendre le même service. Des reprises multiples peuvent aussi effacer une partie du gain apparent d’un premier appel. Nous conserverons donc les critères et les tentatives de la 207 dans le protocole de mesure.

Nous distinguerons plusieurs quantités. La puissance décrit un instant ou une moyenne sur un intervalle. L’énergie additionne cette puissance sur une durée. L’eau et les émissions demandent d’autres périmètres et d’autres données. Nous ne les fusionnerons pas dans une seule note sans expliquer le choix qui la construit.

Certaines valeurs seront calculées sur des exemples inventés. D’autres viennent d’opérateurs qui publient leur méthode et leurs données. Leur statut restera visible. Une moyenne annuelle de flotte et la consommation d’un travail particulier ne répondent pas à la même question, même si elles utilisent toutes les deux des kilowattheures.

Le lieu et l’organisation du service peuvent changer le résultat. Un appareil local évite certains échanges mais peut rester peu utilisé. Un service partagé peut amortir du matériel et conserver aussi une capacité en attente. Il faut mesurer la combinaison réelle plutôt que déduire son efficacité du mot local ou cloud.

Nous allons commencer par une mesure de puissance variable pour obtenir une énergie. Nous ouvrirons ensuite les frontières du calcul, puis des données Google et Amazon précisément datées. Enfin, nous ramènerons les chiffres aux résultats acceptés et au volume total d’usage. Cela donnera une méthode technique pour agir, sans devoir transformer chaque choix en débat général pour ou contre toute utilisation de l’IA.

### Sources

- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.
- [ML.ENERGY — Profiling LLM energy consumption on Macs](https://ml.energy/blog/energy/measurement/profiling-llm-energy-consumption-on-macs/) — Expérience et code du 17 mai 2025 ; méthode relue le 3 décembre 2026. Méthode et outils de mesure Apple Silicon ; domaines CPU/GPU/DRAM à distinguer d’un compteur de prise. Aucun chiffre de cette démo n’est présenté comme un benchmark des modèles actuels.

## 02 — L’énergie est la puissance accumulée dans le temps

Exemple inventé : 100 W pendant 10 s puis 200 W pendant 20 s donnent 5000 J, soit environ 1,39 Wh. Un Wh vaut 3600 J.

Le maximum de puissance ne suffit pas à ce calcul. Avec des relevés espacés, il faut annoncer la méthode d’intégration et ses limites.

### Narration

Une puissance maximale n’est pas une consommation d’énergie. Pour connaître ce qu’un travail a demandé, nous devons suivre la puissance sur sa durée. Nous pouvons le faire avec des relevés successifs, en choisissant une méthode qui tient compte des intervalles entre les mesures.

Dans notre exemple inventé, la machine demande cent watts pendant dix secondes, puis deux cents watts pendant vingt secondes. Nous supposons la puissance constante à l’intérieur de chacun de ces deux intervalles. Cette hypothèse nous permet de calculer exactement l’énergie du petit dessin.

Le premier intervalle représente mille joules. Le second représente quatre mille joules. Nous obtenons cinq mille joules au total. Comme un wattheure vaut trois mille six cents joules, cette énergie correspond à environ un virgule trente-neuf wattheure. Le maximum de deux cents watts ne décrit pas à lui seul ces trente secondes.

Avec un capteur réel, les valeurs arrivent à une certaine fréquence et peuvent déjà être moyennées. Nous devons connaître ce que le capteur représente. Des pointes très courtes peuvent être lissées ou manquées par des relevés trop espacés. La précision annoncée doit rester compatible avec cette observation.

Le début et la fin doivent aussi correspondre au travail mesuré. Avons-nous inclus le chargement du modèle ? La préparation des données ? Les reprises et les vérifications ? Une réponse qui semble moins consommer parce qu’elle s’arrête avant un test nécessaire ne représente pas encore le même résultat utile.

Nous disposons maintenant d’une énergie sur une durée définie. Il reste à savoir ce que le capteur englobe. Un compteur de prise, un domaine GPU et une mesure logicielle d’une partie de puce ne voient pas les mêmes composants. Ouvrons cette frontière avant de comparer des machines ou des services.

### Sources

- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [ML.ENERGY — Profiling LLM energy consumption on Macs](https://ml.energy/blog/energy/measurement/profiling-llm-energy-consumption-on-macs/) — Expérience et code du 17 mai 2025 ; méthode relue le 3 décembre 2026. Méthode et outils de mesure Apple Silicon ; domaines CPU/GPU/DRAM à distinguer d’un compteur de prise. Aucun chiffre de cette démo n’est présenté comme un benchmark des modèles actuels.

## 03 — Mesurer le GPU, la machine ou le service complet

Une mesure GPU peut exclure processeur, mémoire hôte, stockage, réseau et refroidissement. Une mesure à la prise inclut un autre ensemble, avec sa propre précision.

L’énergie totale pendant le travail et le supplément par rapport au repos répondent à deux questions différentes. L’allocation de l’attente dans un service partagé doit être explicitée.

### Narration

Un nombre en wattheures n’est comparable qu’avec sa frontière. Un capteur de GPU mesure un domaine matériel défini. Un compteur de prise mesure l’ensemble alimenté par cette prise. Un service de centre de données ajoute encore des équipements et des ressources qui ne sont pas directement visibles dans le processus du modèle.

Les outils Apple Silicon illustrent cette différence. Les méthodes présentées par ML.ENERGY distinguent des domaines comme CPU, GPU et mémoire. Ces valeurs sont utiles pour comprendre un calcul local, mais leur somme ne devient pas automatiquement la lecture complète d’une prise avec écran, alimentation et autres périphériques. Nous devons garder le nom du domaine observé.

L’énergie au repos doit aussi être traitée. Si notre machine demandait cinquante watts sans la tâche pendant les trente secondes de l’exemple précédent, cela représenterait mille cinq cents joules. Le supplément au-dessus de ce repos serait trois mille cinq cents joules, différent des cinq mille joules totaux pendant l’intervalle.

Le supplément aide à étudier l’effet immédiat d’une tâche sur une machine déjà allumée. Le total aide à rendre compte de l’énergie réellement demandée pendant son utilisation. Pour un service maintenu disponible, les périodes peu occupées et la capacité de secours ne disparaissent pas. Leur attribution doit correspondre à la question posée.

Il faut également distinguer fonctionnement et cycle de vie. Une mesure électrique pendant une requête ne compte pas à elle seule la fabrication du matériel ou son remplacement. Si l’analyse veut inclure ces postes, elle doit ajouter une méthode et des données adaptées, au lieu de présenter les watts opérationnels comme toute l’empreinte.

Nous pouvons donc afficher plusieurs périmètres utiles, à condition de les nommer. Une étude publiée donne un exemple concret de cette différence à grande échelle. Nous allons regarder son périmètre et ses valeurs, puis limiter soigneusement la conclusion à ce que ces valeurs décrivent.

### Sources

- [ML.ENERGY — Profiling LLM energy consumption on Macs](https://ml.energy/blog/energy/measurement/profiling-llm-energy-consumption-on-macs/) — Expérience et code du 17 mai 2025 ; méthode relue le 3 décembre 2026. Méthode et outils de mesure Apple Silicon ; domaines CPU/GPU/DRAM à distinguer d’un compteur de prise. Aucun chiffre de cette démo n’est présenté comme un benchmark des modèles actuels.
- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.

## 04 — Un exemple publié : le périmètre change le chiffre

Google rapporte pour le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en méthode complète, contre 0,10 Wh sur une méthode et un échantillon plus étroits.

La décomposition complète arrondie est 0,14 Wh d’accélérateurs actifs + 0,06 Wh d’hôte + 0,02 Wh d’inactivité provisionnée + 0,02 Wh d’infrastructure. Ce n’est ni la moyenne de tous les prompts ni une mesure de tous les services IA.

### Narration

L’étude publiée par Google en août deux mille vingt-cinq porte sur le prompt texte médian de Gemini Apps en mai de la même année. Elle rapporte zéro virgule vingt-quatre wattheure avec sa méthode complète. Une méthode plus étroite, sur un échantillon plus favorable, donne zéro virgule dix wattheure. Le périmètre et l’échantillon changent ensemble.

La décomposition arrondie de la méthode complète donne zéro virgule quatorze watt heure d’énergie pour les accélérateurs actifs, zéro virgule zéro six pour l’hôte, zéro virgule zéro deux pour la capacité inactive provisionnée et zéro virgule zéro deux pour l’infrastructure. Ces quatre postes totalisent zéro virgule vingt-quatre watt heure d’énergie. Il s’agit d’une énergie consommée pendant la demande, pas d’une puissance instantanée. Ce sont des valeurs publiées par l’opérateur, avec sa méthode.

Ce résultat enseigne d’abord une règle de lecture. Comparer seulement les accélérateurs les mieux occupés à un service complet peut donner une image trompeuse de l’écart. Une ressource conservée disponible peut participer au coût du service même lorsqu’une requête précise ne l’occupe pas directement.

Il faut aussi garder la date et le type de travail. Le chiffre ne représente pas tous les modèles, toutes les longueurs de réponse ni tous les prompts de deux mille vingt-six. Il ne permet pas de dimensionner directement une tâche de code interne ou une analyse de gros documents sans autre mesure.

Le mot médian est essentiel. Il décrit une valeur centrale dans la distribution retenue, pas le total divisé par le nombre de demandes. Nous ne pouvons donc pas multiplier cette médiane par le nombre d’usages pour obtenir automatiquement une consommation réelle de flotte.

Nous allons démontrer ce dernier point avec cinq valeurs inventées, indépendantes de Google. Le calcul est court mais évite un raccourci fréquent. Ensuite, nous ouvrirons le PUE, qui sert à passer de l’énergie des équipements informatiques à un périmètre de bâtiment défini, sans confondre ce ratio avec l’efficacité du modèle.

### Sources

- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.

## 05 — La médiane ne permet pas d’additionner la consommation

Cinq consommations inventées : 1, 1, 1, 1 et 10 Wh. Total : 14 Wh ; médiane : 1 Wh ; moyenne : 2,8 Wh.

Multiplier la médiane par cinq donnerait 5 Wh, pas le total. Pour un ensemble mesuré, on additionne les énergies ou on utilise une moyenne correspondant réellement à cet ensemble.

### Narration

La 106 a distingué moyenne et médiane pour les durées. Appliquons cette distinction à un total de ressources. Une valeur centrale est utile pour décrire une demande typique, mais elle ne remplace pas l’addition des énergies lorsque les demandes sont très différentes.

Prenons cinq consommations inventées, exprimées en wattheures. Quatre demandes consomment une unité chacune. La cinquième en consomme dix. La médiane est la troisième valeur de la série classée : elle vaut une unité. Le cas coûteux reste présent, même s’il ne change pas cette valeur centrale.

Le total vaut quatorze unités d’énergie. En divisant ce total par cinq, on obtient une moyenne de deux virgule huit. Si nous avions simplement multiplié la médiane par le nombre de demandes, nous aurions trouvé cinq. Nous aurions donc sous-estimé le total de neuf unités, sans que la machine ait moins consommé.

La demande plus coûteuse doit rester visible. Elle peut correspondre à un besoin légitime, à une longue sortie ou à des reprises. L’objectif n’est pas de la supprimer pour améliorer la présentation, mais de comprendre son rôle dans le résultat utile et dans le total.

Pour une flotte réelle, on utilise donc une somme mesurée ou une estimation construite avec une distribution et des hypothèses explicites. Une moyenne annuelle doit également correspondre au périmètre et à la période retenus. Mélanger une statistique médiane d’un produit et un volume global d’autres usages donnerait un total sans base suffisante.

Nous garderons cette règle pour les comparaisons par résultat accepté et pour le volume total. Avant cela, un poste de bâtiment demande un ratio particulier. Le PUE permet de décrire l’écart entre l’énergie des équipements informatiques et celle du site selon sa frontière de mesure ; il ne dit pas si les calculs étaient utiles.

### Sources

- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.

## 06 — Le PUE mesure un surcoût de bâtiment, pas la qualité du calcul

PUE signifie Power Usage Effectiveness : énergie totale du site divisée par énergie IT, sur un périmètre et une période définis. Google déclare 1,09 en moyenne annuelle de flotte pour 2025.

Exemple à ce ratio : 1 MWh IT correspond à 1,09 MWh de site, soit 90 kWh supplémentaires. Un PUE bas ne garantit ni un modèle efficace ni une faible consommation totale.

### Narration

Le PUE, pour Power Usage Effectiveness, rapproche l’énergie totale du site de celle des équipements informatiques. Le numérateur et le dénominateur doivent couvrir la même période et une frontière documentée. Un ratio proche de un signifie que les autres postes ajoutent relativement peu à l’énergie informatique.

Google déclare un PUE annuel moyen de flotte de un virgule zéro neuf pour deux mille vingt-cinq. Nous conservons ce statut de donnée opérateur et son périmètre global. Une moyenne de flotte n’est pas la mesure instantanée du site qui traiterait une requête particulière.

Pour comprendre le ratio, appliquons un virgule zéro neuf à un exemple d’un mégawattheure informatique. Le site consommerait un virgule zéro neuf mégawattheure sur le même intervalle. La différence est zéro virgule zéro neuf mégawattheure, soit quatre-vingt-dix kilowattheures de postes supplémentaires dans ce périmètre.

Ces quatre-vingt-dix kilowattheures s’ajoutent aux mille kilowattheures de calcul. Pour cent unités consacrées à l’informatique, cela fait neuf unités supplémentaires pour les autres postes. Le ratio prend donc l’énergie informatique comme référence. Prendre toute l’énergie du site comme référence donnerait un autre pourcentage.

Le PUE ne sait pas si le modèle a produit un résultat correct, si le batch était utile ou si beaucoup de travail a été refait. Une installation peut avoir un bon ratio de bâtiment et consommer beaucoup pour un service peu efficace. Il faut donc conserver les mesures de calcul et les résultats acceptés à côté du ratio.

Nous devons aussi éviter le double comptage. Si une valeur par requête inclut déjà l’infrastructure, lui appliquer encore un PUE peut rajouter le même poste une seconde fois. Chaque mesure doit annoncer ce qui est déjà compris. L’eau demande la même attention aux frontières, avec une distinction supplémentaire entre ce qui circule, ce qui est prélevé et ce qui est consommé.

### Sources

- [Google — Data center efficiency](https://datacenters.google/efficiency/) — Documentation consultée le 3 décembre 2026. PUE annuel mondial 2025 déclaré à 1,09 ; moyenne de flotte, pas mesure d’une requête.

## 07 — L’eau doit garder son type, sa localisation et son dénominateur

Amazon déclare un WUE de 0,25 ; 0,19 ; 0,18 ; 0,15 ; 0,12 L/kWh pour 2021–2025. Sa définition porte sur l’eau prélevée par kWh de charge IT en moyenne.

Ce n’est ni un débit de boucle ni directement l’eau consommée par une requête. Les volumes, l’origine de l’eau et le stress local restent nécessaires.

### Narration

La 205 a calculé un débit de circulation dans une boucle. Cette eau peut tourner plusieurs fois ; son débit ne décrit pas directement l’eau neuve prélevée. Pour analyser une ressource en eau, nous devons aussi distinguer le prélèvement, le retour éventuel et la consommation, par exemple par évaporation.

Le rapport Amazon sur deux mille vingt-cinq donne un exemple de série documentée. Son WUE, pour Water Use Effectiveness, passe de zéro virgule vingt-cinq litre par kilowattheure en deux mille vingt et un à zéro virgule douze en deux mille vingt-cinq. La série intermédiaire est affichée dans le graphique.

La définition du rapport utilise l’eau prélevée par kilowattheure de charge informatique, en moyenne. Nous gardons donc le mot prélevée. Nous ne le remplaçons pas silencieusement par consommée. La baisse du ratio décrit une meilleure efficacité selon ce dénominateur ; elle ne permet pas à elle seule de connaître l’évolution du volume total.

Un calcul par requête demanderait d’autres informations : énergie attribuée au travail, site concerné, période et méthode d’allocation. L’eau liée à la production d’électricité ou à la fabrication du matériel peut relever d’un autre périmètre. Il faut décider ce que l’on veut compter puis obtenir les données correspondantes.

La localisation change aussi le sens d’un litre. Une ressource abondante et une ressource sous tension ne posent pas les mêmes contraintes pour le site. L’origine de l’eau, sa qualité et les possibilités de réutilisation comptent. Une moyenne mondiale ne suffit pas à décrire chaque situation locale.

Nous pouvons donc utiliser les séries publiées pour apprendre à lire une méthode et suivre une tendance normalisée. Nous ne les transformons pas en classement universel des architectures ou des requêtes. Le même soin sera nécessaire pour comparer une machine locale à un service partagé : il faut garder les résultats et le temps d’utilisation dans le calcul.

### Sources

- [Amazon — 2025 Sustainability Report](https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/pdfs/reports-docs/2025-amazon-sustainability-report.pdf) — Rapport 2025 publié en 2026 ; pages 14–15, consulté le 3 décembre 2026. WUE déclaré : litres d’eau prélevée par kWh IT ; série 2021–2025 : 0,25 ; 0,19 ; 0,18 ; 0,15 ; 0,12. Moyenne de flotte, pas eau consommée par une requête.

## 08 — Local et partagé : comparer les mêmes résultats sur le même périmètre

Exemple inventé : une machine locale à 60 W pendant 10 min utilise 10 Wh pour un résultat accepté. Un serveur à 1200 W pendant 1 min utilise 20 Wh pour 20 résultats de même qualité, soit 1 Wh chacun sur ce lot.

Ce scénario ne compare aucun produit. Attente, repos, réseau, qualité et autres postes doivent être définis avant une conclusion réelle.

### Narration

Un ordinateur local ne consomme pas zéro parce qu’il est déjà sur le bureau. Un service partagé n’est pas automatiquement plus efficace parce qu’il utilise de grosses machines. Nous devons comparer le travail accepté, le périmètre et la façon dont les périodes d’attente sont attribuées.

Prenons un scénario inventé. Une machine locale utilise soixante watts pendant dix minutes pour obtenir un résultat accepté. Cela fait dix wattheures sur cette durée. Nous supposons que la mesure couvre la machine selon notre frontière, et nous ne lui ajoutons pas un autre périmètre sans le préciser.

Un serveur fictif utilise mille deux cents watts pendant une minute et produit vingt résultats de même qualité dans ce lot. Il consomme vingt wattheures, soit un wattheure par résultat du lot. Sa puissance est beaucoup plus élevée, mais le rapport énergie par résultat est plus faible dans ces hypothèses.

Nous n’avons pas démontré que le cloud gagne toujours. Si le serveur attend longtemps avec peu de demandes, son allocation de repos peut changer le résultat. Si les tâches ne sont pas de même qualité, la comparaison doit être refaite. Les échanges et les autres composants doivent aussi être inclus selon la frontière retenue.

Un petit modèle peut être adapté à une tâche simple et insuffisant pour une autre. Le fait qu’il fonctionne localement ne décide pas du résultat accepté. Inversement, le besoin d’un modèle plus grand doit être vérifié sur les cas utiles plutôt que supposé pour chaque demande. Les évaluations de la 207 servent précisément à ce choix.

L’offload peut rendre un modèle exécutable avec moins de mémoire rapide, mais allonger le temps et ajouter des transferts. Il faut alors mesurer l’énergie du trajet complet. Nous ne déduisons pas une économie d’un simple gain de capacité. Passons maintenant à une comparaison où la qualité et les reprises changent le nombre de résultats réellement obtenus.

### Sources

- [ML.ENERGY — Profiling LLM energy consumption on Macs](https://ml.energy/blog/energy/measurement/profiling-llm-energy-consumption-on-macs/) — Expérience et code du 17 mai 2025 ; méthode relue le 3 décembre 2026. Méthode et outils de mesure Apple Silicon ; domaines CPU/GPU/DRAM à distinguer d’un compteur de prise. Aucun chiffre de cette démo n’est présenté comme un benchmark des modèles actuels.
- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.

## 09 — L’énergie doit suivre les reprises et la qualité

Exemple inventé : 20 Wh pour 10 résultats acceptés donnent 2 Wh par résultat. 30 Wh pour 20 résultats acceptés donnent 1,5 Wh.

Le second lot consomme davantage au total, mais moins par résultat accepté. Tous les essais et contrôles nécessaires doivent être inclus dans le périmètre.

### Narration

Une demande d’agent peut lancer plusieurs appels et plusieurs outils avant de produire un travail utilisable. Mesurer seulement le premier appel oublierait ce qui a été nécessaire pour terminer. Nous conservons donc la trace des reprises et le même niveau d’acceptation que dans l’évaluation.

Nous utilisons le wattheure comme unité d’énergie. Dans notre premier lot inventé, l’énergie consommée vaut vingt et dix résultats sont acceptés. Nous divisons vingt par dix : cela fait deux wattheures pour un résultat accepté. Dans le second lot, l’énergie vaut trente et vingt résultats sont acceptés. Le rapport vaut un virgule cinq. Nous avons donc plus d’énergie consommée au total, mais moins d’énergie par résultat accepté dans ce second lot.

Ces deux lectures sont utiles. Le ratio sert à comparer la ressource nécessaire pour produire le travail accepté. Le total sert à comprendre ce qui a été consommé pendant la période. Nous ne devons ni cacher le total parce que le ratio s’améliore, ni ignorer le travail supplémentaire parce que l’énergie totale augmente.

Le contrôle de qualité reste dans la boucle. Un lot qui accepte des résultats insuffisants paraît artificiellement efficace. Un lot qui refait beaucoup de vérifications utiles peut consommer davantage tout en produisant une meilleure preuve. Les critères et les postes inclus doivent donc accompagner les chiffres.

Les ressources partagées demandent une règle d’attribution. Nous pouvons mesurer un lot entier plutôt qu’une requête isolée si le matériel traite plusieurs tâches en même temps. Le nombre de résultats acceptés et le mélange des tâches doivent alors être relevés pour éviter de créditer un usage de l’énergie consommée pour un autre.

Cette approche permet de choisir des améliorations concrètes : éviter des reprises inutiles, utiliser un modèle adapté, réutiliser un résultat déjà vérifié ou mieux organiser un lot. Mais si l’usage se multiplie ensuite, le total peut remonter. Regardons ce calcul séparément pour ne pas confondre progrès d’efficacité et baisse absolue des ressources.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.

## 10 — Moins par résultat peut accompagner davantage au total

Exemple inventé : 1000 résultats à 1 Wh demandent 1 kWh. Après amélioration, 4000 résultats à 0,5 Wh demandent 2 kWh.

L’efficacité par résultat a doublé, mais l’énergie totale a doublé aussi. Le volume, les reprises et le partage des résultats font partie du pilotage.

### Narration

Un service devenu moins coûteux en énergie par résultat peut être utilisé beaucoup plus. Cet effet de volume doit rester visible. Une bonne efficacité technique ne suffit pas à prévoir la consommation totale de la période suivante.

Nous partons d’un millier de résultats acceptés. Chacun consomme l’énergie d’un watt maintenu pendant une heure : un wattheure. Le lot totalise donc mille wattheures, soit un kilowattheure. Après amélioration, chaque résultat utilise une demi-unité au lieu d’une unité. À volume identique, la consommation de ce poste serait divisée par deux.

Mais supposons que le volume passe à quatre mille résultats. Quatre mille multipliés par zéro virgule cinq donnent deux mille wattheures, soit deux kilowattheures. Nous avons amélioré l’efficacité par résultat tout en doublant le total. Aucune des deux observations n’est contradictoire.

L’équipe peut donc suivre ensemble le nombre de travaux, les ressources et la valeur obtenue. Certaines nouvelles tâches étaient auparavant négligées et peuvent apporter un bénéfice réel. D’autres répètent une analyse déjà disponible ou une recherche qui n’a pas changé. Les distinguer permet de discuter le besoin plutôt que d’imposer un jugement identique à tous les usages.

Le partage des résultats aide à éviter du doublonnage. Un Artefact avec sa question, ses sources et sa date peut servir à plusieurs personnes. Il faut cependant vérifier qu’il répond encore au besoin et qu’il n’est pas périmé. Réutiliser une conclusion ancienne sans ses limites pourrait économiser du calcul tout en produisant une mauvaise décision.

Cette démarche soutient une utilisation raisonnée : choisir le bon travail, produire une information utile et la rendre réutilisable lorsque cela convient. Elle ne permet pas de mesurer à l’avance tout bénéfice indirect. Pour compléter le bilan, nous devons encore distinguer l’énergie des émissions et de l’eau : une baisse d’un poste ne garantit pas automatiquement la baisse de tous les autres.

### Sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.

## 11 — Énergie, émissions et eau ne se remplacent pas

Pour un périmètre opérationnel simple, énergie × facteur d’émission donne une estimation d’émissions. Exemple inventé : 1 kWh à 50 gCO₂e/kWh donne 50 g ; à 500 donne 500 g.

Ces facteurs ne sont attribués à aucun pays ni site. Eau, fabrication et usages locaux demandent leurs propres données ; un seul indicateur ne couvre pas tout.

### Narration

L’énergie est une ressource mesurable, mais elle n’est pas identique aux émissions ou à l’eau. La façon de produire l’électricité et le périmètre de comptabilité changent la relation. Nous devons donc conserver les données nécessaires à chaque question plutôt que faire d’un nombre unique une réponse à toutes les dimensions.

Prenons un kilowattheure et deux facteurs d’émission inventés. Avec cinquante grammes de dioxyde de carbone équivalent par kilowattheure, le produit vaut cinquante grammes. Avec cinq cents grammes par kilowattheure, il vaut cinq cents grammes. Nous n’attribuons ces facteurs à aucun pays ou fournisseur.

Pour une estimation réelle, le facteur doit correspondre au lieu, à la période et à la méthode retenus. Une comptabilité fondée sur le réseau physique et une comptabilité intégrant des contrats d’énergie ne répondent pas exactement à la même question. Le rapport doit nommer la méthode au lieu de mélanger les deux selon le résultat le plus favorable.

L’eau demande aussi ses données locales et sa frontière. Une réduction d’électricité peut aider certains postes sans décrire automatiquement les prélèvements du site ou ceux liés à l’électricité. La fabrication du matériel et sa durée d’utilisation forment encore une autre partie du bilan lorsqu’on veut une analyse de cycle de vie.

Nous pouvons garder un petit tableau de bord : résultat accepté, délai, énergie, eau selon les informations disponibles et émissions selon une méthode explicite. Les cases inconnues restent inconnues. Une note globale demanderait des poids et des choix de valeur ; elle ne sortirait pas toute seule des capteurs.

Cette séparation permet de voir les arbitrages plutôt que de les cacher. Une optimisation peut être retenue parce qu’elle améliore clairement un poste sans dégrader les critères nécessaires, ou demander une étude supplémentaire. Terminons par un protocole concret que l’équipe puisse utiliser sur son pilote et mettre à jour quand les modèles ou le matériel évoluent.

### Sources

- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.
- [Amazon — 2025 Sustainability Report](https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/pdfs/reports-docs/2025-amazon-sustainability-report.pdf) — Rapport 2025 publié en 2026 ; pages 14–15, consulté le 3 décembre 2026. WUE déclaré : litres d’eau prélevée par kWh IT ; série 2021–2025 : 0,25 ; 0,19 ; 0,18 ; 0,15 ; 0,12. Moyenne de flotte, pas eau consommée par une requête.

## 12 — Mesurer un pilote avec une fiche courte et des données traçables

La fiche garde tâche, qualité, matériel, modèle, versions, fenêtre de mesure, capteurs, repos et allocation des ressources partagées.

Elle distingue valeur mesurée, calcul dérivé, estimation et donnée opérateur. Le résultat présente énergie totale et énergie par résultat accepté, avec les inconnues utiles.

### Narration

Un pilote de ressources peut rester simple si ses frontières sont claires. Nous choisissons un ensemble de tâches et leurs critères, puis nous gardons la configuration exacte : modèle, formats, moteur, matériel et versions. Les résultats doivent pouvoir être rapprochés des mesures sans deviner ce qui a été exécuté.

Définissons le début et la fin. Le chargement, le prefill, le decode, les outils et les vérifications peuvent être mesurés séparément ou ensemble selon la question. Notons les reprises et les échecs. Un lot partagé doit garder le nombre et le type de demandes actives pendant l’intervalle.

Définissons ensuite les capteurs. Quelle partie de la machine observent-ils ? À quelle fréquence ? Comment l’énergie est-elle intégrée ? Avons-nous une mesure au repos comparable ? Nous n’allons pas lancer ici une mesure de votre ordinateur pendant qu’il réalise d’autres travaux et la présenter comme l’énergie isolée d’un modèle.

Pour les données de bâtiment et d’opérateur, conservons la période et le périmètre publiés. Si nous utilisons un ratio moyen pour une estimation, nous le signalons. Une valeur calculée à partir d’hypothèses ne devient pas mesurée parce qu’elle possède plusieurs décimales. Les graphiques doivent permettre de voir cette différence.

Le compte rendu présente le total, le nombre de résultats acceptés et le rapport correspondant. Il conserve les critères de qualité, les volumes et les postes encore inconnus. La prochaine amélioration peut alors viser une source précise : reprise, contexte inutile, mauvais placement, attente ou absence de partage d’un résultat déjà vérifié.

Nous avons une méthode pour discuter l’efficacité avec des faits. Elle ne tranche pas tous les choix stratégiques, mais elle donne une base à leur analyse. Les autres branches du parcours approfondissent les réseaux, les protocoles, le marché et les risques. Les mêmes exigences restent utiles : une question claire, des unités cohérentes et une conclusion qui correspond aux données réellement disponibles.

### Sources

- [ML.ENERGY — Profiling LLM energy consumption on Macs](https://ml.energy/blog/energy/measurement/profiling-llm-energy-consumption-on-macs/) — Expérience et code du 17 mai 2025 ; méthode relue le 3 décembre 2026. Méthode et outils de mesure Apple Silicon ; domaines CPU/GPU/DRAM à distinguer d’un compteur de prise. Aucun chiffre de cette démo n’est présenté comme un benchmark des modèles actuels.
- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.

## Exercices facultatifs

### Une puissance constante de 150 W pendant 4 minutes correspond à quelle énergie ?

10 Wh.

150×4/60 = 10 Wh.

### Consommations inventées : 2,2,2,2 et 12 Wh. Quel total faut-il conserver ?

20 Wh.

2+2+2+2+12 = 20 Wh.

### Une valeur par requête inclut déjà les postes de bâtiment. Faut-il lui appliquer encore le PUE pour les ajouter ?

Non ; cela compterait de nouveau un poste déjà inclus.

Il faut garder la frontière déjà utilisée.

### 500 résultats à 2 Wh deviennent 2000 résultats à 1 Wh. Que conclure ?

Le ratio est divisé par deux, mais le total passe de 1 à 2 kWh.

500×2=1000 Wh ; 2000×1=2000 Wh.

## Glossaire

- **Watt (W)** : Unité de puissance : un joule par seconde.
- **Wattheure (Wh)** : Unité d’énergie : un watt pendant une heure, soit 3600 joules.
- **PUE** : Power Usage Effectiveness : énergie totale du site divisée par énergie informatique, sur un périmètre défini.
- **WUE** : Water Use Effectiveness : indicateur d’eau par énergie ; sa définition exacte doit être lue chez l’opérateur.
- **IT** : Information Technology : équipements informatiques, dans la définition du ratio de site.
- **Périmètre de mesure** : Composants et opérations que la valeur englobe, avec leur période.
- **Énergie incrémentale** : Supplément par rapport à une référence, comme un repos mesuré ; distinct du total pendant l’intervalle.
- **CO₂e** : Dioxyde de carbone équivalent : unité qui exprime les gaz à effet de serre selon la méthode de conversion retenue.

## Registre des sources

- [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Article du 9 janvier 2026 ; consulté le 3 décembre 2026. Tâches, essais, critères et résultats ; nos exemples restent indépendants des outils Anthropic.
- [NVIDIA — NVML](https://docs.nvidia.com/deploy/nvml-api/latest/index.html) — Documentation consultée le 3 décembre 2026. Mesures de puissance et d’énergie disponibles selon le matériel ; ce périmètre ne décrit pas tout le centre de données.
- [Google — Data center efficiency](https://datacenters.google/efficiency/) — Documentation consultée le 3 décembre 2026. PUE annuel mondial 2025 déclaré à 1,09 ; moyenne de flotte, pas mesure d’une requête.
- [Google — Measuring the environmental impact of delivering AI at Google Scale](https://services.google.com/fh/files/misc/measuring_the_environmental_impact_of_delivering_ai_at_google_scale.pdf) — Article du 21 août 2025 ; tables pages 6–7, consulté le 3 décembre 2026. Mesure et estimation fournisseur sur le prompt texte médian Gemini Apps de mai 2025 : 0,24 Wh en périmètre complet ; comparaison 0,10 Wh sur périmètre/échantillon plus étroits. Ne pas convertir la médiane en moyenne ni généraliser à toutes les requêtes.
- [Amazon — 2025 Sustainability Report](https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/pdfs/reports-docs/2025-amazon-sustainability-report.pdf) — Rapport 2025 publié en 2026 ; pages 14–15, consulté le 3 décembre 2026. WUE déclaré : litres d’eau prélevée par kWh IT ; série 2021–2025 : 0,25 ; 0,19 ; 0,18 ; 0,15 ; 0,12. Moyenne de flotte, pas eau consommée par une requête.
- [ML.ENERGY — Profiling LLM energy consumption on Macs](https://ml.energy/blog/energy/measurement/profiling-llm-energy-consumption-on-macs/) — Expérience et code du 17 mai 2025 ; méthode relue le 3 décembre 2026. Méthode et outils de mesure Apple Silicon ; domaines CPU/GPU/DRAM à distinguer d’un compteur de prise. Aucun chiffre de cette démo n’est présenté comme un benchmark des modèles actuels.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
