from app import app
from models import get_exams

with app.app_context():
    exams = list(get_exams().find())
    print(f"Found {len(exams)} exams:")
    for exam in exams:
        print(exam)
