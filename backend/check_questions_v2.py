
from config import Config
from pymongo import MongoClient
import os

def list_questions():
    try:
        client = MongoClient(Config.MONGO_URI)
        db = client[Config.DB_NAME]
        
        print(f"Total Questions: {db.questions.count_documents({})}")
        
        for q in db.questions.find():
            print(f"Exam: {q.get('exam_id')} | Q{q.get('question_number')}")
            print(f"  Text: {q.get('question_text')}")
            print(f"  Ref: {q.get('reference_answer')}")
            print(f"  Concepts: {q.get('key_concepts')}")
            print("-" * 30)

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    list_questions()
