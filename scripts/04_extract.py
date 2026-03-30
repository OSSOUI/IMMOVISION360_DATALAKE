import pandas as pd
import os

# --- CONFIGURATION ---
RAW_DATA_PATH = "../data/raw/tabular/listings.csv"
PROCESSED_DATA_DIR = "../data/processed"
OUTPUT_FILE = os.path.join(PROCESSED_DATA_DIR, "filtered_elysee.csv")

# Liste des colonnes à conserver pour les analyses (Hypothèses économique et sociale)
COLS_TO_KEEP = [
    "id",                            # Identifiant unique (crucial pour le transform)
    "name",                          # Nom de l'annonce
    "neighbourhood_cleansed",        # Quartier (pour le filtrage)
    "calculated_host_listings_count",# Hypothèse économique (industrialisation)
    "price",                         # Hypothèse économique
    "property_type",                 # Hypothèse économique
    "room_type",                     # Hypothèse économique
    "availability_365",              # Hypothèse économique
    "host_response_time",            # Hypothèse sociale (automatisation)
    "host_response_rate",            # Hypothèse sociale
    "latitude",                      # Localisation
    "longitude"                      # Localisation
]

def extract_data():
    """
    Script d'extraction (Phase 2 - ETL)
    Filtre les données brutes de listings.csv pour ne garder que le quartier de l'Élysée
    et les colonnes pertinentes pour les hypothèses de la Maire de Paris.
    """
    print("--- DÉBUT DE L'EXTRACTION ---")
    
    # 1. Chargement des données brutes
    if not os.path.exists(RAW_DATA_PATH):
        print(f"Erreur : Le fichier {RAW_DATA_PATH} est introuvable.")
        return

    print(f"Chargement de {RAW_DATA_PATH}...")
    df_raw = pd.read_csv(RAW_DATA_PATH)
    
    # 2. Sélection des colonnes stratégiques
    print(f"Sélection de {len(COLS_TO_KEEP)} colonnes pertinentes...")
    df_filtered = df_raw[COLS_TO_KEEP].copy()
    
    # 3. Filtrage géographique : Quartier de l'Élysée uniquement
    print("Filtrage pour le quartier : Élysée...")
    df_elysee = df_filtered[df_filtered["neighbourhood_cleansed"] == "Élysée"].copy()
    
    # 4. Sauvegarde du résultat (Zone Silver)
    if not os.path.exists(PROCESSED_DATA_DIR):
        os.makedirs(PROCESSED_DATA_DIR)
        
    print(f"Sauvegarde de {len(df_elysee)} lignes dans {OUTPUT_FILE}...")
    df_elysee.to_csv(OUTPUT_FILE, index=False)
    
    print("--- EXTRACTION TERMINÉE AVEC SUCCÈS ---")

if __name__ == "__main__":
    # S'assurer que le répertoire de travail est bien celui du script pour les chemins relatifs
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    extract_data()
    