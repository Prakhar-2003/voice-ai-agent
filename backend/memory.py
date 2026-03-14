import sqlite3

conn = sqlite3.connect("memory.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS conversations (
    session_id TEXT,
    role TEXT,
    content TEXT
)
""")

conn.commit()


def get_memory(session_id):

    cursor.execute(
        "SELECT role, content FROM conversations WHERE session_id=?",
        (session_id,)
    )

    rows = cursor.fetchall()

    return [{"role": r[0], "content": r[1]} for r in rows]


def add_to_memory(session_id, role, content):

    cursor.execute(
        "INSERT INTO conversations VALUES (?, ?, ?)",
        (session_id, role, content)
    )

    conn.commit()