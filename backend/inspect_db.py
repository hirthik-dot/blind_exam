from models import Database, get_questions, get_exams
Database.initialize()
questions = list(get_questions().find({"exam_id": "E01"}))
print(f"Found {len(questions)} questions")
if questions:
    q = questions[0]
    print(f"Sample Question: {q}")
    print(f"Key Concepts: {q.get('key_concepts')}")
    print(f"Type of key_concepts: {type(q.get('key_concepts'))}")
