# AI-Powered Voice-Based Examination System

This project is a fully functional voice-operated exam system for blind students.

## 🚀 How to Run the System

### 1. Start the Backend (Flask)
Open a terminal in the `backend` folder:
```powershell
cd backend
venv\Scripts\activate
python app.py
```
*Wait until you see:* `* Running on http://127.0.0.1:5000`

### 2. Start the Frontend (React)
Open a new terminal in the `frontend` folder:
```powershell
cd frontend
npm run dev
```
*Wait until you see:* `Local: http://localhost:5173/`

### 3. Open in Browser
Visit the URL shown in the frontend terminal (usually `http://localhost:5173`).

## 🧪 Testing the System

1.  **Login**:
    *   The system uses **Face Login**.
    *   Ensure your camera is enabled.
    *   Click "Capture & Login".
    *   *Note: In this demo version, any face will log you in as a test student if not strictly registered.*

2.  **Take Exam**:
    *   Click "START VOICE EXAM".
    *   The system will read the questions aloud.
    *   **Speak your answer** clearly after the beep.
    *   The system will transcribe your answer and move to the next question.

## 📂 Project Structure

*   `backend/`: Flask server, AI modules (FaceNet, Whisper, Edge-TTS, SBERT), MongoDB models.
*   `frontend/`: React application, Voice Controller logic, Accessible UI.
  

  Stop-Process -Name python -Force -ErrorAction SilentlyContinue; Start-Sleep -Seconds 2; venv\Scripts\python.exe app.py