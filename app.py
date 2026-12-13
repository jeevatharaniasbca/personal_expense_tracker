"""
Personal Expense Tracker - Python (Flask) + SQLite + HTML/CSS

Run:
    python app.py              -> http://127.0.0.1:5000
Shows: add expense, list/filter, category-wise + monthly summary, edit/delete.
"""
from datetime import date

from flask import Flask, abort, jsonify, redirect, render_template, request, url_for

import config
import db

app = Flask(__name__)
app.secret_key = config.SECRET_KEY
db.init_db()


def today_str():
    return date.today().isoformat()


def current_month():
    return date.today().strftime("%Y-%m")


def valid_expense(form):
    """Return (amount, category, description, date) or raise ValueError."""
    amount = float(form.get("amount") or 0)
    category = form.get("category") or "Other"
    description = (form.get("description") or "").strip()
    expense_date = form.get("date") or today_str()
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    if category not in config.CATEGORIES:
        raise ValueError("Invalid category")
    date.fromisoformat(expense_date)  # raises if invalid
    return amount, category, description, expense_date


@app.route("/")
def index():
    month = request.args.get("month") or current_month()
    category = request.args.get("category") or ""
    search = request.args.get("search") or ""
    expenses = db.get_expenses(month=month, category=category or None, search=search or None)
    summary = db.monthly_summary(month)
    return render_template(
        "index.html", expenses=expenses, summary=summary,
        categories=config.CATEGORIES, month=month, category=category,
        search=search, today=today_str(),
    )


@app.post("/add")
def add():
    try:
        amount, category, description, expense_date = valid_expense(request.form)
        db.add_expense(amount, category, description, expense_date)
    except (ValueError, TypeError):
        pass  # invalid input: return to home without saving
    return redirect(url_for("index", month=request.form.get("date", "")[:7] or current_month()))


@app.post("/edit/<int:expense_id>")
def edit(expense_id):
    if db.get_expense(expense_id) is None:
        abort(404)
    try:
        amount, category, description, expense_date = valid_expense(request.form)
        db.update_expense(expense_id, amount, category, description, expense_date)
    except (ValueError, TypeError):
        pass
    return redirect(url_for("index", month=request.form.get("date", "")[:7] or current_month()))


@app.post("/delete/<int:expense_id>")
def delete(expense_id):
    db.delete_expense(expense_id)
    return redirect(request.referrer or url_for("index"))


@app.get("/api/expenses")
def api_expenses():
    month = request.args.get("month") or current_month()
    return jsonify({
        "summary": db.monthly_summary(month),
        "expenses": db.get_expenses(month=month),
    })


if __name__ == "__main__":
    print(f"Personal Expense Tracker running at http://{config.HOST}:{config.PORT}")
    app.run(host=config.HOST, port=config.PORT, debug=config.FLASK_DEBUG)
