import sqlite3
import os
from datetime import datetime

DB_PATH = "data/users.db"


def init_db():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            prediction INTEGER NOT NULL,
            confidence REAL NOT NULL,
            text_snippet TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    conn.commit()
    conn.close()


def create_user(username, email, password_hash):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO users (username, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
            (username, email, password_hash, datetime.now().isoformat())
        )
        conn.commit()
        return c.lastrowid
    except sqlite3.IntegrityError:
        return None
    finally:
        conn.close()


def get_user(username):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, username, email, password_hash FROM users WHERE username = ?", (username,))
    row = c.fetchone()
    conn.close()
    return row


def save_analysis(user_id, filename, prediction, confidence, text_snippet):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        """INSERT INTO analyses (user_id, filename, prediction, confidence, text_snippet, created_at)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (user_id, filename, prediction, confidence, text_snippet[:500], datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def get_user_history(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        """SELECT id, filename, prediction, confidence, text_snippet, created_at
           FROM analyses WHERE user_id = ? ORDER BY created_at DESC""",
        (user_id,)
    )
    rows = c.fetchall()
    conn.close()
    return rows


def get_stats(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM analyses WHERE user_id = ?", (user_id,))
    total = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM analyses WHERE user_id = ? AND prediction = 1", (user_id,))
    fraud = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM analyses WHERE user_id = ? AND prediction = 0", (user_id,))
    legit = c.fetchone()[0]
    c.execute("SELECT AVG(confidence) FROM analyses WHERE user_id = ?", (user_id,))
    avg_conf = c.fetchone()[0] or 0
    conn.close()
    return {"total": total, "fraud": fraud, "legit": legit, "avg_confidence": avg_conf}