Justification du choix d'extraction des features pour 04_extract.py


Ce document justifie la sélection des colonnes à extraire du fichier listings.csv pour le projet ImmoVision 360 Paris, en se basant sur les trois hypothèses majeures définies pour la Maire de Paris.

Hypothèse économique : la concentration des biens

Question : Est-ce une économie de partage ou une industrie hôtelière masquée ?

Features à extraire :

calculated_host_listings_count : Cet indicateur est crucial pour détecter les multipropriétés et évaluer la concentration des biens par hôte. Un nombre élevé suggère une activité industrielle plutôt qu'une économie de partage.

price : Le prix par nuitée est essentiel pour l'analyse économique et la compréhension du marché locatif.

property_type : Permet de distinguer les types de biens (appartement, loft, etc.) et d'analyser si certains types sont plus sujets à l'industrialisation.

room_type : Différencie les types de location (logement entier, chambre partagée) pour affiner l'analyse de l'offre.

availability_365 : Indique la disponibilité du bien sur une année, un faible nombre de jours disponibles peut suggérer une utilisation à des fins industrielles.

Hypothèse sociale : la déshumanisation de l'accueil (lien social)

Question : Le lien social se brise-t-il au profit de processus automatisés ?

Features à extraire :

host_response_time : La rapidité de réponse de l'hôte peut indiquer un niveau de professionnalisme. Des réponses très rapides peuvent être le signe d'une gestion automatisée.

host_response_rate : Le taux de réponse de l'hôte, proche de 100%, peut également suggérer une gestion professionnelle et moins personnelle.

Hypothèse visuelle : la standardisation « Airbnb-style »

Question : Les logements sont-ils devenus des produits financiers stériles ?

Features à extraire :

Aucune feature directement pertinente dans le listings.csv pour cette hypothèse. L'analyse de cette hypothèse sera principalement réalisée lors de la phase de transformation, en utilisant les images pour créer une nouvelle feature (Standardization_Score) via l'IA.






