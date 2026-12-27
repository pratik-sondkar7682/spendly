import sqlite3
import os
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "expense_tracker.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
    """)
    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()
    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if count > 0:
        conn.close()
        return

    password_hash = generate_password_hash("demo123")
    conn.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", password_hash),
    )

    user = conn.execute("SELECT id FROM users WHERE email = ?", ("demo@spendly.com",)).fetchone()
    user_id = user["id"]

    today = datetime.now()
    first_of_month = today.replace(day=1)

    expenses = [
        (user_id, 250.00, "Food", (first_of_month + timedelta(days=0)).strftime("%Y-%m-%d"), "Groceries from market"),
        (user_id, 1500.50, "Transport", (first_of_month + timedelta(days=2)).strftime("%Y-%m-%d"), "Monthly metro pass"),
        (user_id, 3200.00, "Bills", (first_of_month + timedelta(days=5)).strftime("%Y-%m-%d"), "Electricity bill"),
        (user_id, 800.00, "Health", (first_of_month + timedelta(days=8)).strftime("%Y-%m-%d"), "Pharmacy medicines"),
        (user_id, 500.00, "Entertainment", (first_of_month + timedelta(days=10)).strftime("%Y-%m-%d"), "Movie tickets"),
        (user_id, 2100.75, "Shopping", (first_of_month + timedelta(days=14)).strftime("%Y-%m-%d"), "New shoes"),
        (user_id, 150.00, "Other", (first_of_month + timedelta(days=18)).strftime("%Y-%m-%d"), "Stationery supplies"),
        (user_id, 450.00, "Food", (first_of_month + timedelta(days=21)).strftime("%Y-%m-%d"), "Restaurant dinner"),
    ]

    conn.executemany(
        "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
        expenses,
    )

    conn.commit()
    conn.close()
