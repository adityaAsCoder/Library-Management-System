import sqlite3

def init_db():
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()

    cur.execute('''CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        copies INTEGER
    )''')

    cur.execute('''CREATE TABLE IF NOT EXISTS members (
        id INTEGER PRIMARY KEY,
        name TEXT
    )''')

    cur.execute('''CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY,
        book_id INTEGER,
        member_id INTEGER,
        action TEXT,
        date TEXT
    )''')

    conn.commit()
    conn.close()
