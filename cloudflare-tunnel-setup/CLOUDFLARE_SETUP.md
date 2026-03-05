# ☁️ Cloudflare Tunnel Setup — Complete Guide

> This guide sets up a **permanent Cloudflare Tunnel** so your teammate can run the Flask backend on her laptop and make it accessible from anywhere (including your Vercel-hosted frontend).

---

## 🧑‍💻 Who Does What?

| Step | YOU (one-time setup) | YOUR TEAMMATE (daily use) |
|------|---------------------|--------------------------|
| 1 | Install cloudflared | Install cloudflared |
| 2 | Create Cloudflare account & login | — |
| 3 | Create tunnel & get credentials | — |
| 4 | Send her: credentials JSON + config.yml + scripts | Copy files to her `.cloudflared` folder |
| 5 | Update `.env.production` with tunnel URL | Run Flask + tunnel daily |

---

## Part 1: YOUR Setup (One-Time)

### Step 1: Install cloudflared

**Windows:**
```powershell
winget install --id Cloudflare.cloudflared
```
Or run `install.bat` from this folder.

**macOS:**
```bash
brew install cloudflared
```

**Linux (Debian/Ubuntu):**
```bash
curl -L https://pkg.cloudflare.com/cloudflared-stable-linux-amd64.deb -o cloudflared.deb
sudo dpkg -i cloudflared.deb
```

### Step 2: Login to Cloudflare

```bash
cloudflared tunnel login
```

- This opens your browser → sign in to Cloudflare (free account is fine)
- Select any domain (or add one — even a free `.workers.dev` works)
- A `cert.pem` file is saved to `~/.cloudflared/` (Windows: `C:\Users\<YOU>\.cloudflared\`)

### Step 3: Create the Tunnel

```bash
cloudflared tunnel create blind-exam-backend
```

This outputs something like:
```
Tunnel credentials written to C:\Users\<YOU>\.cloudflared\a1b2c3d4-e5f6-7890-abcd-ef1234567890.json
Created tunnel blind-exam-backend with id a1b2c3d4-e5f6-7890-abcd-ef1234567890
```

**⚡ Save that Tunnel ID!** You'll need it in the next step.

### Step 4: Create the Config File

1. Copy `config.yml.template` from this folder to `~/.cloudflared/config.yml`
2. Replace the placeholders with your actual Tunnel ID:

```yaml
tunnel: a1b2c3d4-e5f6-7890-abcd-ef1234567890
credentials-file: C:\Users\<YOU>\.cloudflared\a1b2c3d4-e5f6-7890-abcd-ef1234567890.json

ingress:
  - service: http://localhost:5000
```

### Step 5: (Optional) Route a Custom Domain

If you have a domain on Cloudflare:
```bash
cloudflared tunnel route dns blind-exam-backend api.yourdomain.com
```

If you **don't have a domain**, skip this — your tunnel URL will be:
```
https://blind-exam-backend.cfargotunnel.com
```
Or use a quick tunnel (temporary URL):
```bash
cloudflared tunnel --url http://localhost:5000
```

### Step 6: Test It

```bash
# Terminal 1: Start Flask
cd backend
python app.py

# Terminal 2: Start tunnel
cloudflared tunnel --config ~/.cloudflared/config.yml run blind-exam-backend
```

Visit the tunnel URL — you should see `{"message": "AI Exam System Backend Running", "status": "OK"}`.

### Step 7: Update Your Frontend

1. **`.env.production`**: Set `VITE_API_URL` to your tunnel URL
2. **Vercel Dashboard**: Set `VITE_API_URL` environment variable to the same URL
3. **`backend/.env`**: Set `FRONTEND_URL` to your Vercel app URL

---

## Part 2: Package for Your Teammate

### Files She Needs

Send your teammate these files (via USB, email, Google Drive, etc.):

| File | Source Location | What It Is |
|------|----------------|-----------|
| `<TUNNEL_ID>.json` | `~/.cloudflared/<TUNNEL_ID>.json` | Tunnel credentials (secret!) |
| `config.yml` | The one you created in Step 4 | Tunnel configuration |
| `start-tunnel.bat` | This folder | Windows start script |
| `start-tunnel.sh` | This folder | Mac/Linux start script |
| `install.bat` or `install.sh` | This folder | Installer script |
| `README.txt` | This folder | Simple instructions |

### What She Needs to Edit

In the `config.yml`, update the `credentials-file` path to match HER username:
```yaml
# Change this line to match her Windows username:
credentials-file: C:\Users\HER-USERNAME\.cloudflared\a1b2c3d4-e5f6-7890-abcd-ef1234567890.json
```

---

## Part 3: TEAMMATE's Setup (One-Time — 3 Steps)

### Step 1: Install cloudflared
Run `install.bat` (Windows) or `install.sh` (Mac/Linux).

### Step 2: Copy Files
Copy these two files to her `.cloudflared` folder:
- **Windows**: `C:\Users\<HER-NAME>\.cloudflared\`
- **Mac/Linux**: `~/.cloudflared/`

Files to copy:
1. `<TUNNEL_ID>.json` (credentials)
2. `config.yml` (with HER path updated)

### Step 3: Verify
```bash
cloudflared tunnel list
```
Should show `blind-exam-backend`.

---

## Part 4: TEAMMATE's Daily Use (2 Commands)

### Terminal 1: Start Flask
```bash
cd backend
python app.py
```

### Terminal 2: Start Tunnel
Double-click `start-tunnel.bat` (Windows) or run `./start-tunnel.sh` (Mac/Linux).

That's it! The backend is now live at the tunnel URL.

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| `cloudflared: command not found` | Restart terminal after installing, or add to PATH |
| `failed to connect to origin` | Make sure Flask is running FIRST (`python app.py`) |
| `tunnel credentials file not found` | Check the path in `config.yml` matches actual file location |
| `connection refused` | Ensure Flask is on port 5000: `app.run(port=5000)` |
| `CORS error` in browser | Set `FRONTEND_URL` in `backend/.env` to your Vercel URL |
| Tunnel URL changed | Quick tunnels change every time; use named tunnel for permanent URL |

---

## 🔐 Security Notes

- **Never commit** the `.json` credentials file or `cert.pem` to git
- The tunnel credentials give full access to your tunnel — share only with trusted teammates
- Your MongoDB URI in `backend/.env` should also never be committed (already in `.gitignore`)
