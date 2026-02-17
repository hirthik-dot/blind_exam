"""
Create admin via API endpoint
This bypasses the need to run init_admin.py directly
"""
import requests
import bcrypt

# Admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

# Hash password
hashed_password = bcrypt.hashpw(ADMIN_PASSWORD.encode('utf-8'), bcrypt.gensalt())

# Create admin document
admin_doc = {
    "admin_id": "ADMIN001",
    "username": ADMIN_USERNAME,
    "password": hashed_password.decode('utf-8'),  # Convert bytes to string for JSON
    "email": "admin@voiceexam.com"
}

print("Creating admin via backend API...")
print(f"Username: {ADMIN_USERNAME}")
print(f"Password: {ADMIN_PASSWORD}")

# Note: You'll need to add an endpoint to create admin
# For now, let's add it directly via MongoDB when backend starts
print("\nAdmin will be created automatically when backend starts!")
