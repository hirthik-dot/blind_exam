# 🚀 Blind Exam — Setup & Deployment Guide

## 📁 Project Structure

```
blind_Exam/
├── backend/          # Flask API (Python)
│   ├── .env          # Backend secrets (MONGO_URI, FRONTEND_URL)
│   └── app.py        # Entry point (port 5000)
├── frontend/         # React + Vite
│   ├── .env.local        # Local dev  → http://localhost:5000
│   ├── .env.production   # Production → Cloudflare Tunnel URL
│   └── src/api/axios.js  # Centralized API instance
└── SETUP_GUIDE.md
```

---

## 1️⃣ Local Development (Your Machine)

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python app.py                # Starts on http://localhost:5000
```

### Frontend
```bash
cd frontend
npm install
npm run dev                  # Starts on http://localhost:5173
```

**How it works:** Vite loads `.env.local` → sets `VITE_API_URL=http://localhost:5000` → all API calls go to your local Flask.

---

## 2️⃣ Teammate's Cloudflare Tunnel Setup

Your teammate runs the Flask backend on her laptop and exposes it via Cloudflare Tunnel so it's accessible from the internet.

### One-Time Setup (Teammate's Machine)

1. **Install cloudflared:**
   ```bash
   # Windows (winget)
   winget install --id Cloudflare.cloudflared

   # macOS
   brew install cloudflared

   # Linux
   curl -L https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -o cloudflared
   chmod +x cloudflared
   sudo mv cloudflared /usr/local/bin/
   ```

2. **Login to Cloudflare (one-time):**
   ```bash
   cloudflared tunnel login
   ```

3. **Create a permanent tunnel:**
   ```bash
   cloudflared tunnel create blind-exam
   ```
   This outputs a **Tunnel ID** (e.g., `abc123de-f456-...`).

4. **Create config file** (`~/.cloudflared/config.yml`):
   ```yaml
   tunnel: <TUNNEL_ID>
   credentials-file: ~/.cloudflared/<TUNNEL_ID>.json

   ingress:
     - hostname: blind-exam.yourdomain.com
       service: http://localhost:5000
     - service: http_status:404
   ```

5. **Route DNS:**
   ```bash
   cloudflared tunnel route dns blind-exam blind-exam.yourdomain.com
   ```

6. **Start the tunnel:**
   ```bash
   # Start Flask
   python app.py

   # In another terminal
   cloudflared tunnel run blind-exam
   ```

### Quick Tunnel (No Domain Needed)
For testing without a custom domain:
```bash
cloudflared tunnel --url http://localhost:5000
```
This gives a temporary URL like `https://random-words.trycloudflare.com`. Note: this URL changes every time.

---

## 3️⃣ Connect Frontend to Tunnel (Testing Locally)

To test your local frontend against the teammate's tunnel backend:

1. Edit `frontend/.env.local`:
   ```
   VITE_API_URL=https://blind-exam.yourdomain.com
   ```
2. Restart Vite: `npm run dev`
3. Your local frontend now talks to the remote backend

**To switch back to your own backend:** change `VITE_API_URL` back to `http://localhost:5000`.

---

## 4️⃣ Deploy to Vercel (Production)

### First-Time Setup

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Centralize API config with env vars"
   git push origin main
   ```

2. **Create Vercel project:**
   - Go to [vercel.com](https://vercel.com) → Import your GitHub repo
   - Framework: **Vite**
   - Root Directory: `frontend`
   - Build Command: `npm run build`
   - Output Directory: `dist`

3. **Set environment variable in Vercel:**
   - Go to Project → Settings → Environment Variables
   - Add: `VITE_API_URL` = `https://blind-exam.yourdomain.com` (your tunnel URL)

4. **Redeploy** for the env var to take effect.

### Auto-Deploy Workflow
After initial setup, every `git push` to `main` triggers auto-deployment:
```bash
# Make changes locally, test with localhost
git add .
git commit -m "Your changes"
git push origin main
# Vercel auto-deploys with the production VITE_API_URL
```

---

## 5️⃣ Backend CORS Config

The Flask backend (`backend/app.py`) is configured to accept requests from:
- `http://localhost:5173` (Vite local dev)
- `http://localhost:5174` (Vite fallback port)
- `http://127.0.0.1:5173`
- Whatever URL is in `FRONTEND_URL` env var

### For production, set `FRONTEND_URL` in `backend/.env`:
```bash
FRONTEND_URL=https://your-vercel-app.vercel.app
```

---

## 🔧 Environment Variables Summary

| Variable | Where | Value |
|----------|-------|-------|
| `VITE_API_URL` | `frontend/.env.local` | `http://localhost:5000` |
| `VITE_API_URL` | `frontend/.env.production` | `https://blind-exam.yourdomain.com` |
| `VITE_API_URL` | Vercel Dashboard | `https://blind-exam.yourdomain.com` |
| `FRONTEND_URL` | `backend/.env` | `https://your-vercel-app.vercel.app` |
| `MONGO_URI` | `backend/.env` | Your MongoDB connection string |
| `SECRET_KEY` | `backend/.env` | Your secret key |

---

## ⚡ Quick Reference

| Task | Command |
|------|---------|
| Start backend | `cd backend && python app.py` |
| Start frontend (local) | `cd frontend && npm run dev` |
| Build for production | `cd frontend && npm run build` |
| Start tunnel (quick) | `cloudflared tunnel --url http://localhost:5000` |
| Start tunnel (permanent) | `cloudflared tunnel run blind-exam` |
