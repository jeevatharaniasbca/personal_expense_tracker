-- SQLite schema for Personal Expense Tracker
-- (created automatically by db.py; kept here for reference / interview)

CREATE TABLE IF NOT EXISTS expenses (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    amount      REAL    NOT NULL CHECK (amount > 0),
    category    TEXT    NOT NULL,
    description TEXT    NOT NULL DEFAULT '',
    date        TEXT    NOT NULL,          -- YYYY-MM-DD
    created_at  TEXT    DEFAULT CURRENT_TIMESTAMP
);
