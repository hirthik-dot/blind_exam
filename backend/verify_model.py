
from sentence_transformers import SentenceTransformer
from config import Config
import sys

def verify_model():
    print(f"Loading '{Config.SBERT_MODEL}'...")
    try:
        model = SentenceTransformer(Config.SBERT_MODEL)
        print("✅ Model loaded successfully.")
    except Exception as e:
        print(f"❌ Model failed to load: {e}")
        sys.exit(1)

if __name__ == "__main__":
    verify_model()
