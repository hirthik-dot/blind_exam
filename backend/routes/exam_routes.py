from flask import Blueprint, request, jsonify, send_from_directory, session
from models import get_questions, get_results, get_exams, get_students
from ai_modules.speech_to_text import stt
from ai_modules.text_to_speech import tts
from ai_modules.semantic_eval import evaluator
import os
from datetime import datetime
from rapidfuzz import process, fuzz

# In-memory tracker for answered questions (student_id:exam_id -> set of question_numbers)
_answered_tracker = {}

def correct_transcription(text, key_concepts):
    """Post-process transcription using fuzzy matching against known key concepts"""
    if not key_concepts:
        return text
    words = text.split()
    corrected = []
    for word in words:
        if len(word) > 3:
            match = process.extractOne(
                word, 
                key_concepts,
                scorer=fuzz.ratio,
                score_cutoff=70
            )
            if match:
                corrected.append(match[0])
            else:
                corrected.append(word)
        else:
            corrected.append(word)
    return " ".join(corrected)

def build_context_prompt(exam_subject="", exam_title=""):
    """Build an initial_prompt for Whisper to improve Indian English accuracy"""
    return (
        f"This is an academic exam"
        f"{' about ' + exam_subject if exam_subject else ''}"
        f"{' titled ' + exam_title if exam_title else ''}. "
        f"The student is answering exam questions in English. "
        f"This is Indian English. Common topics include education, "
        f"science, geography, history, mathematics and general knowledge. "
        f"Transcribe exactly what the student says."
    )

def get_key_concepts_for_question(exam_id, q_num):
    """Fetch key concepts from DB for fuzzy correction"""
    key_concepts = []
    question = get_questions().find_one({"exam_id": exam_id, "question_number": q_num})
    if question:
        concepts_str = question.get("key_concepts", "")
        if isinstance(concepts_str, str):
            key_concepts = [c.strip() for c in concepts_str.split(",") if c.strip()]
        elif isinstance(concepts_str, list):
            key_concepts = [str(c).strip() for c in concepts_str if str(c).strip()]
    return key_concepts

bp = Blueprint('exam', __name__)

@bp.route('/list', methods=['GET'])
def list_exams():
    """Get list of all available exams, filtered by assignment if student_id provided"""
    try:
        student_id = request.args.get('student_id')
        query = {}
        
        if student_id:
            student = get_students().find_one({"student_id": student_id})
            if student and student.get('assigned_exam_id'):
                assigned_id = student['assigned_exam_id']
                # Verify exam still exists
                if get_exams().find_one({"exam_id": assigned_id}):
                    query = {"exam_id": assigned_id}
        
        exams = list(get_exams().find(query, {"_id": 0}))
        return jsonify({"exams": exams})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/<exam_id>/questions', methods=['GET'])
def get_exam_questions(exam_id):
    """Get all questions for an exam"""
    try:
        if not get_exams().find_one({"exam_id": exam_id}):
             return jsonify({"error": "Exam not found"}), 404
             
        questions = list(get_questions().find({"exam_id": exam_id}, {"_id": 0}))
        return jsonify({"questions": questions})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/submit', methods=['POST'])
