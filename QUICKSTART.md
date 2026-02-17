# Voice Exam System - Complete Setup Guide

## ✅ System Status

**Backend**: http://127.0.0.1:5000  
**Frontend**: http://localhost:5175

---

## 🚀 Quick Start

### 1. Initialize Admin Account (First Time Only)

```powershell
cd d:\ProjectsD\blind_Exam\backend
venv\Scripts\activate
python init_admin.py
```

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

### 2. Start Backend

```powershell
cd d:\ProjectsD\blind_Exam\backend
venv\Scripts\activate
venv\Scripts\python.exe app.py
```

### 3. Start Frontend

```powershell
cd d:\ProjectsD\blind_Exam\frontend
npm run dev
```

### 4. Open Application

Navigate to: **http://localhost:5175**

---

## 📋 Complete Workflow

### **Admin Workflow**

1. **Login** at http://localhost:5175/admin/login
   - Username: `admin`
   - Password: `admin123`

2. **Register Students**
   - Click "Register Student" tab
   - Enter student details (ID, name, email)
   - Upload 3-5 face images (different angles for better accuracy)
   - Click "Register Student"

3. **Create Exam**
   - Click "Create Exam" tab
   - Enter exam ID and title
   - Write instructions (will be read aloud to students)
   - Add questions with:
     - Question text
     - Reference answer (for AI evaluation)
     - Key concepts (comma-separated)
   - Click "Create Exam"

4. **View Results**
   - Click "View Results" tab
   - Select an exam
   - See detailed scores:
     - Semantic Similarity
     - Concept Coverage
     - Completeness
     - Final Score

### **Student Workflow**

1. **Login** at http://localhost:5175/student/login
   - Allow camera access
   - Click "Capture & Login"
   - System recognizes face and logs in

2. **Take Exam**
   - Click "START VOICE EXAM"
   - **Listen** to countdown (3, 2, 1)
   - **Listen** to instructions
   - **Listen** to each question (read aloud via TTS)
   - **Wait** for red "LISTENING" indicator
   - **Speak** your answer clearly
   - **Listen** to confirmation
   - System automatically moves to next question

3. **Complete Exam**
   - After last question, exam completes
   - Results are saved automatically

---

## 🎯 Features Implemented

### **Face Recognition**
- ✅ Multiple image registration (3-5 images)
- ✅ Average embedding for robustness
- ✅ Cosine similarity matching
- ✅ Threshold: 0.6 (60% similarity)

### **Voice Control**
- ✅ Text-to-Speech (Edge-TTS, Indian English voice)
- ✅ Speech-to-Text (Whisper base model)
- ✅ Automatic question reading
- ✅ Answer confirmation readback

### **AI Evaluation**
- ✅ Semantic similarity (SBERT)
- ✅ Concept coverage analysis
- ✅ Completeness scoring
- ✅ Weighted final score (50% semantic + 30% concepts + 20% completeness)

### **Admin Portal**
- ✅ Secure login
- ✅ Student registration with face images
- ✅ Exam creation with multiple questions
- ✅ Results viewing with detailed analytics

### **Student Portal**
- ✅ Face-based login
- ✅ Voice-only exam navigation
- ✅ Accessible UI (high contrast, large text)
- ✅ Real-time audio feedback

---

## 🔧 Troubleshooting

### Backend Won't Start
```powershell
# Reinstall dependencies
cd backend
venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend Won't Start
```powershell
# Clear cache and reinstall
cd frontend
rm -rf node_modules
npm install
npm run dev
```

### Face Not Recognized
- Ensure good lighting
- Upload 3-5 clear face images during registration
- Try different angles
- Lower threshold in `student_routes.py` (line 29) if needed

### MongoDB Connection Error
```powershell
# Start MongoDB service
mongod
```

---

## 📊 Database Collections

- `admins` - Admin accounts
- `students` - Student information
- `embeddings` - Face embeddings
- `exams` - Exam metadata
- `questions` - Exam questions
- `results` - Student answers and scores

---

## 🎨 UI Features

- **Dark Mode** - Reduced eye strain
- **High Contrast** - Yellow/Blue on dark background
- **Large Text** - Easy to read
- **Voice Feedback** - All actions confirmed audibly
- **Responsive** - Works on all screen sizes

---

## 📝 Notes

- First time SBERT model download: ~200MB
- Recommended: 3-5 face images per student
- Audio format: WAV (automatically converted)
- TTS Voice: en-IN-NeerjaNeural (Indian English Female)
- Whisper Model: base (faster, good accuracy)

---

## 🆘 Support

If you encounter issues:
1. Check MongoDB is running
2. Check both servers are running
3. Clear browser cache
4. Check console for errors
5. Verify camera/microphone permissions
