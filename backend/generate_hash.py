import bcrypt

# Generate hash for "admin123"
password = "admin123"
hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

print("Copy this bcrypt hash:")
print(hashed.decode('utf-8'))
print("\nIn MongoDB Compass:")
print("1. Delete all documents in 'admins' collection")
print("2. Click 'ADD DATA' -> 'Insert Document'")
print("3. Paste this JSON:")
print(f'''
{{
  "admin_id": "ADMIN001",
  "username": "admin",
  "password": "{hashed.decode('utf-8')}",
  "email": "admin@demo.com"
}}
''')
