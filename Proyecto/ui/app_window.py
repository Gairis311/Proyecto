import tkinter as tk
from tkinter import ttk, messagebox
from services.task_service import TaskService

class AppWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Tareas - Actividad 5")
        self.root.geometry("650x450")
        self.task_service = TaskService()

        form_frame = tk.Frame(root, padx=10, pady=10)
        form_frame.pack(fill="x")

        tk.Label(form_frame, text="Título:").grid(row=0, column=0, sticky="w")
        self.entry_title = tk.Entry(form_frame, width=40)
        self.entry_title.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Descripción:").grid(row=1, column=0, sticky="w")
        self.entry_description = tk.Entry(form_frame, width=40)
        self.entry_description.grid(row=1, column=1, padx=5, pady=5)

        btn_create = tk.Button(form_frame, text="Crear Tarea", command=self.create_task, bg="#4CAF50", fg="white")
        btn_create.grid(row=2, column=1, sticky="e", pady=5)

        columns = ("id", "title", "description")
        self.tree = ttk.Treeview(root, columns=columns, show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Título")
        self.tree.heading("description", text="Descripción")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("title", width=200)
        self.tree.column("description", width=350)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_tasks()

    def load_tasks(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        tasks = self.task_service.get_all_tasks()
        for task in tasks:
            self.tree.insert("", "end", values=(task.id, task.title, task.description))

    def create_task(self):
        title = self.entry_title.get()
        description = self.entry_description.get()
        try:
            self.task_service.create_task(title, description)
            self.load_tasks()
            self.entry_title.delete(0, tk.END)
            self.entry_description.delete(0, tk.END)
            messagebox.showinfo("Éxito", "Tarea creada correctamente")
        except ValueError as e:
            messagebox.showwarning("Error", str(e))