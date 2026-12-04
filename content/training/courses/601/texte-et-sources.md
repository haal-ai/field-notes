# 601 — Risques de marché : prix, contrats et dépendances

Un prix, une version ou une capacité peut changer après l’achat. Suivons une équipe qui prépare des réponses concrètes sans renoncer aux services qui lui sont utiles.

## Objectif

Identifier les changements commerciaux qui peuvent modifier une décision et préparer des réponses proportionnées.

Mise en ligne : 2026-12-04. Les sources conservent leurs dates de consultation et leur périmètre.

## 01 — Quand une bonne décision devient moins bonne

Cas fictif : **20 utilisateurs, 200 tâches acceptées/semaine**, deux activités prioritaires. Un changement commercial déclenche une décision, pas une peur générale.

### Narration

Notre entreprise a choisi un portefeuille d’agents et de services d’inférence. Les tâches fonctionnent, le budget initial paraît acceptable et l’équipe commence à changer sa façon de travailler. Trois mois plus tard, une règle de facturation évolue, une version de modèle disparaît et un projet demande davantage de capacité. Le service n’est pas devenu mauvais ; les conditions de la décision ont changé.

La question de cette formation est de savoir quels changements peuvent remettre ce choix en cause, et comment préparer une réponse proportionnée. Nous ne recherchons pas un fournisseur sans aucun risque. Nous voulons éviter qu’une décision commerciale ou un calendrier externe impose un arrêt imprévu du travail. Le parcours technique et les offres du marché sont déjà connus ; nous les utilisons maintenant pour décider.

Gardons un cas fictif : vingt utilisateurs réalisent deux cents tâches acceptées par semaine. Leur direction a retenu un plafond mensuel et veut préserver deux activités prioritaires, la maintenance corrective et l’analyse des incidents. Les autres travaux peuvent attendre ou utiliser un chemin moins rapide. Ce classement permet de parler de continuité sans exiger que tout fonctionne à pleine capacité en toute circonstance.

Nous suivrons quatre événements : une facture qui augmente, un modèle retiré, une capacité qui manque et un engagement difficile à quitter. Pour chacun, nous chercherons le déclencheur, la conséquence sur le travail et la réponse préparée. Les chiffres de notre entreprise sont inventés ; les exemples de changements de services proviennent de publications datées.

À la fin, l’équipe doit tenir un registre court, avec un responsable et un signal de révision par risque. Le registre ne sert pas à recopier tous les dangers possibles. Il indique quand continuer, quand adapter et quand activer une solution déjà qualifiée. Cette discipline rend l’adoption plus solide tout en conservant les bénéfices des offres qui fonctionnent.

### Sources

