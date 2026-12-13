"""SQLite layer: Python logic here, SQLite stores expense records."""
import sqlite3
from datetime import date

import config

SCHEMA = """
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL CHECK (amount > 0),
    category TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    date TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


def get_connection():
    conn = sqlite3.connect(config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(seed_if_empty=True):
    conn = get_connection()
    conn.execute(SCHEMA)
    conn.commit()
    count = conn.execute("SELECT COUNT(*) AS c FROM expenses").fetchone()["c"]
    conn.close()
    if seed_if_empty and count == 0:
        today = date.today()
        sample = [
            (150, "Food", "Lunch", today.replace(day=min(2, today.day))),
            (100, "Travel", "Bus fare", today.replace(day=min(2, today.day))),
            (500, "Shopping", "Clothes", today.replace(day=min(3, today.day))),
            (200, "Movie", "Movie ticket", today.replace(day=min(4, today.day))),
        ]
        for amount, category, desc, d in sample:
            add_expense(amount, category, desc, d.isoformat())
        print("[DB] Seeded sample expenses (Food 150, Travel 100, Shopping 500, Movie 200)")


def add_expense(amount, category, description, expense_date):
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)",
        (float(amount), category, description, expense_date),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


def get_expenses(month=None, category=None, search=None):
    sql = "SELECT * FROM expenses WHERE 1=1"
    params = []
    if month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(month)
    if category:
        sql += " AND category = ?"
        params.append(category)
    if search:
        sql += " AND description LIKE ?"
        params.append(f"%{search}%")
    sql += " ORDER BY date DESC, id DESC"
    conn = get_connection()
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()
    return rows


def get_expense(expense_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM expenses WHERE id=?", (int(expense_id),)).fetchone()
    conn.close()
    return dict(row) if row else None


def update_expense(expense_id, amount, category, description, expense_date):
    conn = get_connection()
    cur = conn.execute(
        "UPDATE expenses SET amount=?, category=?, description=?, date=? WHERE id=?",
        (float(amount), category, description, expense_date, int(expense_id)),
    )
    conn.commit()
    ok = cur.rowcount > 0
    conn.close()
    return ok


def delete_expense(expense_id):
    conn = get_connection()
    cur = conn.execute("DELETE FROM expenses WHERE id=?", (int(expense_id),))
    conn.commit()
    ok = cur.rowcount > 0
    conn.close()
    return ok


def monthly_summary(month):
    """Total + category-wise totals for one month (YYYY-MM)."""
    conn = get_connection()
    total = conn.execute(
        "SELECT COALESCE(SUM(amount),0) AS t, COUNT(*) AS c FROM expenses "
        "WHERE strftime('%Y-%m', date)=?", (month,),
    ).fetchone()
    by_category = conn.execute(
        "SELECT category, SUM(amount) AS total, COUNT(*) AS c FROM expenses "
        "WHERE strftime('%Y-%m', date)=? GROUP BY category ORDER BY total DESC", (month,),
    ).fetchall()
    total_all = conn.execute("SELECT COALESCE(SUM(amount),0) AS t FROM expenses").fetchone()["t"]
    conn.close()
    month_total = float(total["t"])
    categories = []
    for r in by_category:
        pct = round(float(r["total"]) / month_total * 100, 1) if month_total else 0
        categories.append({"category": r["category"], "total": float(r["total"]),
                           "count": r["c"], "percent": pct})
    return {
        "month": month,
        "month_total": month_total,
        "month_count": total["c"],
        "total_all": float(total_all),
        "by_category": categories,
    }
