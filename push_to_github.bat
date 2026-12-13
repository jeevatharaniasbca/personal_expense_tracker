@echo off
REM Push Personal Expense Tracker to GitHub
REM Requested commands:
REM   echo "# personal_expense_tracker" >> README.md
REM   git init
REM   git add README.md
REM   git commit -m "first commit"
REM   git branch -M main
REM   git remote add origin https://github.com/jeevatharaniasbca/personal_expense_tracker.git
REM   git push -u origin main
REM Notes:
REM - README.md already starts with "# personal_expense_tracker", so the echo step is skipped.
REM - Uses "git add ." instead of only README.md so the full project is pushed.
REM   .gitignore excludes venv/, .env, expenses.db, __pycache__/.
REM - If push gives 403 Permission denied: you must be logged in as the repo owner
REM   (jeevatharaniasbca) or be added as a collaborator. Check with: gh auth status
cd /d "%~dp0"
echo --- GitHub auth ---
gh auth status
echo.
if not exist README.md echo # personal_expense_tracker >> README.md
git init
git add .
git rev-parse --verify HEAD >nul 2>&1
if %errorlevel%==0 (
    git commit -m "Update README"
) else (
    git commit -m "first commit"
)
git branch -M main
git remote add origin https://github.com/jeevatharaniasbca/personal_expense_tracker.git || git remote set-url origin https://github.com/jeevatharaniasbca/personal_expense_tracker.git
git remote -v
git push -u origin main
echo.
echo Done. If commit failed, set identity first:
echo   git config --global user.name "Your Name"
echo   git config --global user.email "you@example.com"
echo If push gave 403: login as jeevatharaniasbca (gh auth login) - see README / previous diagnosis.
pause
