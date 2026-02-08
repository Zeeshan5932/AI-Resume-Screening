import sqlite3

conn = sqlite3.connect("backend/database/candidates.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    resume_score INTEGER,
    interview_score INTEGER,
    final_score INTEGER,
    recommendation TEXT
)
""")

conn.commit()
