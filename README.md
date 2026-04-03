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





