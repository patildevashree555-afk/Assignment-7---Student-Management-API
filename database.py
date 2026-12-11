import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).with_name("students.db")

def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roll_number TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL
            )
        """)
        total = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        if total == 0:
            conn.executemany(
                """INSERT INTO students (name, roll_number, email, course)
                   VALUES (?, ?, ?, ?)""",
                [
                    ("Aarav Sharma", "STU001", "aarav@example.com", "BCA"),
                    ("Isha Patil", "STU002", "isha@example.com", "BSc IT"),
                    ("Neha Desai", "STU003", "neha@example.com", "BCA")
                ]
            )
