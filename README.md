ImmoVision 360 - Projet de Data Science (Phase 1)

1. Titre et Contexte

Ce dépôt contient le travail réalisé pour la Phase 1 du projet ImmoVision 360, un cas d'étude intensif visant à simuler le rôle d'un Data Scientist face à des données brutes et hétérogènes. La mission principale de cette phase est la création d'un Data Lake robuste et certifié pour l'analyse de la gentrification dans la ville de Paris, en se basant sur des données multimodales (chiffres, textes, images). Cette phase est cruciale pour établir une base de données fiable et structurée pour les analyses futures.

2. Structure du Répertoire

L'arborescence physique de notre Data Lake et de nos scripts est organisée comme suit, reflétant une approche structurée pour la gestion des données brutes :

ImmoVision360_DataLake/


├── data/
│   └── raw/
│       ├── tabular/          
│       ├── images/           
│       └── texts/           
├── scripts/
│   ├── 01_ingestion_images.py  
│   ├── 02_ingestion_textes.py  
│   └── 03_sanity_check.py      
├── logs/                  
└── README.md               

3. Notice d'Exécution

Pour lancer les scripts et construire le Data Lake de la Phase 1, veuillez suivre ces étapes rigoureuses :

a. Cloner le dépôt GitHub :

git clone 
cd ImmoVision360_DataLake

b. Créer et Activer un Environnement Virtuel 

python3 -m venv venv
source venv/bin/activate  #pour macOS 
venv\Scripts\activate # windows 

c. Installer les Dépendances Python

pip install pandas requests Pillow

d. Télécharger les Fichiers CSV Sources 

Téléchargez listings.csv et reviews.csv depuis les liens directs fournis par Inside Airbnb :

listings.csv : https://data.insideairbnb.com/france/ile-de-france/paris/2025-09-12/visualisations/listings.csv

reviews.csv : https://data.insideairbnb.com/france/ile-de-france/paris/2025-09-12/visualisations/reviews.csv

Placez ces deux fichiers dans le dossier data/raw/tabular/ de votre projet.

e. Exécuter le Script d'Ingestion des Images (01_ingestion_images.py)

Ce script lira listings.csv, téléchargera, redimensionnera et sauvegardera les images dans data/raw/images/.

01_ingestion_images.py

f. Exécuter le Script d'Ingestion des Commentaires (02_ingestion_textes.py)

Ce script lira reviews.csv et sauvegardera chaque commentaire textuel dans un fichier .txt séparé dans data/raw/texts/.

python3 scripts/02_ingestion_textes.py

g. Exécuter le Script de Vérification (03_sanity_check.py)

Ce script vérifiera la présence des images et des fichiers texte correspondants aux IDs dans les CSV.

python scripts/03_sanity_check.py

Les logs d'exécution de chaque script seront disponibles dans le dossier logs/

4. Audit des Données (Résultats du Sanity Check)

Après l'exécution des scripts d'ingestion et de vérification, voici les résultats quantitatifs obtenus, reflétant l'état final de notre Data Lake pour la Phase 1 :

Nombre total d'annonces (listings) dans listings.csv : [À remplir : nombre total de lignes dans listings.csv]

Nombre total de commentaires (reviews) dans reviews.csv : [À remplir : nombre total de lignes dans reviews.csv]

Ingestion des Images (01_ingestion_images.py)

Images téléchargées avec succès : [À remplir : nombre d'images réellement téléchargées]

Images ignorées (déjà existantes) : [À remplir : nombre d'images qui existaient déjà et n'ont pas été re-téléchargées]

Erreurs de téléchargement d'images : [À remplir : nombre d'erreurs rencontrées lors du téléchargement des images]

Taux de réussite de l'ingestion d'images : [À remplir : (Images téléchargées avec succès / Nombre total d'annonces) * 100]% (ou un calcul pertinent)

Ingestion des Commentaires (02_ingestion_textes.py)

Fichiers texte de commentaires sauvegardés avec succès : [À remplir : nombre de fichiers texte réellement sauvegardés]

Fichiers texte ignorés (déjà existants) : [À remplir : nombre de fichiers texte qui existaient déjà et n'ont pas été re-sauvegardés]

Erreurs de sauvegarde de commentaires : [À remplir : nombre d'erreurs rencontrées lors de la sauvegarde des commentaires]

Taux de réussite de l'ingestion des commentaires : [À remplir : (Fichiers texte sauvegardés avec succès / Nombre total de commentaires) * 100]% (ou un calcul pertinent)

5. Bilan du Sanity Check (03_sanity_check.py)

Images manquantes (référencées dans listings.csv mais non trouvées dans data/raw/images/) : [À remplir : nombre d'images manquantes]

Fichiers texte de commentaires manquants (référencés dans reviews.csv mais non trouvés dans data/raw/texts/) : [À remplir : nombre de fichiers texte manquants]




