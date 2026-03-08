from pymongo import MongoClient
from config import Config

class Database:
    client = None
    db = None
    
    @staticmethod
    def initialize():
        try:
            Database.client = MongoClient(Config.MONGO_URI)
            Database.db = Database.client[Config.DB_NAME]
            # Verify connection
            Database.client.admin.command('ping')
            print(f"[OK] Connected to MongoDB: {Config.DB_NAME}")
        except Exception as e:
            print(f"[ERROR] MongoDB Connection Error: {e}")
    
    @staticmethod
    def get_collection(name):
        return Database.db[name]

# Helper functions
def get_admins(): return Database.get_collection('admins')
def get_students(): return Database.get_collection('students')
def get_embeddings(): return Database.get_collection('embeddings')
def get_exams(): return Database.get_collection('exams')
def get_questions(): return Database.get_collection('questions')
def get_answers(): return Database.get_collection('answers')
def get_results(): return Database.get_collection('results')
