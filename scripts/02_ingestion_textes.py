import pandas as pd
import os
import time

# --- Configuration --- #
REVIEWS_CSV_PATH = './data/raw/tabular/reviews.csv'
TEXTS_DIR = './data/raw/texts/'
LOG_FILE = './logs/ingestion_texts.log'

# Assurez-vous que les répertoires existent
os.makedirs(TEXTS_DIR, exist_ok=True)
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

def log_message(message):
    with open(LOG_FILE, 'a') as f:
        f.write(f'{time.ctime()} - {message}\n')
    print(message)

def save_review_text(review_id, review_text, output_path):
    try:
        # Idempotence check
        if os.path.exists(output_path):
            log_message(f'INFO: Fichier texte pour le commentaire {review_id} existe déjà, sauté.')
            return True

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(str(review_text)) # Ensure text is string, handle potential NaNs
        log_message(f'SUCCESS: Commentaire {review_id} sauvegardé.')
        return True
    except Exception as e:
        log_message(f'ERROR: Erreur lors de la sauvegarde du commentaire {review_id}. Erreur: {e}')
        return False

def main():
    log_message('Début de l\'ingestion des commentaires.')
    try:
        df_reviews = pd.read_csv(REVIEWS_CSV_PATH)
        log_message(f'INFO: {len(df_reviews)} commentaires lus depuis {REVIEWS_CSV_PATH}.')
    except FileNotFoundError:
        log_message(f'FATAL: Le fichier CSV {REVIEWS_CSV_PATH} n\'a pas été trouvé.')
        return
    except Exception as e:
        log_message(f'FATAL: Erreur lors de la lecture du CSV des commentaires: {e}')
        return

    saved_count = 0
    skipped_count = 0
    error_count = 0

    for index, row in df_reviews.iterrows():
        review_id = row['id'] # Assuming 'id' is the review ID
        review_text = row['comments'] # Assuming 'comments' column contains the text

        if pd.isna(review_text):
            log_message(f'WARNING: Pas de texte de commentaire pour l\'ID {review_id}, sauté.')
            error_count += 1
            continue

        output_path = os.path.join(TEXTS_DIR, f'{review_id}.txt')

        if save_review_text(review_id, review_text, output_path):
            if not os.path.exists(output_path):
                skipped_count += 1
            else:
                saved_count += 1
        else:
            error_count += 1

    log_message(f'Ingestion des commentaires terminée. Sauvegardés: {saved_count}, Sautés (existants): {skipped_count}, Erreurs: {error_count}.')

if __name__ == '__main__':
    main()