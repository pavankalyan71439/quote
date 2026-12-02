"""SQLite helpers for storing quote history."""
import sqlite3

DB_PATH = "quotes.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS quote_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                author TEXT NOT NULL,
                fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def save_quote(text, author):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO quote_history (text, author) VALUES (?, ?)",
            (text, author),
        )


def get_history(limit=50):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM quote_history ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
