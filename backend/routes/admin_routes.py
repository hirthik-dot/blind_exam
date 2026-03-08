from flask import Blueprint, request, jsonify
from models import get_admins, get_students, get_embeddings, get_exams, get_questions
from ai_modules.face_recognition import face_recognizer
import bcrypt
import numpy as np
from werkzeug.utils import secure_filename
import os

bp = Blueprint('admin', __name__)

@bp.route('/reset_admin_password', methods=['POST'])
def reset_admin_password():
    """Reset admin password - for debugging"""
    try:
        # Delete all admins
        get_admins().delete_many({})
        
        # Create fresh admin with plain text password
        admin_doc = {
            "admin_id": "ADMIN001",
            "username": "admin",
            "password": "admin123",  # Plain text for now
            "email": "admin@demo.com"
        }
        get_admins().insert_one(admin_doc)
        
        return jsonify({"message": "Admin password reset to 'admin123'"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/stats', methods=['GET'])
def get_stats():
    """Get dashboard statistics"""
    try:
        total_students = get_students().count_documents({})
        total_exams = get_exams().count_documents({})
        
        return jsonify({
            "total_students": total_students,
            "active_exams": total_exams
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/login', methods=['POST'])
def login():
    """Admin login with username and password"""
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400
    
    admin = get_admins().find_one({"username": username})
    
    if not admin:
        return jsonify({"error": "Invalid credentials"}), 401
    
    # Check password - plain text comparison
    if password == admin['password']:
        return jsonify({
            "message": "Login successful",
            "admin_id": admin['admin_id']
        })
    
    return jsonify({"error": "Invalid credentials"}), 401

@bp.route('/extract_embedding', methods=['POST'])
def extract_embedding():
    """Extract face embedding from image without storing the image"""
    try:
        if 'image' not in request.files:
            return jsonify({"success": False, "error": "No image provided"}), 400
        
        img_file = request.files['image']
        img_bytes = img_file.read()
        
        # Extract embedding using FaceNet
        emb = face_recognizer.get_embedding(img_bytes)
        
        if emb is None:
            return jsonify({"success": False, "error": "No face detected"}), 400
        
        return jsonify({
            "success": True,
            "embedding": emb.tolist()
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@bp.route('/register_student', methods=['POST'])
def register_student():
    """Register a new student with face embedding (no image stored)"""
    try:
        data = request.json
        student_id = data.get('student_id')
        name = data.get('name')
        email = data.get('email')
        embedding = data.get('embedding')
        
        if not all([student_id, name, email, embedding]):
            return jsonify({"error": "Missing required fields"}), 400
        
        # Check if student already exists
        if get_students().find_one({"student_id": student_id}):
            return jsonify({"error": "Student ID already exists"}), 400
        
        # Validate embedding
        if not isinstance(embedding, list) or len(embedding) != 512:
            return jsonify({"error": "Invalid embedding format (must be 512 dimensions)"}), 400
        
        # Store student info
        student_doc = {
            "student_id": student_id,
            "name": name,
            "email": email
        }
        get_students().insert_one(student_doc)
        
        # Store embedding (512-dimensional vector)
        embedding_doc = {
            "student_id": student_id,
            "embedding": embedding
        }
        get_embeddings().insert_one(embedding_doc)
        
        return jsonify({
            "message": f"Student {name} registered successfully with face embedding",
            "student_id": student_id
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/create_exam', methods=['POST'])
def create_exam():
    """Create a new exam with questions"""
    try:
        data = request.json
        exam_id = data.get('exam_id')
        title = data.get('title')
        instructions = data.get('instructions')
        questions = data.get('questions', [])
        duration_minutes = data.get('duration_minutes', 60)
        
        if not all([exam_id, title, instructions, questions]):
            return jsonify({"error": "Missing required fields"}), 400
        
        # Validate duration
        try:
            duration_minutes = int(duration_minutes)
            if duration_minutes < 1:
                duration_minutes = 60
        except (ValueError, TypeError):
            duration_minutes = 60
        
        # Check if exam already exists
        if get_exams().find_one({"exam_id": exam_id}):
            return jsonify({"error": "Exam ID already exists"}), 400
        
        # Store exam
        exam_doc = {
            "exam_id": exam_id,
            "title": title,
            "instructions": instructions,
            "duration_minutes": duration_minutes
        }
        get_exams().insert_one(exam_doc)
        
        # Store questions
        for q in questions:
            question_doc = {
                "exam_id": exam_id,
                "question_number": q['question_number'],
                "question_text": q['question_text'],
                "reference_answer": q['reference_answer'],
                "key_concepts": q['key_concepts']
            }
            get_questions().insert_one(question_doc)
        
        return jsonify({
            "message": f"Exam '{title}' created successfully with {len(questions)} questions",
            "exam_id": exam_id
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/recent_results', methods=['GET'])
def get_recent_results():
    """Get latest 20 results from all exams"""
    try:
        from models import get_results as get_results_col
        
        # Fetch results
        results = list(get_results_col().find(
            {}, 
            {"_id": 0}
        ).sort("submitted_at", -1).limit(20))
        
        return jsonify({
            "results": results,
            "count": len(results)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/assign_exam', methods=['POST'])
def assign_exam():
    """Assign an exam to a student"""
    try:
        data = request.json
        student_id = data.get('student_id')
        exam_id = data.get('exam_id')
        
        if not student_id or not exam_id:
            return jsonify({"error": "Missing student_id or exam_id"}), 400
            
        student = get_students().find_one({"student_id": student_id})
        if not student:
            return jsonify({"error": "Student not found"}), 404
            
        exam = get_exams().find_one({"exam_id": exam_id})
        if not exam:
            return jsonify({"error": "Exam not found"}), 404
            
        get_students().update_one(
            {"student_id": student_id},
            {"$set": {"assigned_exam_id": exam_id}}
        )
        
        return jsonify({"message": f"Exam {exam_id} assigned to student {student_id}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
