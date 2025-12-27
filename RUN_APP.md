# 🚀 Run the Habit Tracker App

## Quick Start Guide

Follow these steps to run your complete habit tracker app!

---

## Prerequisites Check

Before starting, make sure you have:
- [ ] Python 3.11+ installed
- [ ] Node.js 18+ installed
- [ ] Docker Desktop installed and running
- [ ] Git installed (optional)

---

## Step 1: Start the Backend (5 minutes)

### 1.1 Open Terminal/Command Prompt

Navigate to the backend directory:
```cmd
cd backend
```

### 1.2 Set Up Backend (First Time Only)

**Option A: Automated Setup (Recommended)**
```cmd
setup.bat
```

**Option B: Manual Setup**
```cmd
REM Create virtual environment
python -m venv venv

REM Activate virtual environment
venv\Scripts\activate

REM Install dependencies
pip install -r requirements.txt

REM Copy environment file
copy .env.example .env
```

### 1.3 Generate SECRET_KEY (First Time Only)

```cmd
python generate_secret_key.py
```

Copy the generated key and paste it into `.env` file:
```
SECRET_KEY=your_generated_key_here
```

### 1.4 Start PostgreSQL Database

```cmd
docker-compose up -d
```

**Verify it's running:**
```cmd
docker-compose ps
```

You should see `habit-db` running on port 5432.

### 1.5 Run Database Migrations (First Time Only)

```cmd
alembic revision --autogenerate -m "Initial models"
alembic upgrade head
```

### 1.6 Start Backend Server

```cmd
REM Make sure venv is activated
venv\Scripts\activate

REM Start server
uvicorn app.main:app --reload
```

**Success indicators:**
- Server starts on http://localhost:8000
- No error messages
- You see "Application started successfully"

**Test it:**
Open browser to http://localhost:8000/docs
- You should see Swagger API documentation

---

## Step 2: Start the Frontend (5 minutes)

### 2.1 Open New Terminal/Command Prompt

Keep the backend terminal running! Open a NEW terminal.

Navigate to frontend directory:
```cmd
cd frontend
```

### 2.2 Install Dependencies (First Time Only)

```cmd
npm install
```

This will take 2-3 minutes.

### 2.3 Configure API URL

**IMPORTANT:** Edit `src/constants/config.js`

Find your computer's IP address:
```cmd
ipconfig
```

Look for "IPv4 Address" (usually starts with 192.168 or 10.0)

Update the file:
```javascript
export const API_URL = __DEV__ 
  ? 'http://192.168.1.100:8000'  // Replace with YOUR IP
  : 'https://your-production-api.com';
```

**Why not localhost?**
- Physical devices can't access "localhost"
- Use your computer's IP address instead

### 2.4 Start Expo

```cmd
npx expo start
```

**Success indicators:**
- Metro bundler starts
- QR code appears
- No error messages

---

## Step 3: Run the App

You have 3 options:

### Option A: iOS Simulator (Mac only)
Press `i` in the terminal

### Option B: Android Emulator
1. Start Android Studio
2. Open AVD Manager
3. Start an emulator
4. Press `a` in the terminal

### Option C: Physical Device (Recommended)
1. Install "Expo Go" app from App Store or Play Store
2. Scan the QR code with your camera (iOS) or Expo Go app (Android)
3. Make sure your phone is on the same WiFi network as your computer

---

## Step 4: Test the App

### 4.1 Register a User
1. App opens to Login screen
2. Tap "Don't have an account? Register"
3. Enter email: `test@example.com`
4. Enter password: `test123`
5. Confirm password: `test123`
6. Tap "Register"
7. ✓ Should show success and redirect to Login

### 4.2 Login
1. Enter email: `test@example.com`
2. Enter password: `test123`
3. Tap "Login"
4. ✓ Should navigate to Home screen

### 4.3 Create a Habit
1. Tap the + button (bottom right)
2. Enter name: "Morning Exercise"
3. Select category: "Fitness"
4. Choose a color and icon
5. Tap "Create Habit"
6. ✓ Should see habit in list

### 4.4 Mark Complete
1. Tap the checkbox on the habit
2. ✓ Should show success message
3. ✓ Stats should update (1/1, 100%)
4. ✓ Feel haptic feedback

### 4.5 View Details
1. Tap on the habit (not checkbox)
2. ✓ Should see habit details
3. ✓ Should see statistics
4. ✓ Should see calendar

