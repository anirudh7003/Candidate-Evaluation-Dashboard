import sqlite3

def connect():
    return sqlite3.connect("candidates.db", check_same_thread=False)

def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidates (
        candidate_id TEXT PRIMARY KEY,
        name TEXT,
        email TEXT,
        experience INTEGER,
        primary_skill TEXT,
        secondary_skill TEXT,
        education TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS skill_scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        candidate_id TEXT,
        skill_name TEXT,
        score INTEGER
    )
    """)

    conn.commit()
    conn.close()