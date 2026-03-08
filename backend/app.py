from flask import Flask
from flask_cors import CORS
from config import Config
from models import Database
import os

app = Flask(__name__)
app.config.from_object(Config)

# CORS: Allow all origins for local development (file://, localhost:8080, etc.)
# Manual after_request handler is more reliable than flask-cors resource patterns
CORS(app)

@app.after_request
def after_request(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    return response

# Ensure upload directories exist
os.makedirs(Config.AUDIO_FOLDER, exist_ok=True)
os.makedirs(Config.FACE_FOLDER, exist_ok=True)

# Initialize Database
with app.app_context():
    Database.initialize()
    
    # Auto-create admin if not exists
    try:
        from models import get_admins
        
        existing_admin = get_admins().find_one({"username": "admin"})
        if not existing_admin:
            admin_doc = {
                "admin_id": "ADMIN001",
                "username": "admin",
                "password": "admin123",  # Plain text for now
                "email": "admin@demo.com"
            }
            get_admins().insert_one(admin_doc)
            print("[OK] Default admin created (username: admin, password: admin123)")
        else:
            print("[OK] Admin account exists")
    except Exception as e:
        print(f"[WARN] Could not create admin: {e}")

# Register Blueprints
from routes import admin_routes, student_routes, exam_routes

app.register_blueprint(admin_routes.bp, url_prefix='/api/admin')
app.register_blueprint(student_routes.bp, url_prefix='/api/student')
app.register_blueprint(exam_routes.bp, url_prefix='/api/exam')

@app.route('/')
def home():
    return {"message": "AI Exam System Backend Running", "status": "OK"}

@app.route('/api/health')
def health():
    return {"status": "healthy", "database": "connected" if Database.client else "disconnected"}

# TEMPORARY: Add extract_embedding directly here
@app.route('/api/admin/extract_embedding', methods=['POST'])
def extract_embedding_temp():
    """Extract face embedding from image"""
    from ai_modules.face_recognition import face_recognizer
    try:
        if 'image' not in request.files:
            return jsonify({"success": False, "error": "No image provided"}), 400
        
        img_file = request.files['image']
        img_bytes = img_file.read()
        
        emb = face_recognizer.get_embedding(img_bytes)
        
        if emb is None:
            return jsonify({"success": False, "error": "No face detected"}), 400
        
        return jsonify({
            "success": True,
            "embedding": emb.tolist()
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# Debug: Print all registered routes
print("\n=== REGISTERED ROUTES ===")
for rule in app.url_map.iter_rules():
    if 'admin' in rule.rule:
        print(f"  {rule.rule} -> {rule.endpoint}")
print("========================\n")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)