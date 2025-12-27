@echo off
echo ========================================
echo Habit Tracker - Quick Start
echo ========================================
echo.

REM Check if we're in the right directory
if not exist "backend" (
    echo Error: backend directory not found!
    echo Please run this script from the project root directory.
    pause
    exit /b 1
)

if not exist "frontend" (
    echo Error: frontend directory not found!
    echo Please run this script from the project root directory.
    pause
    exit /b 1
)

echo Step 1: Starting PostgreSQL Database...
cd backend
docker-compose up -d
if %errorlevel% neq 0 (
    echo Failed to start database. Make sure Docker Desktop is running.
    pause
    exit /b 1
)
echo Database started successfully!
echo.

echo Step 2: Starting Backend Server...
echo Opening new window for backend...
start "Habit Tracker Backend" cmd /k "cd /d %CD% && venv\Scripts\activate && uvicorn app.main:app --reload"
cd ..
echo.

echo Step 3: Starting Frontend...
echo Opening new window for frontend...
start "Habit Tracker Frontend" cmd /k "cd /d %CD%\frontend && npx expo start"
echo.

echo ========================================
echo Startup Complete!
echo ========================================
echo.
echo Backend: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Frontend: Check the Expo window for QR code
echo.
echo Two new windows have opened:
echo 1. Backend Server (uvicorn)
echo 2. Frontend (Expo)
echo.
echo To stop the app:
echo 1. Close both terminal windows
echo 2. Run: cd backend && docker-compose down
echo.
echo Happy coding!
echo.
pause
