from datetime import datetime
import sqlite3

class Book:
    def __init__(self, id, title, author, copies):
        self.id = id
        self.title = title
        self.author = author
        self.copies = copies

class Member:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class Library:
    def __init__(self):
        self.conn = sqlite3.connect("library.db")
        self.cur = self.conn.cursor()

    import sqlite3

    def add_book(self, book):
        try:
            self.cur.execute("INSERT INTO books (id, title, author, copies) VALUES (?, ?, ?, ?)",
                            (book.id, book.title, book.author, book.copies))
            self.conn.commit()
        except sqlite3.IntegrityError:
            print(f"❌ Book ID {book.id} already exists. Please choose a different ID.")

    def add_member(self, member):
        try:
            self.cur.execute("INSERT INTO members (id, name) VALUES (?, ?)", (member.id, member.name))
            self.conn.commit()
        except sqlite3.IntegrityError:
            print(f"❌ Member ID {member.id} already exists. Please choose a different ID.")

    def issue_book(self, book_id, member_id):
        self.cur.execute("SELECT copies FROM books WHERE id=?", (book_id,))
        row = self.cur.fetchone()
        if row and row[0] > 0:
            self.cur.execute("UPDATE books SET copies=copies-1 WHERE id=?", (book_id,))
            self.cur.execute("INSERT INTO transactions (book_id, member_id, action, date) VALUES (?, ?, ?, ?)",
                             (book_id, member_id, 'issue', datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            self.conn.commit()

    def return_book(self, book_id, member_id):
        self.cur.execute("UPDATE books SET copies=copies+1 WHERE id=?", (book_id,))
        self.cur.execute("INSERT INTO transactions (book_id, member_id, action, date) VALUES (?, ?, ?, ?)",
                         (book_id, member_id, 'return', datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        self.conn.commit()

    def get_books(self):
        return self.cur.execute("SELECT * FROM books").fetchall()

    def get_members(self):
        return self.cur.execute("SELECT * FROM members").fetchall()

    def get_transactions(self):
        return self.cur.execute("SELECT * FROM transactions").fetchall()

    def close(self):
        self.conn.close()
