"""
Reset admin account - deletes all and creates fresh one
"""
from pymongo import MongoClient
import bcrypt

# MongoDB connection
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "blind_exam_db"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# Delete ALL existing admins
result = db.admins.delete_many({})
print(f"Deleted {result.deleted_count} admin(s)")

# Create fresh admin
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

hashed_password = bcrypt.hashpw(ADMIN_PASSWORD.encode('utf-8'), bcrypt.gensalt())

admin_doc = {
    "admin_id": "ADMIN001",
    "username": ADMIN_USERNAME,
    "password": hashed_password,
    "email": "admin@voiceexam.com"
}

db.admins.insert_one(admin_doc)
print(f"✅ Fresh admin created!")
print(f"   Username: {ADMIN_USERNAME}")
print(f"   Password: {ADMIN_PASSWORD}")

client.close()
