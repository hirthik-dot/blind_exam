"""
Initialize admin account in MongoDB
Run this script once to create the default admin user
"""

from pymongo import MongoClient
import bcrypt

# MongoDB connection
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "blind_exam_db"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# Default admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"  # Change this in production!

# Hash password
hashed_password = bcrypt.hashpw(ADMIN_PASSWORD.encode('utf-8'), bcrypt.gensalt())

# Create admin document
admin_doc = {
    "admin_id": "ADMIN001",
    "username": ADMIN_USERNAME,
    "password": hashed_password,
    "email": "admin@voiceexam.com"
}

# Check if admin already exists
existing_admin = db.admins.find_one({"username": ADMIN_USERNAME})

if existing_admin:
    print(f"⚠️  Admin user '{ADMIN_USERNAME}' already exists")
else:
    db.admins.insert_one(admin_doc)
    print(f"✅ Admin user created successfully!")
    print(f"   Username: {ADMIN_USERNAME}")
    print(f"   Password: {ADMIN_PASSWORD}")
    print(f"\n⚠️  IMPORTANT: Change the default password after first login!")

client.close()
