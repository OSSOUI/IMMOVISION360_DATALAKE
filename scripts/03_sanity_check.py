import pandas as pd
import os
import time

# --- Configuration --- #
CSV_PATH = './data/raw/tabular/listings.csv'
IMAGES_DIR = './data/raw/images/'
TEXTS_DIR = './data/raw/texts/'
LOG_FILE = './logs/sanity_check.log'

# Assurez-vous que les répertoires existent pour les logs
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

def log_message(message):
    with open(LOG_FILE, 'a') as f:
        f.write(f'{time.ctime()} - {message}\n')
    print(message)

def check_image_existence(df_listings, images_dir):
    log_message('Vérification de l\'existence des images pour chaque annonce...')
    missing_images = []
    for index, row in df_listings.iterrows():
        listing_id = row['id']
        image_path = os.path.join(images_dir, f'{listing_id}.jpg')
        if not os.path.exists(image_path):
            missing_images.append(listing_id)
    if missing_images:
        log_message(f'WARNING: {len(missing_images)} images manquantes pour les IDs: {missing_images[:10]}...') # Afficher les 10 premiers
    else:
        log_message('SUCCESS: Toutes les images référencées dans listings.csv sont présentes.')
    return missing_images

def check_text_existence(df_reviews, texts_dir):
    log_message('Vérification de l\'existence des fichiers texte pour chaque commentaire...')
    missing_texts = []
    for index, row in df_reviews.iterrows():
        review_id = row['id'] # Assuming 'id' is the review ID
        text_path = os.path.join(texts_dir, f'{review_id}.txt')
        if not os.path.exists(text_path):
            missing_texts.append(review_id)
    if missing_texts:
        log_message(f'WARNING: {len(missing_texts)} fichiers texte manquants pour les IDs de commentaires: {missing_texts[:10]}...')
    else:
        log_message('SUCCESS: Tous les fichiers texte de commentaires référencés dans reviews.csv sont présents.')
    return missing_texts

def main():
    log_message('Début du script de vérification (Sanity Check).')

    # Charger listings.csv
    try:
        df_listings = pd.read_csv(CSV_PATH)
        log_message(f'INFO: {len(df_listings)} annonces lues depuis {CSV_PATH}.')
    except FileNotFoundError:
        log_message(f'FATAL: Le fichier CSV {CSV_PATH} n\'a pas été trouvé. Impossible de procéder au sanity check.')
        return
    except Exception as e:
        log_message(f'FATAL: Erreur lors de la lecture de listings.csv: {e}')
        return

    # Charger reviews.csv
    try:
        df_reviews = pd.read_csv(CSV_PATH)
        log_message(f'INFO: {len(df_reviews)} commentaires lus depuis {CSV_PATH}.')
    except FileNotFoundError:
        log_message(f'FATAL: Le fichier CSV {CSV_PATH} n\'a pas été trouvé. Impossible de procéder au sanity check.')
        return
    except Exception as e:
        log_message(f'FATAL: Erreur lors de la lecture de reviews.csv: {e}')
        return

    # Effectuer les vérifications
    missing_images = check_image_existence(df_listings, IMAGES_DIR)
    missing_texts = check_text_existence(df_reviews, TEXTS_DIR)

    if not missing_images and not missing_texts:
        log_message('Sanity Check GLOBAL: SUCCÈS. Toutes les vérifications passées avec succès.')
    else:
        log_message('Sanity Check GLOBAL: AVERTISSEMENT. Des incohérences ont été détectées.')

    log_message('Fin du script de vérification (Sanity Check).')

if __name__ == '__main__':
    main()