- [Copilot : facturation du 1er juin 2026](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/) — Source consultée le 2026-12-04. Crédits à l’usage, budgets utilisateur et minutes Actions pour la revue.
- [Claude Platform : notes de version](https://platform.claude.com/docs/en/release-notes/overview) — Source consultée le 2026-12-04. Retraits du 30 novembre et dates de migration selon la plateforme.

## 02 — Le prix affiché ne décrit pas toute la facture

Copilot facture à l’usage depuis le **1er juin 2026**, avec minutes Actions pour la revue en plus des crédits. Exemple de variation : **100 × 1,30 × 0,70 = 91**.

**Cas complémentaire — Une moyenne par utilisateur peut masquer le risque budgétaire**

Revenons aux vingt utilisateurs du cas fictif. Ils terminent ensemble deux cents tâches dans la semaine. Une moyenne de dix tâches par personne semble facile à budgéter. Mais supposons que deux utilisateurs réalisent quatre-vingts tâches chacun. Les dix-huit autres se partagent les quarante restantes, sans dépasser cinq tâches chacun. La moyenne décrit correctement le total et très mal les usages individuels.

### Narration

Un service peut conserver son tarif unitaire et coûter davantage. Le nombre d’appels, la longueur du contexte, les sorties, les recherches, les outils et les machines cloud entrent aussi dans la facture. Pour un agent, ces volumes dépendent du parcours de travail. Une tâche plus complexe peut produire de nombreux échanges avant le résultat visible par l’utilisateur.

GitHub fournit un exemple concret de changement de modèle commercial. Son annonce du premier juin deux mille vingt-six active la facturation à l’usage pour les plans Copilot. Elle précise aussi que la revue de code consomme des minutes GitHub Actions en plus des crédits IA, et présente des budgets par utilisateur. Un achat compris comme simple nombre de sièges doit donc être relu avec ses usages effectifs.

Notre équipe ne déduit pas de cette annonce un nombre d’utilisateurs perdus ou une marge financière du produit. Le point décisionnel est plus direct : les utilisateurs très intensifs et les utilisateurs occasionnels n’exposent pas le même budget. Les traiter avec une moyenne unique peut masquer la charge qui crée de la valeur et celle qui doit être réglée ou limitée.

Prenons une tâche fictive qui consomme cent unités facturables. Une évolution du contexte porte ce volume à cent trente. Le prix unitaire baisse ensuite de trente pour cent. Le coût devient quatre-vingt-onze pour cent du coût initial, puisque un virgule trois multiplié par zéro virgule sept vaut zéro virgule quatre-vingt-onze. La baisse de prix annoncée et l’économie obtenue ne sont donc pas le même pourcentage.

Revenons aux vingt utilisateurs du cas fictif. Ils terminent ensemble deux cents tâches dans la semaine. Une moyenne de dix tâches par personne semble facile à budgéter. Mais supposons que deux utilisateurs réalisent quatre-vingts tâches chacun. Les dix-huit autres se partagent les quarante restantes, sans dépasser cinq tâches chacun. La moyenne décrit correctement le total et très mal les usages individuels.

Si l’on applique brutalement un plafond uniforme de dix tâches, les deux utilisateurs intensifs perdent ensemble cent quarante tâches possibles. Les autres ne récupèrent pas forcément ce travail. Sous ces hypothèses, le service ne permet plus que soixante tâches au lieu de deux cents. Ce calcul ne prédit pas un effet réel de facturation ; il montre ce qu’une règle uniforme peut retirer au travail lorsqu’elle ignore sa distribution.

Le nombre de tâches ne mesure pas non plus leur valeur. Les deux personnes peuvent automatiser un travail utile à toute une équipe, ou répéter inutilement une opération mal configurée. Le responsable doit distinguer ces deux situations avant de décider. Une consommation élevée mérite une explication, pas une récompense ou une sanction automatique.

L’entreprise peut attribuer un budget par activité prioritaire, avec un responsable et des limites connues. Elle garde une capacité courante pour les autres utilisateurs et un mécanisme explicite de révision. Les tâches longues sont examinées avec leur résultat accepté et leur temps humain évité. Une hausse de budget peut être justifiée par davantage de travail utile ; elle ne doit pas devenir une permission de consommer sans limite.

Cette répartition se compare aussi aux conditions du fournisseur. Un plafond par utilisateur, un plafond d’organisation et une capacité réservée ne réagissent pas de la même façon à cette concentration. Le devis et les outils de suivi doivent permettre de comprendre le comportement attendu, y compris au moment où une limite est atteinte.

Le risque commercial se formule alors clairement : une règle de prix ou de quota peut toucher surtout les personnes qui ont le plus transformé leur travail. La réponse utile est de connaître cette distribution, d’expliquer les priorités et de prévoir un chemin adapté. Elle conserve les bénéfices de l’adoption au lieu de revenir à une allocation uniforme simplement parce qu’elle est plus facile à présenter.

La réponse de l’équipe est de conserver quelques parcours de référence. Elle observe leurs volumes, le coût total et le résultat accepté avant et après un changement. Les limites budgétaires protègent le plafond, tandis que le routage et la suppression du travail inutile protègent l’usage. Bloquer tous les utilisateurs dès qu’une moyenne augmente serait une réponse trop grossière.

### Sources

- [Copilot : facturation du 1er juin 2026](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/) — Source consultée le 2026-12-04. Crédits à l’usage, budgets utilisateur et minutes Actions pour la revue.

## 03 — Cache, reprise et tokenizer changent l’unité économique

Rapprocher facture et dossier accepté. Seuil de révision proposé : **+20 % pendant deux semaines comparables**, règle interne fictive.

### Narration

Le coût dépend aussi de la façon dont le service compte et réutilise le travail. Deux modèles peuvent découper différemment le même document. Une mise à jour peut changer les outils appelés ou la fréquence des reprises. Le même nombre de mots, la même consigne et le même tarif d’entrée ne garantissent pas la même facture.

Prenons une hypothèse simple, sans tarif fournisseur. Un dossier contient un contexte commun de dix mille tokens et une demande de mille tokens. Sans réutilisation, dix appels transmettent cent dix mille tokens d’entrée. Si le service réutilise le contexte selon ses propres règles, une partie peut être facturée autrement. Il faut connaître la durée du cache, ses conditions et ce qui compte réellement sur la facture.

Nous ne comptons pas deux fois un même bénéfice. Un meilleur cache peut réduire le prix d’entrée sans réduire autant les sorties, les outils ou la revue humaine. Une tâche ratée puis recommencée peut annuler une partie de l’économie. L’équipe garde donc le coût par dossier achevé, avec les échecs et les reprises, et non le seul coût d’un appel qui a réussi.

Cette variabilité n’est pas une preuve de manipulation de la part de tous les fournisseurs. Elle montre que l’unité commerciale peut s’éloigner de l’unité de travail de l’entreprise. La bonne protection consiste à pouvoir rapprocher les deux. Les identifiants de tâche et les relevés de consommation permettent d’expliquer une hausse et de demander une clarification utile.

Le signal de révision est choisi avant le changement. Dans notre cas fictif, l’équipe réexamine un parcours si le coût médian par tâche acceptée augmente de vingt pour cent pendant deux semaines comparables. Ce seuil est une règle interne proposée, pas une norme. Il déclenche une analyse : plus de travail accompli, changement de modèle, perte de cache ou appels inutiles ? La réponse dépend de la cause.

### Sources

- [Copilot : facturation du 1er juin 2026](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/) — Source consultée le 2026-12-04. Crédits à l’usage, budgets utilisateur et minutes Actions pour la revue.

## 04 — Un retrait de modèle peut devenir un arrêt de service

La Claude API a retiré **Sonnet 4.5 le 30 novembre** ; Opus 4.8 reste proposé mais perd fast. Vérifier les dates de chaque plateforme.

### Narration

La dépendance ne concerne pas seulement les prix. Un fournisseur peut retirer une version, une option ou un mode d’exécution. Le trente novembre deux mille vingt-six, les notes Claude indiquent le retrait de Sonnet quatre point cinq sur la Claude API : les appels à cette version renvoient désormais une erreur. La même publication retire le mode fast d’Opus quatre point huit tout en maintenant ce modèle disponible.

Ces deux changements n’ont pas la même réponse. Dans un cas, l’équipe doit choisir un autre modèle. Dans l’autre, elle peut retirer une option ou migrer vers une combinaison qui la prend en charge. La documentation précise que les calendriers varient selon les plateformes. Déployer le même nom de famille chez plusieurs clouds ne dispense donc pas de suivre leurs conditions propres.

Notre entreprise conserve un inventaire de versions utilisées par ses parcours critiques. Elle distingue une version épinglée d’un alias qui suit les mises à jour. L’épinglage aide à reproduire un résultat tant que la version reste proposée. Il ne garantit pas sa disponibilité éternelle. Le service conserve aussi une date et un responsable pour chaque migration annoncée.

Le test de migration porte sur les tâches réellement importantes. Une nouvelle version peut améliorer la qualité générale tout en changeant une sortie structurée ou l’usage d’un outil. L’équipe rejoue les dossiers de référence, compare les erreurs et les coûts, puis autorise le passage. Il n’est pas nécessaire d’attendre la dernière semaine pour découvrir que les rapports ne sont plus acceptés par le processus suivant.

L’objectif est une fenêtre de décision utilisable. Notre équipe veut pouvoir rester temporairement sur l’ancien chemin lorsque c’est possible, qualifier le nouveau et revenir en arrière tant que le contrat le permet. Si ce retour n’est pas possible, elle prépare une autre capacité de service. Le risque commercial devient alors une tâche de migration financée et datée, plutôt qu’une surprise.

### Sources

- [Claude Platform : notes de version](https://platform.claude.com/docs/en/release-notes/overview) — Source consultée le 2026-12-04. Retraits du 30 novembre et dates de migration selon la plateforme.

## 05 — Un quota n’est pas toute la capacité dont on a besoin

Un quota, une capacité et un délai garanti sont différents. Le service réduit répond d’abord aux usages prioritaires.

### Narration

Une équipe peut avoir un contrat actif et manquer de service au moment utile. Les limites de requêtes, de tokens, de concurrence ou les capacités partagées interviennent selon l’offre. La documentation Google distingue plusieurs mécanismes et explique, par exemple, que les travaux batch Gemini peuvent attendre lorsque le pool partagé est saturé. Un accès autorisé n’équivaut donc pas à un délai garanti pour chaque charge.

Notre cas fictif a besoin de vingt tâches urgentes en une heure. Un plafond journalier peut sembler suffisant tout en étant incompatible avec cette concentration. À l’inverse, une capacité réservée très élevée peut rester inutilisée la plupart du temps. L’équipe donne au fournisseur une distribution de demande et un délai d’acceptation, pas uniquement un volume annuel de tokens.

Elle teste ensuite un pic réaliste, sans chercher à saturer un service partagé au-delà du périmètre autorisé. Les résultats distinguent refus de quota, attente, échec de génération et mauvaise qualité. Chaque cause demande une réponse différente : modifier le débit, réserver de la capacité, reprendre la requête correctement ou changer le chemin de traitement.

Le repli garde la hiérarchie des usages. Les tâches urgentes passent sur la capacité qualifiée ; les analyses qui peuvent attendre sont différées. Une alternative moins rapide peut suffire pendant un incident si le métier l’a accepté. Promettre une reprise complète sans avoir réservé ni testé les moyens nécessaires serait plus risqué que d’annoncer honnêtement un service réduit.

Les clauses de disponibilité se lisent avec leur périmètre. Un crédit de service peut compenser une partie de la facture sans réparer le retard subi par un projet. Le responsable métier définit donc sa tolérance et l’équipe d’exploitation vérifie un chemin concret. Un bon contrat aide, mais la continuité dépend aussi de l’architecture, des actifs conservés et de la capacité réellement disponible ailleurs.

### Sources

- [Google : quotas et limites](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas) — Source consultée le 2026-12-04. Différences de limites et de capacité selon modèle et service.
- [Scaleway : conditions Serverless et dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Conditions du produit, SLA et ressources facturées ; résumé non juridique.

## 06 — Un engagement réduit parfois le prix et augmente le risque

Engagement inventé : **7 000 € / 10 000 unités** vaut 0,70 € si tout est utilisé, 1,40 € si la moitié expire.

### Narration

Notre entreprise reçoit une offre avec une remise contre un engagement annuel. Le tarif paraît meilleur que l’usage sans engagement. La question utile est de savoir quel volume elle peut réellement consommer dans les conditions proposées. Les crédits expirent-ils ? Portent-ils sur plusieurs modèles ? Peuvent-ils suivre un changement de région ou d’offre ? Le contrat doit répondre à ces questions.

Un calcul fictif suffit à montrer le mécanisme. L’usage libre coûte un euro par unité. Une réservation coûte sept mille euros pour dix mille unités sur une période. Si l’équipe utilise les dix mille, elle paie soixante-dix centimes par unité. Si elle n’en utilise que cinq mille et perd le reste, le coût effectif devient un euro quarante. La remise affichée n’est donc pas l’économie certaine.

L’entreprise doit aussi éviter de réserver une charge qui disparaîtra lorsqu’un processus sera amélioré. Un meilleur partage des résultats, un modèle plus compact ou un outil déterministe peuvent réduire les appels. C’est une bonne nouvelle opérationnelle, mais elle peut laisser une réservation inutilisée. Le contrat se compare donc à plusieurs scénarios de volume, pas uniquement au scénario le plus élevé.

La concentration peut aussi déplacer le pouvoir de décision. Un crédit global simplifie les achats mais rend moins visible le coût de chaque service et peut décourager une alternative meilleure. Notre équipe distingue ce qui est déjà engagé de ce que coûterait le prochain volume supplémentaire. Elle évite de qualifier un produit d’économique seulement parce qu’il consomme un budget déjà payé.

La réponse n’est pas de refuser tout engagement. Une charge stable et un support nécessaire peuvent justifier une réservation. L’équipe commence avec le volume qu’elle sait expliquer, garde de la marge pour les pointes et prévoit une date de réexamen avant le renouvellement. Elle traite l’engagement comme un choix de capacité, avec un responsable et une sortie lisible.

### Sources

- [Scaleway : conditions Serverless et dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Conditions du produit, SLA et ressources facturées ; résumé non juridique.
- [Commission européenne : Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act) — Source consultée le 2026-12-04. Cadre de changement de fournisseur ; ne prouve pas l’équivalence d’applications.

## 07 — Plusieurs contrats peuvent cacher le même point de rupture

Deux canaux du même modèle peuvent partager un point de rupture. Diversifier en fonction de l’événement que l’on veut couvrir.

### Narration

L’entreprise achète le même modèle par deux canaux. Elle a amélioré certaines dimensions de continuité : facturation, accès cloud ou incident d’un point d’entrée. Mais elle peut rester dépendante du même laboratoire, des mêmes poids fermés ou d’une même décision de retrait. Compter les factures ne suffit pas à compter les alternatives indépendantes.

Nous dessinons un arbre de dépendance. Chaque chemin est relié au modèle, à l’opérateur, à la région et aux fonctions spécifiques utilisées. Deux branches peuvent rejoindre un même fournisseur plus loin dans la chaîne. Le but n’est pas de tout rendre distinct : il est de savoir quel événement les affecterait ensemble et quel travail resterait possible.

Prenons trois chemins fictifs. A et B utilisent le même modèle propriétaire chez deux opérateurs. C utilise un modèle ouvert qualifié chez un autre hébergeur. Un incident régional peut laisser B et C disponibles. Un retrait décidé pour le modèle peut affecter A et B. Une erreur commune dans les données de l’entreprise peut atteindre les trois. La diversité répond à des causes précises, pas à tout risque en général.

Le maintien d’une alternative a aussi un coût. Les comptes doivent rester utilisables, les tâches de référence doivent passer et les personnes doivent savoir démarrer. Une option jamais exercée peut échouer précisément le jour où elle devient nécessaire. L’entreprise choisit donc quelques usages prioritaires pour entretenir une capacité de reprise réelle.

Cette carte complète les protocoles étudiés précédemment. Une interface portable réduit le travail de remplacement ; elle ne crée pas une capacité libre chez le second fournisseur. Les droits, les modèles et les ressources doivent suivre. L’équipe peut ainsi négocier et tester les éléments qui manquent, au lieu de déclarer son indépendance sur la seule présence de deux noms dans son catalogue.

### Sources

- [Claude Platform : notes de version](https://platform.claude.com/docs/en/release-notes/overview) — Source consultée le 2026-12-04. Retraits du 30 novembre et dates de migration selon la plateforme.
- [Google : quotas et limites](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas) — Source consultée le 2026-12-04. Différences de limites et de capacité selon modèle et service.
- [Commission européenne : Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act) — Source consultée le 2026-12-04. Cadre de changement de fournisseur ; ne prouve pas l’équivalence d’applications.

## 08 — Les conditions sur les données peuvent aussi évoluer

Les conditions évoluent : EFS est annoncé en beta le 23 novembre pour des organisations éligibles. Examiner le service exact et toute la chaîne de données.

### Narration

Notre entreprise utilise des documents internes. Son choix initial dépend d’une région, d’une durée de conservation et de règles d’accès précises. Une évolution du service peut modifier cette combinaison, même lorsque le modèle porte le même nom. L’équipe conserve donc la description contractuelle de son propre chemin, et pas seulement une capture d’une page générale de confidentialité.

La situation n’est pas uniformément fermée ou uniformément ouverte. Les notes Claude du vingt-trois novembre deux mille vingt-six annoncent Enterprise Frontier Safeguards en beta pour des organisations éligibles. Elles décrivent une absence de conservation des prompts et réponses par Anthropic et des copies chiffrées de sécurité placées dans le compte cloud du client. Ce chemin dépend de conditions et d’une configuration ; il ne s’applique pas automatiquement à toute offre Claude.

La conséquence stratégique est de réviser les objections lorsque l’offre change. Une contrainte de conservation identifiée en septembre peut être partiellement levée pour un déploiement précis en décembre. Cela ne supprime pas les autres dépendances : facturation, identité, capacité, modèle et exploitation du stockage restent à examiner. La décision suit le service réellement proposé, avec ses conditions, plutôt qu’une opinion figée sur le fournisseur.

Notre équipe prépare trois questions avant tout élargissement : quelles données sont envoyées, où subsistent-elles et qui peut y accéder ? Les métadonnées, les traces d’outils et les documents conservés dans la surface peuvent relever de règles différentes de celles des seuls prompts. La revue de l’offre doit donc couvrir la chaîne utile au travail, pas seulement l’API du modèle.

Le signal de révision est une modification de contrat, de sous-traitant, de région ou de fonction utilisée. La réponse peut être une nouvelle configuration, une restriction de données ou un autre chemin. Elle n’est pas automatiquement l’arrêt de toute l’IA. L’entreprise conserve ainsi les usages utiles tout en vérifiant que la décision reste compatible avec ses obligations et ses engagements.

### Sources

- [Claude Platform : notes de version](https://platform.claude.com/docs/en/release-notes/overview) — Source consultée le 2026-12-04. Retraits du 30 novembre et dates de migration selon la plateforme.

## 09 — Prioriser sans inventer des probabilités

Prioriser impact, temps de réaction et réponse effectivement préparée. Aucun score probabiliste n’est inventé.

### Narration

Le registre peut maintenant devenir trop long. Notre équipe a identifié prix, disponibilité, versions, engagements et conditions de données. Elle doit décider où investir son temps. Le critère principal est la conséquence sur le métier, puis le délai dont elle dispose pour réagir. Une petite variation quotidienne et un retrait qui empêche une opération critique ne méritent pas le même effort.

Prenons deux cas fictifs. Le premier augmente de dix pour cent le coût d’une synthèse hebdomadaire peu chère. Le second laisse quarante-huit heures pour remplacer une fonction indispensable aux corrections urgentes. Sans connaître une probabilité statistique, l’équipe peut déjà donner la priorité au second : l’impact potentiel est plus fort et la fenêtre de réaction est courte. Elle documente ce raisonnement au lieu de fabriquer une note très précise.

Elle ajoute ensuite la qualité de sa réponse préparée. Un risque important avec un repli exercé peut être mieux maîtrisé qu’un risque moyen dont personne ne connaît le responsable. Le registre conserve donc la dernière date du test et le résultat obtenu. Un exercice ancien peut perdre sa valeur après un changement de modèle, d’outil ou de droits d’accès.

La décision est revue lorsque les faits changent. Une nouvelle capacité européenne peut rendre le repli plus facile. Un contrat plus clair peut réduire une incertitude. Une fonction cloud devenue centrale peut au contraire renforcer une dépendance. Le registre doit montrer ces déplacements, avec les preuves utiles, pour financer les prochaines actions plutôt que répéter les mêmes inquiétudes.

### Sources

- [Claude Platform : notes de version](https://platform.claude.com/docs/en/release-notes/overview) — Source consultée le 2026-12-04. Retraits du 30 novembre et dates de migration selon la plateforme.
- [Google : quotas et limites](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas) — Source consultée le 2026-12-04. Différences de limites et de capacité selon modèle et service.
- [Commission européenne : Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act) — Source consultée le 2026-12-04. Cadre de changement de fournisseur ; ne prouve pas l’équivalence d’applications.

## 10 — Les droits de sortie aident, l’exercice prouve le chemin

Le Data Act contribue au cadre de sortie ; l’exercice montre la capacité réelle de reprise. Aucune équivalence fonctionnelle n’est présumée.

### Narration

Le cadre européen Data Act vise notamment à faciliter le changement de fournisseur de services de traitement de données. La Commission le présente comme applicable depuis septembre deux mille vingt-cinq. C’est un élément à prendre en compte dans les contrats concernés, avec les équipes compétentes. Ce cadre ne garantit pas que deux applications agentiques possèdent les mêmes fonctions ni qu’un modèle fermé soit exportable.

Notre entreprise décrit donc séparément ce qu’elle peut récupérer : fichiers, résultats, consignes, configurations, journaux utiles et références des tâches. Certaines données sont simples à copier ; d’autres dépendent d’identifiants ou d’un état propre au service. Le devis de sortie précise les formats, le délai et l’assistance, au lieu de promettre seulement un bouton d’export.

L’exercice de reprise suit deux activités prioritaires. Une autre équipe doit retrouver les fichiers nécessaires et terminer les tâches sur le chemin alternatif. Elle note les informations manquantes, le travail de reconstruction et le délai. Un export réussi sans possibilité de reprendre la tâche ne satisfait pas encore le besoin de continuité.

La décision reste proportionnée. Si une panne d’un jour entraîne seulement le report d’une synthèse hebdomadaire, une procédure manuelle peut suffire. Si le service participe à une opération client à délai contraint, il faut une réponse plus forte. Les mêmes exigences de repli ne sont pas imposées à tous les usages sous prétexte qu’ils utilisent tous de l’IA.

Notre registre final relie ainsi événement, signal, conséquence et action. Une hausse de coût déclenche l’analyse du parcours. Un retrait annoncé déclenche une migration. Une capacité insuffisante déclenche un mode réduit préparé. Un changement de conditions déclenche la revue de l’offre et des alternatives. Avant le renouvellement, le responsable rassemble le contrat actuel, les dates de retrait, les résultats des parcours de référence et le dernier exercice de repli.

Ce sont les pièces concrètes sur lesquelles il peut décider. La formation suivante examine les risques d’exploitation et de sécurité ; celle-ci a rendu les décisions commerciales révisables.

### Sources

- [Commission européenne : Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act) — Source consultée le 2026-12-04. Cadre de changement de fournisseur ; ne prouve pas l’équivalence d’applications.
- [Claude Platform : notes de version](https://platform.claude.com/docs/en/release-notes/overview) — Source consultée le 2026-12-04. Retraits du 30 novembre et dates de migration selon la plateforme.
- [Google : quotas et limites](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas) — Source consultée le 2026-12-04. Différences de limites et de capacité selon modèle et service.

## Exercices facultatifs

### Le volume augmente de 20 % et le prix baisse de 25 %. Quel coût relatif à travail équivalent ?

90 % du coût initial.

1,20 × 0,75 = 0,90. Vérifier aussi la qualité et la reprise.

### Un modèle critique doit être retiré dans six semaines. Quelle action est la plus utile ?

Qualifier et planifier maintenant un parcours de remplacement.

La migration doit conserver qualité, outils, coût et continuité.

### Un forfait fictif coûte 6 000 € pour 10 000 unités ; seules 4 000 sont utilisées. Quel coût par unité utilisée ?

1,50 €.

Les unités inutilisées restent dans la charge de l’engagement.

### Quel résultat démontre le mieux un repli pour une activité prioritaire ?

Une autre équipe termine la tâche sur le chemin alternatif dans le délai accepté.

C’est le travail repris, avec ses conditions, qui répond au besoin.

## Glossaire

- **Risque commun** : Événement susceptible d’affecter plusieurs chemins qui partagent une dépendance.
- **Signal de révision** : Fait ou seuil défini à l’avance qui déclenche un nouvel examen de la décision.

## Registre des sources

- [Copilot : facturation du 1er juin 2026](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/) — Source consultée le 2026-12-04. Crédits à l’usage, budgets utilisateur et minutes Actions pour la revue.
- [Claude Platform : notes de version](https://platform.claude.com/docs/en/release-notes/overview) — Source consultée le 2026-12-04. Retraits du 30 novembre et dates de migration selon la plateforme.
- [Google : quotas et limites](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas) — Source consultée le 2026-12-04. Différences de limites et de capacité selon modèle et service.
- [Commission européenne : Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act) — Source consultée le 2026-12-04. Cadre de changement de fournisseur ; ne prouve pas l’équivalence d’applications.
- [Scaleway : conditions Serverless et dédié](https://www.scaleway.com/en/docs/generative-apis/faq/) — Source consultée le 2026-12-04. Conditions du produit, SLA et ressources facturées ; résumé non juridique.

## Narration et version

Narration de synthèse en français. Lecture par défaut à 1×. Les schémas suivent les mots enregistrés ; vous pouvez aussi les parcourir manuellement.

Les exemples inventés sont signalés. Les mesures précisent le matériel, le périmètre et leurs limites.
