@echo off
echo ========================================
echo Running Habit Tracker Tests
echo ========================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

echo Running all tests...
echo.

REM Run tests with coverage
pytest app/tests/ -v --cov=app --cov-report=term-missing --cov-report=html

echo.
echo ========================================
echo Test Results
echo ========================================
echo.
echo Coverage report generated in htmlcov/index.html
echo.
pause
