from flask import Blueprint, request, jsonify
from models import get_students, get_embeddings, get_exams
from ai_modules.face_recognition import face_recognizer
import numpy as np
import os

bp = Blueprint('student', __name__)

@bp.route('/face_login', methods=['POST'])
def face_login():
    """Face-based login for students"""
    if 'image' not in request.files:
        return jsonify({"error": "No image uploaded"}), 400
        
    file = request.files['image']
    image_bytes = file.read()
    
    # Get all registered students
    all_embeddings = list(get_embeddings().find())
    
    if not all_embeddings:
        return jsonify({"error": "No registered students found"}), 404
    
    best_match = None
    max_similarity = 0.0
    
    for record in all_embeddings:
        stored_emb = np.array(record['embedding'])
        is_match, similarity = face_recognizer.verify_face(image_bytes, stored_emb, threshold=0.6)
        
        if similarity > max_similarity:
            max_similarity = similarity
            best_match = record['student_id']
    
    # Lower threshold for demo (0.6)
    if max_similarity > 0.6:
        student = get_students().find_one({"student_id": best_match}, {"_id": 0})
        return jsonify({
            "success": True,
            "message": "Login successful",
            "student": student,
            "similarity": float(max_similarity)
        })
    
    return jsonify({
        "success": False,
        "error": "Face not recognized",
        "similarity": float(max_similarity)
    }), 401

@bp.route('/exams', methods=['GET'])
def get_available_exams():
    """Get list of available exams"""
    try:
        exams = list(get_exams().find({}, {"_id": 0}))
        return jsonify({"success": True, "exams": exams})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
