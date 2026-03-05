# HTML Frontend - How to Run

## Overview

This is a **plain HTML + vanilla JavaScript + Tailwind CSS (CDN)** frontend for the Voice Exam System. No React, no npm, no build tools required.

---

## Prerequisites

1. **Backend server** must be running on `http://localhost:5000`
2. A **modern web browser** (Chrome or Edge recommended for speech recognition)
3. **Webcam** for face login / student registration
4. **Microphone** for voice exam features

---

## Quick Start

### Step 1: Start the Backend

```bash
cd backend
python app.py
```

> Make sure the backend is running at **http://localhost:5000** before opening the frontend.

### Step 2: Open the Frontend

Simply open the `index.html` file in your browser:

- **Option A**: Double-click `html-frontend/index.html` to open in your default browser
- **Option B**: Right-click → Open with → Chrome / Edge
- **Option C**: Use a local HTTP server (recommended for best compatibility):

```bash
# Using Python
cd html-frontend
python -m http.server 8080
# Then open http://localhost:8080 in your browser

# Using Node.js (if available)
npx serve html-frontend
```

> **Note**: Using a local server (Option C) is recommended because some browsers restrict webcam/microphone access for `file://` URLs.

---

## Pages

| File                    | Description                                       | URL Path          |
|-------------------------|---------------------------------------------------|-------------------|
| `index.html`            | Home page with Student & Admin portal cards       | `/`               |
| `admin-login.html`      | Admin login form                                  | `/admin-login`    |
| `admin-dashboard.html`  | Admin dashboard with tabs (Register, Exam, etc.)  | `/admin-dashboard`|
| `student-login.html`    | Student face login with webcam                    | `/student-login`  |
| `student-exam.html`     | Voice-controlled exam page                        | `/student-exam`   |
| `exam-page.html`        | Standalone demo exam (hardcoded EXAM001/GUEST)    | `/exam-page`      |

---

## Page Flow

```
index.html
├── student-login.html → student-exam.html → index.html (after completion)
└── admin-login.html → admin-dashboard.html → index.html (on logout)
```

---

## API Endpoints Used

All API calls use `fetch()` pointing to `http://localhost:5000`:

### Admin APIs
| Method | Endpoint                       | Used In               |
|--------|--------------------------------|-----------------------|
| POST   | `/api/admin/login`             | admin-login.html      |
| GET    | `/api/admin/stats`             | admin-dashboard.html  |
| POST   | `/api/admin/register_student`  | admin-dashboard.html  |
| POST   | `/api/admin/extract_embedding` | admin-dashboard.html  |
| POST   | `/api/admin/create_exam`       | admin-dashboard.html  |
| POST   | `/api/admin/assign_exam`       | admin-dashboard.html  |
| GET    | `/api/admin/recent_results`    | admin-dashboard.html  |

### Student APIs
| Method | Endpoint                                        | Used In            |
|--------|--------------------------------------------------|--------------------|
| POST   | `/api/student/face_login`                        | student-login.html |
| GET    | `/api/exam/list?student_id=<id>`                 | student-exam.html  |
| GET    | `/api/exam/<exam_id>/questions`                  | student-exam.html  |
| GET    | `/api/exam/get_question/<exam_id>/<q_number>`    | student-exam.html  |
| POST   | `/api/exam/transcribe`                           | student-exam.html  |
| POST   | `/api/exam/submit_answer_text`                   | student-exam.html  |
| POST   | `/api/exam/submit_answer`                        | exam-page.html     |

---

## Session Management

- **Admin session**: Stored in `sessionStorage` (cleared on tab close)
- **Student session**: Stored in `localStorage` (persists across tabs)

---

## CORS

Make sure your backend allows CORS from the frontend origin. If opening via `file://`, the backend should allow all origins. If using a local server, ensure `http://localhost:8080` (or your port) is allowed.

The backend `config.py` typically has:
```python
CORS(app, resources={r"/api/*": {"origins": "*"}})
```

---

## Troubleshooting

| Issue                           | Solution                                                           |
|---------------------------------|--------------------------------------------------------------------|
| Camera/Mic not working          | Use Chrome/Edge, serve via HTTP (not file://), allow permissions   |
| API calls failing               | Ensure backend is running on http://localhost:5000                 |
| CORS errors                     | Check backend CORS config allows your origin                      |
| Speech recognition not working  | Use Chrome or Edge (Firefox doesn't support Web Speech API)       |
| Admin dashboard redirects       | Login first via admin-login.html                                  |
