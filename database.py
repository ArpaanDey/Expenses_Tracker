import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("expenses.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL CHECK(type IN ('Income', 'Expense')),
                category TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount > 0),
                date TEXT NOT NULL,
                description TEXT DEFAULT ''
            )
        """)

def add_transaction(transaction_type, category, amount, transaction_date, description):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO transactions (type, category, amount, date, description)
            VALUES (?, ?, ?, ?, ?)
        """, (transaction_type, category, amount, transaction_date, description))

def get_transactions():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT * FROM transactions
            ORDER BY date DESC, id DESC
        """).fetchall()
        return [dict(row) for row in rows]

def get_summary():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT
                COALESCE(SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END), 0),
                COALESCE(SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END), 0)
            FROM transactions
        """).fetchone()
    income, expense = rows
    return {"income": income, "expense": expense, "balance": income - expense}

def delete_transaction(transaction_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
