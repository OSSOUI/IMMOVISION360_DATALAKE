import pandas as pd
import requests
import os
import time
from PIL import Image
from io import BytesIO

# --- Configuration --- #
CSV_PATH = './data/raw/tabular/listings.csv'
IMAGES_DIR = './data/raw/images/'
LOG_FILE = './logs/ingestion_images.log'
TARGET_WIDTH = 320
TARGET_HEIGHT = 320

# Assurez-vous que les répertoires existent
os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

def log_message(message):
    with open(LOG_FILE, 'a') as f:
        f.write(f'{time.ctime()} - {message}\n')
    print(message)

def download_and_resize_image(image_url, image_id, output_path, width, height):
    try:
        # Vérifier l'idempotence
        if os.path.exists(output_path):
            log_message(f'INFO: Image {image_id}.jpg existe déjà, sautée.')
            return True

        # Courtoisie Serveur: pause avant la requête
        time.sleep(0.1) # 100 ms de pause

        headers = {'User-Agent': 'ImmoVision360_Bot/1.0 (contact@example.com)'}
        response = requests.get(image_url, headers=headers, timeout=10)
        response.raise_for_status() # Lève une exception pour les codes d'erreur HTTP

        img = Image.open(BytesIO(response.content))
        img = img.resize((width, height), Image.LANCZOS)
        img.save(output_path, 'JPEG')
        log_message(f'SUCCESS: Image {image_id}.jpg téléchargée et redimensionnée.')
        return True

    except requests.exceptions.RequestException as e:
        log_message(f'ERROR: Échec du téléchargement de l\'image {image_id} depuis {image_url}. Erreur: {e}')
        return False
    except Exception as e:
        log_message(f'ERROR: Erreur inattendue pour l\'image {image_id}. Erreur: {e}')
        return False

def main():
    log_message('Début de l\'ingestion des images.')
    try:
        df_listings = pd.read_csv(CSV_PATH)
        log_message(f'INFO: {len(df_listings)} annonces lues depuis {CSV_PATH}.')
    except FileNotFoundError:
        log_message(f'FATAL: Le fichier CSV {CSV_PATH} n\'a pas été trouvé.')
        return
    except Exception as e:
        log_message(f'FATAL: Erreur lors de la lecture du CSV: {e}')
        return

    download_count = 0
    skipped_count = 0
    error_count = 0

    # Exemple de filtrage: ne prendre que les annonces du quartier 'Élysée'
    # Vous pouvez commenter ou modifier cette ligne si vous voulez toutes les images
    # df_listings = df_listings[df_listings['neighbourhood_cleansed'] == 'Élysée']
    # log_message(f'INFO: Après filtrage, {len(df_listings)} annonces à traiter pour le quartier Élysée.')

    for index, row in df_listings.iterrows():
        image_id = row['id']
        image_url = row['picture_url']

        if pd.isna(image_url):
            log_message(f'WARNING: Pas d\'URL d\'image pour l\'ID {image_id}, sautée.')
            error_count += 1
            continue

        output_path = os.path.join(IMAGES_DIR, f'{image_id}.jpg')

        if download_and_resize_image(image_url, image_id, output_path, TARGET_WIDTH, TARGET_HEIGHT):
            if not os.path.exists(output_path):
                # Cela signifie que l'image existait déjà et a été sautée
                skipped_count += 1
            else:
                download_count += 1
        else:
            error_count += 1

    log_message(f'Ingestion des images terminée. Téléchargées: {download_count}, Sautées (existantes): {skipped_count}, Erreurs: {error_count}.')

if __name__ == '__main__':
    main()