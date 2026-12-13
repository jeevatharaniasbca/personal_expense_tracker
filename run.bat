@echo off
REM Personal Expense Tracker - one-click setup + run (Windows)
cd /d "%~dp0"
if not exist venv (
    echo Creating virtual environment venv...
    python -m venv venv
)
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Starting app... open http://127.0.0.1:5000 in your browser
python app.py
pause
