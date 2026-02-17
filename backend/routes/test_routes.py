from flask import Blueprint, request, jsonify
from models import get_admins
import bcrypt

bp = Blueprint('test', __name__)

@bp.route('/check_admin', methods=['GET'])
def check_admin():
    """Check if admin exists and test password"""
    try:
        admins = list(get_admins().find({}, {"_id": 0}))
        return jsonify({
            "count": len(admins),
            "admins": [{"username": a["username"], "admin_id": a.get("admin_id")} for a in admins]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/test_login', methods=['POST'])
def test_login():
    """Test admin login"""
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    try:
        admin = get_admins().find_one({"username": username})
        if not admin:
            return jsonify({"error": "Admin not found"}), 404
        
        # Test password
        stored_pw = admin['password']
        if isinstance(stored_pw, str):
            stored_pw = stored_pw.encode('utf-8')
        
        if bcrypt.checkpw(password.encode('utf-8'), stored_pw):
            return jsonify({"success": True, "message": "Password correct!"})
        else:
            return jsonify({"success": False, "message": "Password incorrect"}), 401
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/delete_all_admins', methods=['POST'])
def delete_all_admins():
    """Delete all admins"""
    try:
        result = get_admins().delete_many({})
        return jsonify({"deleted": result.deleted_count})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/create_admin', methods=['POST'])
def create_admin():
    """Create admin"""
    try:
        hashed_pw = bcrypt.hashpw(b'admin123', bcrypt.gensalt())
        admin_doc = {
            "admin_id": "ADMIN001",
            "username": "admin",
            "password": hashed_pw,
            "email": "admin@demo.com"
        }
        get_admins().insert_one(admin_doc)
        return jsonify({"success": True, "message": "Admin created"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