def submit_exam_result():
    """Submit exam answers (JSON)"""
    try:
        data = request.json
        student_id = data.get('student_id')
        exam_id = data.get('exam_id')
        answers = data.get('answers')
        
        if not all([student_id, exam_id, answers]):
            return jsonify({"error": "Missing required fields"}), 400
            
        # Calculate score (simple check against correct answer if available, or just store)
        # For now, let's just store the submission
        submission = {
            "student_id": student_id,
            "exam_id": exam_id,
            "answers": answers,
            "submitted_at": datetime.now(),
            "score": 0 # TODO: implement grading logic
        }
        
        # simple grading if options are present
        score = 0
        total = 0
        
        # Fetch actual questions to check answers
        exam_questions = list(get_questions().find({"exam_id": exam_id}))
        question_map = {q['question_id']: q for q in exam_questions if 'question_id' in q}
        
        # If question_id is not in question, maybe use question_number?
        # The frontend uses question_id.
        
        for q_id, answer in answers.items():
            if q_id in question_map:
                total += 1
                # Assuming 'correct_option' or 'answer' field in question
                correct = question_map[q_id].get('correct_option')
                if correct and answer == correct:
                    score += 1
        
        if total > 0:
            submission['score'] = (score / total) * 100
            
        get_results().insert_one(submission)
        
        return jsonify({
            "message": "Exam submitted successfully",
            "score": submission['score']
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/get_question/<exam_id>/<int:q_num>', methods=['GET'])
def get_question(exam_id, q_num):
    question = get_questions().find_one(
        {"exam_id": exam_id, "question_number": q_num},
        {"_id": 0}
    )
    
    if not question:
        return jsonify({"error": "Question not found"}), 404
        
    # Generate TTS audio for question if not exists
    filename = f"{exam_id}_Q{q_num}.mp3"
    audio_dir = os.path.join(os.getcwd(), 'uploads', 'audio')
    os.makedirs(audio_dir, exist_ok=True)
    audio_path = os.path.join(audio_dir, filename)
    
    if not os.path.exists(audio_path):
        print(f"Generating audio for: {question['question_text']}")
        tts.speak(question['question_text'], audio_path)
        
    return jsonify({
        "question": question,
        "audio_url": f"/api/exam/audio/{filename}"
    })

@bp.route('/submit_answer', methods=['POST'])
def submit_answer():
    if 'audio' not in request.files:
        return jsonify({"error": "No audio file"}), 400
        
    audio = request.files['audio']
    exam_id = request.form.get('exam_id')
    student_id = request.form.get('student_id')
    q_num = int(request.form.get('question_number'))
    exam_subject = request.form.get("exam_subject", "")
    exam_title = request.form.get("exam_title", "")
    
    # Save audio
    filename = f"{student_id}_{exam_id}_Q{q_num}.wav"
    audio_dir = os.path.join(os.getcwd(), 'uploads', 'audio')
    os.makedirs(audio_dir, exist_ok=True)
    path = os.path.join(audio_dir, filename)
    audio.save(path)
    
    # 1. Transcribe audio (STT) with context
    print("Transcribing answer...")
    context_prompt = build_context_prompt(exam_subject, exam_title)
    raw_text = stt.transcribe(path, initial_prompt=context_prompt)
    
    # Post-process with fuzzy correction
    key_concepts = get_key_concepts_for_question(exam_id, q_num)
    transcribed_text = correct_transcription(raw_text, key_concepts)
    print(f"Raw: {raw_text}")
    print(f"Corrected: {transcribed_text}")
    
    # 2. Save answer
    answer_data = {
        "exam_id": exam_id,
        "student_id": student_id,
        "question_number": q_num,
        "audio_path": path,
        "transcribed_text": transcribed_text,
        "submitted_at": datetime.now()
    }
    get_results().insert_one(answer_data)
    
    # 3. Evaluate immediately (or in background)
    question = get_questions().find_one({"exam_id": exam_id, "question_number": q_num})
    
    result = {
        'semantic_similarity': 0,
        'concept_coverage': 0,
        'completeness': 0,
        'normalized_score': 0,
        'final_score': 0
    }
    
    if question:
        try:
            result = evaluator.evaluate_answer(
                transcribed_text,
                question.get('reference_answer', ''),
                question.get('key_concepts', []),
                max_marks=question.get('max_marks', 10)
            )
        except Exception as e:
            print(f"Evaluation Error: {e}")
    
    # 4. Save result
    result_data = {
        "exam_id": exam_id,
        "student_id": student_id,
        "question_number": q_num,
        **result,
        "evaluated_at": datetime.now()
    }
    get_results().insert_one(result_data)
    
    return jsonify({
        "message": "Answer submitted",
        "transcribed_text": transcribed_text,
        "score": result.get('final_score', 0)
    })

@bp.route('/transcribe', methods=['POST'])
def transcribe_audio():
    """Transcribe audio chunk for command processing or answer preview"""
    try:
        if 'audio' not in request.files:
            return jsonify({"error": "No audio file"}), 400
            
        audio = request.files['audio']
        
        # Save temp file
        temp_dir = os.path.join(os.getcwd(), 'temp_audio')
        os.makedirs(temp_dir, exist_ok=True)
        filename = f"temp_{datetime.now().timestamp()}.wav"
        path = os.path.join(temp_dir, filename)
        audio.save(path)
        
        # Get optional context fields from frontend
        exam_subject = request.form.get("exam_subject", "")
        exam_title = request.form.get("exam_title", "")
        exam_id = request.form.get("exam_id", "")
        q_num = request.form.get("question_number", "")
        
        # Transcribe using Whisper with context
        context_prompt = build_context_prompt(exam_subject, exam_title)
        raw_text = stt.transcribe(path, initial_prompt=context_prompt)
        
        # Post-process with fuzzy correction if exam context available
        key_concepts = []
        if exam_id and q_num:
            try:
                key_concepts = get_key_concepts_for_question(exam_id, int(q_num))
            except:
                pass
        text = correct_transcription(raw_text, key_concepts)
        
        # Cleanup
        try:
            os.remove(path)
        except:
            pass
            
        return jsonify({"text": text, "success": True})
    except Exception as e:
        print(f"Transcription error: {e}")
        return jsonify({"error": str(e)}), 500

@bp.route('/submit_answer_text', methods=['POST'])
def submit_answer_text():
    """Submit the confirmed text answer"""
    try:
        data = request.json
        print(f"[IN] Received Submission: {data}") # Debug log
        
        exam_id = data.get('exam_id')
        student_id = data.get('student_id')
        # Handle 0 or string conversion safely
        try:
            q_num = int(data.get('question_number'))
        except (ValueError, TypeError):
             print(f"[ERROR] Invalid question_number: {data.get('question_number')}")
             return jsonify({"error": "Invalid question number"}), 400

        answer_text = data.get('answer_text', '')
        is_rerecord = data.get('is_rerecord', False)
        
        # Validation: Allow 0 for index if needed, allow empty string
        if exam_id is None or student_id is None:
             print(f"[ERROR] Missing fields: exam_id={exam_id}, student_id={student_id}")
             return jsonify({"error": "Missing exam_id or student_id"}), 400

        # Duplicate answer prevention
        tracker_key = f"{student_id}:{exam_id}"
        if tracker_key not in _answered_tracker:
            _answered_tracker[tracker_key] = set()
        
        if q_num in _answered_tracker[tracker_key] and not is_rerecord:
            print(f"[WARN] Duplicate submission rejected: {tracker_key} Q{q_num}")
            return jsonify({"error": "Question already answered", "duplicate": True}), 400

        # Evaluate answer
        print(f"[EVAL] Evaluating Question {q_num} for Student {student_id}")
        question = get_questions().find_one({"exam_id": exam_id, "question_number": q_num})
        
        if not question:
            print(f"[ERROR] Question not found: {exam_id} Q{q_num}")
            # Continue anyway to save submission? Or fail? 
            # Better to save with 0 score.
            result = {
                'semantic_similarity': 0, 'concept_coverage': 0, 'completeness': 0, 
                'normalized_score': 0, 'final_score': 0, 'max_marks': 0, 'error': 'Question not found'
            }
        else:
            try:
                # Use semantic evaluator
                result = evaluator.evaluate_answer(
                    answer_text,
                    question.get('reference_answer', ''),
                    question.get('key_concepts', []),
                    max_marks=question.get('max_marks', 10)
                )
                print(f"[OK] Evaluation Result: {result}")
            except Exception as e:
                print(f"[ERROR] Eval error: {e}")
                result = {'final_score': 0, 'error': str(e)}

        # Save result
        result_data = {
            "exam_id": exam_id,
            "student_id": student_id,
            "question_number": q_num,
            "answer_text": answer_text,
            "evaluation": result,
            "submitted_at": datetime.now()
        }
        
        # Verify PyMongo serialization
        try:
              # If re-record, update existing result instead of inserting duplicate
              if is_rerecord:
                  get_results().delete_many({
                      "exam_id": exam_id,
                      "student_id": student_id,
                      "question_number": q_num,
                      "answer_text": {"$exists": True}
                  })
              get_results().insert_one(result_data)
              # Track answered question
              _answered_tracker[tracker_key].add(q_num)
              print("[OK] Saved to DB successfully")
        except Exception as e:
              print(f"[ERROR] DB Insert Error: {e}")
              return jsonify({"error": f"DB Error: {str(e)}"}), 500
        
        return jsonify({"success": True, "score": result.get('final_score', 0)})

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@bp.route('/audio/<filename>', methods=['GET'])
def get_audio(filename):
    """Serve TTS audio files"""
    try:
        from flask import send_file
        audio_dir = os.path.join(os.getcwd(), 'uploads', 'audio')
        path = os.path.join(audio_dir, filename)
        if not os.path.exists(path):
            return jsonify({"error": "Audio not found"}), 404
        return send_file(path)
    except Exception as e:
        return jsonify({"error": str(e)}), 404

@bp.route('/tts_alert', methods=['POST'])
def tts_alert():
    """Generate TTS audio for timer alerts and return the file"""
    try:
        from flask import send_file
        data = request.json
        text = data.get('text', '')
        alert_id = data.get('alert_id', 'alert')
        
        if not text:
            return jsonify({"error": "No text provided"}), 400
        
        audio_dir = os.path.join(os.getcwd(), 'uploads', 'audio')
        os.makedirs(audio_dir, exist_ok=True)
        filename = f"alert_{alert_id}.mp3"
        path = os.path.join(audio_dir, filename)
        
        # Generate if not already cached
        if not os.path.exists(path):
            tts.speak(text, path)
        
        if os.path.exists(path):
            return send_file(path)
        else:
            return jsonify({"error": "TTS generation failed"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500
