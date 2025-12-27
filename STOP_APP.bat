@echo off
echo ========================================
echo Stopping Habit Tracker App
echo ========================================
echo.

echo Stopping PostgreSQL Database...
cd backend
docker-compose down
if %errorlevel% neq 0 (
    echo Warning: Failed to stop database
) else (
    echo Database stopped successfully!
)
cd ..
echo.

echo ========================================
echo App Stopped
echo ========================================
echo.
echo Note: Backend and Frontend terminal windows
echo need to be closed manually (Ctrl+C or close window)
echo.
pause
