╔══════════════════════════════════════════════╗
║   BLIND EXAM - Cloudflare Tunnel Guide       ║
║   For: Teammate Running the Backend           ║
╚══════════════════════════════════════════════╝

Hi! This folder helps you expose the Flask backend
from your laptop so it's accessible on the internet.

════════════════════════════════════════════════
  ONE-TIME SETUP (do this once, ~5 minutes)
════════════════════════════════════════════════

  STEP 1: Install cloudflared
  ─────────────────────────────
  Windows:  Double-click install.bat
  Mac:      Run: brew install cloudflared
  Linux:    Run: bash install.sh

  STEP 2: Copy credential files
  ─────────────────────────────
  Your partner gave you 2 files:
    • A .json file (looks like: a1b2c3d4-xxxx-xxxx.json)
    • config.yml

  Copy BOTH files to:
    Windows:  C:\Users\YOUR-NAME\.cloudflared\
    Mac:      ~/.cloudflared/
    Linux:    ~/.cloudflared/

  STEP 3: Update config.yml
  ─────────────────────────────
  Open config.yml and update the credentials-file path
  to match YOUR username:

    credentials-file: C:\Users\YOUR-NAME\.cloudflared\a1b2c3d4-xxxx.json
                              ^^^^^^^^^^^
                              Change this!

════════════════════════════════════════════════
  DAILY USE (2 commands, every time)
════════════════════════════════════════════════

  COMMAND 1: Start Flask backend
  ─────────────────────────────
    cd backend
    python app.py

    (Should say: Running on http://0.0.0.0:5000)

  COMMAND 2: Start the tunnel
  ─────────────────────────────
    Windows:  Double-click start-tunnel.bat
    Mac:      ./start-tunnel.sh
    Linux:    ./start-tunnel.sh

    (The tunnel URL will be displayed in the output)

  DONE! The backend is now live on the internet.
  Keep both terminals open while working.

════════════════════════════════════════════════
  WHERE IS THE BACKEND URL?
════════════════════════════════════════════════

  If using a named tunnel with a custom domain:
    https://blind-exam.yourdomain.com

  If using a quick tunnel (no config.yml):
    The URL is printed when cloudflared starts, e.g.:
    https://random-words-here.trycloudflare.com

  Share this URL with your partner so they can
  set it as VITE_API_URL in the frontend.

════════════════════════════════════════════════
  TROUBLESHOOTING
════════════════════════════════════════════════

  Problem: "cloudflared: command not found"
  Fix:     Close and reopen your terminal after install.
           Or reinstall: run install.bat / install.sh

  Problem: "failed to connect to origin"
  Fix:     Start Flask FIRST (python app.py),
           THEN start the tunnel.

  Problem: "tunnel credentials file not found"
  Fix:     Check that the .json file is in
           C:\Users\YOUR-NAME\.cloudflared\
           and config.yml points to the right path.

  Problem: "connection refused" or timeout
  Fix:     Make sure Flask says "Running on port 5000".
           Try visiting http://localhost:5000 in browser.

  Problem: Frontend says "CORS error"
  Fix:     Tell your partner to add your Vercel URL
           to FRONTEND_URL in backend/.env

════════════════════════════════════════════════
  STOPPING
════════════════════════════════════════════════

  To stop:
    1. Press Ctrl+C in the tunnel terminal
    2. Press Ctrl+C in the Flask terminal

  The backend goes offline when you stop either one.

════════════════════════════════════════════════
