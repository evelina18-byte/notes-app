import sqlite3
def init_db():
    connection = sqlite3.connect("notes.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    connection.close()
def add_note(text):
    connection = sqlite3.connect("notes.db")
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO notes (text) VALUES (?)",
        (text,)
    )
    connection.commit()
    connection.close()
def delete_note_from_db(id):
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM notes WHERE id = ?",
        (id,)
    )
    conn.commit()
    conn.close()
def update_note_in_db(id, new_text):
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE notes SET text = ? WHERE id = ?",
        (new_text, id)
    )
    conn.commit()
    conn.close()
def get_notes():
    connection = sqlite3.connect("notes.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM notes")
    notes = cursor.fetchall()
    connection.close()
    return notes