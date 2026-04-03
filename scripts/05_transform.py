import pandas as pd
import os
from google import genai
import PIL.Image
import time

# --- 1. CONFIGURATION ---
API_KEY = "AIzaSyB-X9Y1sVX_3cvf2sgzQ4ALaLtXw_jDEgY"

client = genai.Client(api_key=API_KEY)

INPUT_PATH = "data/processed/filtered_elysee.csv"
OUTPUT_PATH = "data/processed/transformed_elysee.csv"
IMG_DIR = "data/raw/images/"
TXT_DIR = "data/raw/texts/"

# --- 2. FONCTIONS ---

def ask_gemini_vision(img_path):
    if not os.path.exists(img_path):
        return f"Manquant: {os.path.basename(img_path)}"
    
    try:
        img = PIL.Image.open(img_path)

        prompt = "Réponds par un seul mot : 'Industrialisé' ou 'Personnel'."

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt, img]
        )

        return response.text.strip()

    except Exception as e:
        return f"Erreur API: {str(e)[:50]}"


def ask_gemini_text(txt_path):
    if not os.path.exists(txt_path):
        return "Aucun avis"
    
    try:
        with open(txt_path, 'r', encoding='utf-8') as f:
            content = f.read()[:1000]

        prompt = f"Analyse ces avis : {content}. Réponds par un seul mot : 'Professionnel' ou 'Humain'."

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text.strip()

    except Exception as e:
        return f"Erreur API: {str(e)[:50]}"


# --- 3. BOUCLE PRINCIPALE ---

def run_transform():
    print("PHASE 05 : ENRICHISSEMENT IA")

    if not os.path.exists(INPUT_PATH):
        print(f"Erreur : {INPUT_PATH} introuvable")
        return

    df = pd.read_csv(INPUT_PATH)

    print("Test sur 5 lignes...")
    df_final = df.head(5).copy()

    std_scores = []
    impact_scores = []

    for idx, row in df_final.iterrows():
        listing_id = str(int(row['id']))

        img_file = os.path.join(IMG_DIR, f"{listing_id}.jpg")
        txt_file = os.path.join(TXT_DIR, f"{listing_id}.txt")

        res_v = ask_gemini_vision(img_file)
        res_t = ask_gemini_text(txt_file)

        std_scores.append(res_v)
        impact_scores.append(res_t)

        print(f"ID {listing_id} | Vision: {res_v} | Texte: {res_t}")

        time.sleep(3)

    df_final['Standardization_Score'] = std_scores
    df_final['Neighborhood_Impact'] = impact_scores

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df_final.to_csv(OUTPUT_PATH, index=False)

    print(f"Fichier sauvegardé : {OUTPUT_PATH}")


if __name__ == "__main__":
    run_transform()

