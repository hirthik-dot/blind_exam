import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
    DB_NAME = 'blind_exam_db'
    
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
    AUDIO_FOLDER = os.path.join(UPLOAD_FOLDER, 'audio')
    FACE_FOLDER = os.path.join(UPLOAD_FOLDER, 'faces')
    
    # AI Settings
    WHISPER_MODEL = 'small'
    SBERT_MODEL = 'paraphrase-MiniLM-L6-v2'
