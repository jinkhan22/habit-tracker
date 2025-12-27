@echo off
REM Quick test run without coverage
call venv\Scripts\activate.bat
pytest app/tests/ -v
pause
