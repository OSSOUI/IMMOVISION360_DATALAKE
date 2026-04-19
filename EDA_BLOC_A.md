1. Q1 — Concentration de l'offre entre les mains de quelques hôtes
Hypothèse mère : Machine à Cash


Question :	L'offre locative dans l'Élysée est-elle contrôlée par un petit nombre de « multi-propriétaires » 
ou bien répartie entre de nombreux hôtes individuels ?
Hypothèse testable :	Si 5 % des hôtes concentrent plus de 50 % des annonces, alors l'offre est
 industrialisée et non « partagée ».
Variable(s)	: calculated_host_listings_count (quantitative, proxy de la concentration)
Visualisation :	Histogramme de la distribution du nombre d'annonces par hôte (axe X : nombre d'annonces, axe Y : fréquence). 
Éventuellement complété par une courbe de fréquences cumulées (courbe de Lorenz simplifiée) pour lire directement 
le pourcentage d'hôtes qui détiennent X % des annonces.
Filtres / regroupements	Exclure les valeurs à −1 (non disponible). Éventuellement séparer par room_type_code pour voir si la concentration est plus forte sur les logements entiers.

Pourquoi ce choix ?

La Maire parle de « 5 % des propriétaires qui contrôlent 60 % des revenus ». On n'a pas directement les revenus dans la table, mais 
calculated_host_listings_count est 
le proxy le plus direct de l'emprise d'un acteur sur le marché : un hôte qui possède 30 annonces n'est pas un particulier qui « partage » son logement. 
L'histogramme permet de voir immédiatement si la distribution est concentrée (longue traîne à droite = quelques gros acteurs) ou homogène.

Limites :

Cette variable compte les annonces, pas les revenus réels ni les nuitées vendues. Un hôte avec 20 annonces vides n'a pas le même impact 
qu'un hôte avec 20 annonces complètes. Il faudrait croiser avec les revenus ou le taux d'occupation (non disponibles dans la table).
Le comptage est celui d'Airbnb à un instant T ; un hôte peut gérer des biens sous plusieurs comptes (multi-comptes), ce qui sous-estimerait 
la concentration réelle.



2. Q2 — Les biens les plus disponibles sont-ils les plus « industrialisés » visuellement ?
Hypothèse mère : Standardisation × Machine à Cash


Question :	Les logements disponibles presque toute l'année (proche de 365 jours) présentent-ils un score de standardisation visuelle plus élevé que les logements peu disponibles ?
Hypothèse testable	: Les logements à forte disponibilité (> 300 j/an) auront un standardization_score de 1 (industrialisé) dans une proportion significativement plus élevée que les 
logements à faible disponibilité (< 90 j/an).
Variable(s)	: availability_365 (quantitative, proxy d'un usage locatif quasi-professionnel) × standardization_score (ordinale/trichotomique, proxy de l'aspect « catalogue »)
Visualisation	: Boîtes à moustaches (boxplots) de availability_365 pour chaque modalité de standardization_score (0 et 1). Ou bien : découper availability_365 en 3 classes 
(faible 0–120, moyen 121–240, fort 241–365) et tracer un diagramme en barres empilées montrant la proportion de scores 0 vs 1 dans chaque classe.
Filtres / regroupements	Exclure les lignes où standardization_score = −1 (non disponible), car elles ne portent pas d'information sur la standardisation. Documenter le nombre de lignes exclues.

Pourquoi ce choix ?

Si un appartement est disponible 350 jours par an, il est très improbable qu'il soit la résidence principale de quelqu'un — c'est un bien purement locatif. 
Si en plus il « ressemble à un catalogue Ikea » (score = 1), on tient la combinaison que la Maire décrit : un logement transformé en « produit financier ». 
Ce croisement relie directement l'hypothèse économique (disponibilité = usage professionnel) à l'hypothèse visuelle (standardisation = perte d'identité).

Limites :

availability_365 mesure les jours proposés à la réservation, pas les jours réellement loués. Un bien peut être ouvert 365 jours et ne recevoir personne.
Le standardization_score est issu d'une IA (gemini-2.5-flash) dont la fiabilité n'est pas évaluée formellement ici. En production, il faudrait valider 
ce score sur un échantillon annoté manuellement.

3. Q3 — Le lien social se dégrade-t-il quand l'hôte est un professionnel ?
Hypothèse mère : Déshumanisation

Élément	Détail
Question :	Les hôtes qui gèrent de nombreuses annonces (profil « agence ») produisent-ils une expérience plus « hôtelisée » (boîte à clés, absence de contact) que les hôtes individuels ?
Hypothèse testable :	Les annonces dont calculated_host_listings_count est élevé (> 5 par exemple) auront un neighborhood_impact_score de 1 (hôtelisé) plus fréquemment que les
 annonces d'hôtes individuels (count = 1).
Variable(s) :	calculated_host_listings_count (quantitative, proxy du profil « agence ») × neighborhood_impact_score (ordinale, proxy de la qualité du lien social)
Visualisation :	Créer 2–3 groupes à partir de calculated_host_listings_count (ex. : 1 annonce = « individuel », 2–5 = « petit multi », 6+ = « industriel ») puis tracer
 un diagramme en barres de la répartition du neighborhood_impact_score (0 vs 1) dans chaque groupe.
Filtres / regroupements	Exclure neighborhood_impact_score = −1. Documenter les seuils choisis pour les groupes (ils sont arbitraires et doivent être explicités).

Pourquoi ce choix ?

La Maire raconte que « les voisins ne sont plus des voisins mais des biens locatifs ». Le proxy le plus direct est le score NLP qui capte les mentions 
de « boîte à clés », « code », « agence » vs « accueil », « rencontre ». Si ce score se dégrade systématiquement quand l'hôte gère beaucoup de biens,
 cela soutient l'idée que l'industrialisation de la gestion détruit le lien humain.

4. Q4 — La réactivité « service client » distingue-t-elle les profils d'hôtes ?
Hypothèse mère : Déshumanisation

Élément	Détail
Question :	Les hôtes avec un temps de réponse très court et un taux de réponse de 100 % (profil « agence ») gèrent-ils 
significativement plus d'annonces que les hôtes plus lents ?
Hypothèse testable :	Les hôtes avec host_response_time_code = 0 (réponse la plus rapide) et host_response_rate_num ≥ 95 % possèdent en moyenne un calculated_host_listings_count 
nettement supérieur aux autres.
Variable(s) :	host_response_time_code (ordinale) × host_response_rate_num (quantitative) × calculated_host_listings_count (quantitative)
Visualisation :	Boîtes à moustaches de calculated_host_listings_count pour chaque niveau de host_response_time_code. Compléter éventuellement par un nuage de points host_response_rate_num vs calculated_host_listings_count.
Filtres / regroupements	Exclure les valeurs à −1 pour les deux variables de réponse. Attention à l'effectif par modalité de host_response_time_code : les catégories rares doivent être signalées.

Pourquoi ce choix ?

Un hôte individuel qui vit dans son appartement ne répond pas forcément en 5 minutes à 3 h du matin. Une agence de gestion locative, elle, a un système automatisé qui garantit un taux de
 réponse de 100 % et un délai ultra-court. Si cette signature « service client » est corrélée au nombre d'annonces, on identifie un profil d'acteur professionnel — ce qui nourrit l'hypothèse de déshumanisation.

