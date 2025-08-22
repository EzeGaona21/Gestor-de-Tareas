import tkinter as tk
import database
from ui import TodoApp

if __name__ == "__main__":
    database.init_db()
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
