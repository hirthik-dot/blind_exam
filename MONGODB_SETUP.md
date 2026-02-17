# MongoDB Setup for Voice Exam System

## Issue: MongoDB Not Running

The error `[WinError 10061] No connection could be made because the target machine actively refused it` means MongoDB is not running.

## Solution Options:

### **Option 1: Start MongoDB as a Service (Recommended)**

If MongoDB is installed as a Windows service:

```powershell
# Start MongoDB service
net start MongoDB
```

### **Option 2: Start MongoDB Manually**

If MongoDB is installed but not as a service:

```powershell
# Navigate to MongoDB bin directory (adjust path if needed)
cd "C:\Program Files\MongoDB\Server\7.0\bin"

# Start MongoDB
mongod --dbpath "C:\data\db"
```

**Note**: You may need to create the data directory first:
```powershell
mkdir C:\data\db
```

### **Option 3: Install MongoDB (If Not Installed)**

1. Download MongoDB Community Server from: https://www.mongodb.com/try/download/community
2. Install with default settings
3. MongoDB will start automatically as a service

---

## Alternative: Use In-Memory Database (No MongoDB Required)

If you can't install MongoDB, I can modify the system to use SQLite instead. Let me know if you'd like this option.

---

## After MongoDB is Running:

1. **Initialize Admin Account**:
   ```powershell
   cd d:\ProjectsD\blind_Exam\backend
   venv\Scripts\activate
   python init_admin.py
   ```

2. **Start Backend** (if not already running):
   ```powershell
   venv\Scripts\python.exe app.py
   ```

3. **Open Application**:
   http://localhost:5175

---

## Quick Test if MongoDB is Running:

```powershell
# Try connecting to MongoDB
mongo
# or
mongosh
```

If you see a MongoDB shell, it's running!
