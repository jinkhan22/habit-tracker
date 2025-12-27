@echo off
echo ========================================
echo Habit Tracker Backend Setup
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo Failed to create virtual environment
    exit /b 1
)
echo Virtual environment created successfully!
echo.

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo Step 3: Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install dependencies
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo Step 4: Creating .env file...
if not exist .env (
    copy .env.example .env
    echo .env file created. Please update SECRET_KEY and other values!
) else (
    echo .env file already exists, skipping...
)
echo.

echo Step 5: Starting PostgreSQL with Docker...
docker-compose up -d
if %errorlevel% neq 0 (
    echo Failed to start Docker containers
    echo Please make sure Docker is running
    exit /b 1
)
echo PostgreSQL started successfully!
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file and update SECRET_KEY
echo 2. Run: alembic init alembic
echo 3. Configure alembic.ini and alembic/env.py
echo 4. Run: alembic revision --autogenerate -m "Initial models"
echo 5. Run: alembic upgrade head
echo 6. Start server: uvicorn app.main:app --reload
echo.
pause
