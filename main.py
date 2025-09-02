from tkinter import Tk
from gui import LibraryApp
from database import init_db
from ttkthemes import ThemedTk

if __name__ == "__main__":
    init_db()
    root = ThemedTk(theme="plastik")  
    app = LibraryApp(root)
    root.mainloop()
