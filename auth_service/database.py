import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    path = os.getenv(
        "DATABASE_PATH",
        "./data/users.db"
    )

    Path(path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row

    return conn


def init_db():
    conn = get_connection()

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'employee'
                    CHECK(role IN ('employee', 'admin'))
            )
        """)

        conn.commit()

    finally:
        conn.close()


def create_user(username, password_hash, role="employee"):
    conn = get_connection()

    try:
        cursor = conn.execute(
            """
            INSERT INTO users
            (username, password_hash, role)
            VALUES (?, ?, ?)
            """,
            (username, password_hash, role)
        )

        conn.commit()

        return cursor.lastrowid

    finally:
        conn.close()


def get_user(username):
    conn = get_connection()

    try:
        row = conn.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        return dict(row) if row else None

    finally:
        conn.close()