### 4.6 Check Analytics
1. Tap Analytics tab
2. ✓ Should see charts
3. ✓ Should see stats cards

### 4.7 Check Settings
1. Tap Settings tab
2. ✓ Should see profile
3. ✓ Should see preferences

---

## Troubleshooting

### Backend Issues

**Problem: Port 5432 already in use**
```cmd
REM Stop local PostgreSQL or change port in docker-compose.yml
docker-compose down
```

**Problem: Module not found**
```cmd
REM Make sure venv is activated
venv\Scripts\activate
pip install -r requirements.txt
```

**Problem: Database connection failed**
```cmd
REM Check if Docker is running
docker-compose ps

REM Restart database
docker-compose restart
```

**Problem: Alembic errors**
```cmd
REM Reset migrations
alembic downgrade base
alembic upgrade head
```

### Frontend Issues

**Problem: Can't connect to backend**
- Make sure backend is running on http://localhost:8000
- Use your computer's IP address, not "localhost"
- Check firewall isn't blocking port 8000
- Make sure phone is on same WiFi network

**Problem: Module not found**
```cmd
REM Clear cache and reinstall
rm -rf node_modules
npm install
npx expo start -c
```

**Problem: Expo won't start**
```cmd
REM Clear cache
npx expo start -c

REM Or reinstall Expo CLI
npm install -g expo-cli
```

**Problem: App crashes on start**
- Check Metro bundler terminal for errors
- Make sure all dependencies are installed
- Try clearing cache: `npx expo start -c`

### Network Issues

**Problem: Can't reach API from phone**
1. Find your computer's IP:
   ```cmd
   ipconfig
   ```
2. Update `src/constants/config.js` with that IP
3. Make sure Windows Firewall allows port 8000:
   - Open Windows Defender Firewall
   - Click "Advanced settings"
   - Click "Inbound Rules"
   - Click "New Rule"
   - Select "Port", click Next
   - Enter 8000, click Next
   - Allow the connection
   - Apply to all profiles
   - Name it "Habit Tracker Backend"

---

## Quick Commands Reference

### Backend
```cmd
cd backend
venv\Scripts\activate
docker-compose up -d
uvicorn app.main:app --reload
```

### Frontend
```cmd
cd frontend
npx expo start
```

### Stop Everything
```cmd
REM Stop backend (Ctrl+C in backend terminal)
REM Stop frontend (Ctrl+C in frontend terminal)
REM Stop database
cd backend
docker-compose down
```

---

## Development Workflow

### Daily Startup
1. Open terminal 1: Start backend
   ```cmd
   cd backend
   venv\Scripts\activate
   docker-compose up -d
   uvicorn app.main:app --reload
   ```

2. Open terminal 2: Start frontend
   ```cmd
   cd frontend
   npx expo start
   ```

3. Open app on device/simulator

### Making Changes
- Backend: Save file → Server auto-reloads
- Frontend: Save file → App auto-reloads
- Database: Run migrations if models change

### Stopping
1. Ctrl+C in both terminals
2. Stop database: `docker-compose down`

---

## Success Checklist

- [ ] Backend running on http://localhost:8000
- [ ] Database running (docker-compose ps shows habit-db)
- [ ] Frontend Metro bundler running
- [ ] Can access http://localhost:8000/docs
- [ ] Can register a user
- [ ] Can login
- [ ] Can create a habit
- [ ] Can mark habit complete
- [ ] Can view analytics
- [ ] Can access settings

**If all checked, you're ready to develop!** ✅

---

## Next Steps

Once everything is running:
1. ✅ Test all features
2. ✅ Create multiple habits
3. ✅ Track completions
4. ✅ View analytics
5. ✅ Explore settings
6. 🚀 Start customizing!

---

## Getting Help

### Check Logs
- Backend: Look at terminal where uvicorn is running
- Frontend: Look at Metro bundler terminal
- Database: `docker-compose logs postgres`

### Common Commands
```cmd
REM Backend health check
curl http://localhost:8000/health

REM Check database
docker exec -it habit-db psql -U postgres -d habittracker

REM View backend logs
REM (just look at the terminal)

REM Clear frontend cache
npx expo start -c
```

---

## 🎉 You're Ready!

Your complete habit tracker app should now be running!

**Backend**: http://localhost:8000
**Frontend**: On your device/simulator
**Database**: PostgreSQL in Docker

**Happy coding!** 🚀
