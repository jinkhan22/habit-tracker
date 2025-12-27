# ⚡ Quick Start - Run in 5 Minutes

## First Time Setup

### 1. Backend Setup (2 minutes)
```cmd
cd backend
setup.bat
python generate_secret_key.py
```
Copy the key to `.env` file.

### 2. Database Setup (1 minute)
```cmd
docker-compose up -d
alembic revision --autogenerate -m "Initial models"
alembic upgrade head
```

### 3. Frontend Setup (2 minutes)
```cmd
cd frontend
npm install
```

Edit `src/constants/config.js` - replace `localhost` with your computer's IP address.

---

## Run the App

### Option 1: Automated (Easiest)
Double-click `START_APP.bat`

### Option 2: Manual

**Terminal 1 - Backend:**
```cmd
cd backend
venv\Scripts\activate
docker-compose up -d
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```cmd
cd frontend
npx expo start
```

---

## Test It

1. Open http://localhost:8000/docs (backend)
2. Scan QR code with Expo Go app (frontend)
3. Register → Login → Create Habit → Mark Complete ✅

---

## Stop the App

Double-click `STOP_APP.bat` or:
```cmd
cd backend
docker-compose down
```

---

## Troubleshooting

**Can't connect to backend from phone?**
- Use your computer's IP, not "localhost"
- Make sure phone is on same WiFi
- Check Windows Firewall allows port 8000

**Database won't start?**
- Make sure Docker Desktop is running
- Run: `docker-compose restart`

**Module not found?**
- Backend: `pip install -r requirements.txt`
- Frontend: `npm install`

---

## Quick Links

- **Backend API**: http://localhost:8000/docs
- **Full Guide**: See `RUN_APP.md`
- **Testing**: See `frontend/TESTING.md`

---

**That's it! You're ready to go!** 🚀
