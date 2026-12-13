# personal_expense_tracker

## Personal Expense Tracker — Python + SQLite + HTML/CSS

Track daily spending: add an expense (amount, category, date, description), filter by month/category, and see **monthly + category-wise summaries** (e.g. Food ₹150, Travel ₹100, Shopping ₹500, Movie ₹200 → Total ₹950).

- **Python (Flask):** expense logic, routes, summary calculation (`app.py`, `db.py`)
- **SQLite:** stores transaction records (`expenses.db`, schema in `schema.sql`)
- **HTML/CSS:** webpage structure + design (`templates/index.html`, `static/style.css`)

Categories: Food, Travel, Shopping, Movie, Bills, Healthcare, Education, Other.

## Quick run (Windows)

```bat
cd personal-expense-tracker
run.bat
```

That creates `venv\`, installs `requirements.txt`, and starts the app. Open **http://127.0.0.1:5000**.

## Manual run

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Linux/macOS: `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python app.py`

First run seeds 4 sample expenses (₹950 total) so the summary is visible immediately — delete/edit them from the page anytime.

## Config (`.env`)

Edit `.env` (see `.env.example`): `HOST`, `PORT`, `SECRET_KEY`, `DATABASE_PATH=expenses.db`, `FLASK_DEBUG`.

## Features / routes

| Route | Purpose |
|---|---|
| `GET /` | Dashboard: summary cards, category bars, add form, filters, expense table |
| `POST /add` | Add expense |
| `POST /edit/<id>` | Update expense |
| `POST /delete/<id>` | Delete expense |
| `GET /api/expenses?month=YYYY-MM` | JSON: expenses + monthly summary |

## Files

```
app.py             Flask routes + validation
db.py              SQLite CRUD + monthly/category summary queries
config.py          loads .env, categories
templates/index.html
static/style.css
schema.sql         SQLite table reference
.env               local config (git-ignored)
requirements.txt
run.bat / run.sh   venv setup + run
```

## Interview line

> "I developed a Personal Expense Tracker using Python, SQLite, HTML, and CSS. It helps users record their daily expenses. I implemented expense categorization and monthly expense tracking. SQLite is used to store transaction records, and the application generates expense summaries."
