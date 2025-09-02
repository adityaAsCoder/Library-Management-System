import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from models import Book, Member, Library
from utils import format_book, format_member

class LibraryApp:
    def __init__(self, root):
        self.lib = Library()
        self.root = root
        self.root.title("Library Management System")

        # Create and configure style
        style = ttk.Style()
        style.theme_use("clam")  # fallback if not using ThemedTk

        style.configure('TButton', font=('Helvetica', 12), padding=5, background='#007acc', foreground='white')
        style.configure('TLabel', font=('Helvetica', 11), background='#f5f5f5', foreground='#222')
        style.configure('TFrame', background='#f5f5f5')

        self.root.configure(bg='#f5f5f5')  # Set root background

        # === Tabs ===
        self.frame = ttk.Frame(root, padding=20, style='TFrame')
        self.frame.pack(padx=10, pady=10)

        canvas = tk.Canvas(self.frame, width=600, height=100, bg='#004080', highlightthickness=0)
        canvas.pack(fill='x')
        canvas.create_text(300, 50, text="📚 Library Management System", font=("Arial", 20), fill='white')

        tk.Label(self.frame, text="Library Management System", font=("Arial", 16)).pack()

        btns = [
            ("Add Book", self.add_book),
            ("Add Member", self.add_member),
            ("Issue Book", self.issue_book),
            ("Return Book", self.return_book),
            ("View Books", self.view_books),
            ("View Members", self.view_members),
            ("Transaction Log", self.view_transactions)
        ]

        for text, cmd in btns:
            ttk.Button(self.frame, text=text, style='TButton', width=30, command=cmd).pack(pady=4)

        def on_enter(e): e.widget.configure(style='Hover.TButton')
        def on_leave(e): e.widget.configure(style='TButton')

        style.map('Hover.TButton',
                background=[('active', '#005f99')],
                foreground=[('active', 'white')])

        for widget in self.frame.winfo_children():
            if isinstance(widget, ttk.Button):
                widget.bind("<Enter>", on_enter)
                widget.bind("<Leave>", on_leave)



    def add_book(self):
        self.popup("Add Book", [("Book ID", ""), ("Title", ""), ("Author", ""), ("Copies", "")], self._add_book)

    def _add_book(self, entries):
        book_id, title, author, copies = entries
        self.lib.add_book(Book(int(book_id), title, author, int(copies)))
        messagebox.showinfo("Success", "Book added successfully!")

    def add_member(self):
        self.popup("Add Member", [("Member ID", ""), ("Name", "")], self._add_member)

    def _add_member(self, entries):
        member_id, name = entries
        self.lib.add_member(Member(int(member_id), name))
        messagebox.showinfo("Success", "Member added successfully!")

    def issue_book(self):
        self.popup("Issue Book", [("Book ID", ""), ("Member ID", "")], self._issue_book)

    def _issue_book(self, entries):
        self.lib.issue_book(int(entries[0]), int(entries[1]))
        messagebox.showinfo("Success", "Book issued!")

    def return_book(self):
        self.popup("Return Book", [("Book ID", ""), ("Member ID", "")], self._return_book)

    def _return_book(self, entries):
        self.lib.return_book(int(entries[0]), int(entries[1]))
        messagebox.showinfo("Success", "Book returned!")

    def view_books(self):
        self.show_list("Books", [format_book(b) for b in self.lib.get_books()])

    def view_members(self):
        self.show_list("Members", [format_member(m) for m in self.lib.get_members()])

    def view_transactions(self):
        txs = self.lib.get_transactions()
        lines = [f"ID: {tx[0]} | Book: {tx[1]} | Member: {tx[2]} | Action: {tx[3]} | Date: {tx[4]}" for tx in txs]
        self.show_list("Transactions", lines)

    def popup(self, title, fields, callback):
        win = tk.Toplevel(self.root)
        win.title(title)
        entries = []
        for label, default in fields:
            tk.Label(win, text=label).pack()
            e = tk.Entry(win)
            e.insert(0, default)
            e.pack()
            entries.append(e)

        def submit():
            values = [e.get() for e in entries]
            callback(values)
            win.destroy()

        tk.Button(win, text="Submit", command=submit).pack(pady=5)

    def show_list(self, title, items):
        win = tk.Toplevel(self.root)
        win.title(title)
        for item in items:
            tk.Label(win, text=item, anchor='w', justify='left').pack(fill='x')

