import tkinter as tk
from tkinter import messagebox
import database

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas")
        self.root.geometry("420x560")

        header = tk.Frame(root, pady=10)
        header.pack(fill="x")
        tk.Label(header, text="📝 Gestor de Tareas", font=("Segoe UI", 14, "bold")).pack()

        input_frame = tk.Frame(root, pady=10)
        input_frame.pack(fill="x", padx=12)
        self.task_entry = tk.Entry(input_frame, width=30, font=("Segoe UI", 10))
        self.task_entry.pack(side="left", fill="x", expand=True)
        tk.Button(input_frame, text="➕ Agregar", command=self.add_task).pack(side="left", padx=6)

        self.list_frame = tk.Frame(root)
        self.list_frame.pack(fill="both", expand=True, padx=12, pady=8)

        actions = tk.Frame(root, pady=10)
        actions.pack(fill="x")
        tk.Button(actions, text="✅ Marcar hecha", command=self.mark_done).pack(side="left", padx=6)
        tk.Button(actions, text="❌ Marcar pendiente", command=self.mark_undone).pack(side="left", padx=6)
        tk.Button(actions, text="🗑 Eliminar", command=self.delete_task).pack(side="left", padx=6)

        self.load_tasks()

    def add_task(self):
        title = self.task_entry.get().strip()
        if not title:
            messagebox.showwarning("Atención", "La tarea no puede estar vacía")
            return
        database.add_task(title)
        self.task_entry.delete(0, tk.END)
        self.load_tasks()

    def load_tasks(self):
        for w in self.list_frame.winfo_children():
            w.destroy()

        tasks = database.get_tasks()
        self.items = []
        for task_id, title, done in tasks:
            row = tk.Frame(self.list_frame)
            row.pack(fill="x", pady=2)

            var = tk.BooleanVar(value=bool(done))
            chk = tk.Checkbutton(row, variable=var)
            chk.pack(side="left")

            label = tk.Label(row, text=title, anchor="w")
            label.pack(side="left", fill="x", expand=True)

            label.config(fg=("gray" if done else "black"))

            row.bind("<Button-1>", lambda e, v=var: v.set(not v.get()))
            label.bind("<Button-1>", lambda e, v=var: v.set(not v.get()))

            self.items.append((task_id, var, label))

    def mark_done(self):
        for task_id, var, label in self.items:
            if var.get():
                database.update_task(task_id, True)
        self.load_tasks()

    def mark_undone(self):
        for task_id, var, label in self.items:
            if var.get():
                database.update_task(task_id, False)
        self.load_tasks()

    def delete_task(self):
        any_checked = False
        for task_id, var, label in self.items:
            if var.get():
                any_checked = True
                database.delete_task(task_id)
        if not any_checked:
            messagebox.showinfo("Info", "Marcá una o más tareas con el check para eliminarlas.")
        self.load_tasks()
