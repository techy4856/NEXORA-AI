import sqlite3

DATABASE = "nexora.db"


def connect():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS decisions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                goal TEXT NOT NULL,
                decision TEXT NOT NULL,
                reasoning TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_decision(goal, decision, reasoning):
    with connect() as db:
        cursor = db.execute("""
            INSERT INTO decisions (goal, decision, reasoning)
            VALUES (?, ?, ?)
        """, (goal, decision, reasoning))

        return cursor.lastrowid


def get_decisions():
    with connect() as db:
        rows = db.execute("""
            SELECT * FROM decisions
            ORDER BY id DESC
            LIMIT 50
        """).fetchall()

        return [dict(row) for row in rows]


def save_message(role, content):
    with connect() as db:
        db.execute("""
            INSERT INTO messages (role, content)
            VALUES (?, ?)
        """, (role, content))


def get_messages():
    with connect() as db:
        rows = db.execute("""
            SELECT role, content
            FROM messages
            ORDER BY id DESC
            LIMIT 20
        """).fetchall()

        return [dict(row) for row in reversed(rows)]