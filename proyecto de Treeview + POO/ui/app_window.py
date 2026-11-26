import tkinter as tk
from tkinter import ttk, messagebox

from services.task_service import TaskService


class AppWindow(tk.Tk):
    """Ventana principal. Solo interactúa con el service, nunca con los datos."""

    def __init__(self, task_service: TaskService):
        super().__init__()
        self.task_service = task_service

        self.title("Gestor de Tareas")
        self.geometry("600x420")

        self._build_form()
        self._build_treeview()
        self.load_tasks()

    # ---------- Construcción de la interfaz ----------
    def _build_form(self):
        form = ttk.LabelFrame(self, text="Nueva tarea", padding=10)
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Título:").grid(row=0, column=0, sticky="w", pady=3)
        self.title_entry = ttk.Entry(form, width=45)
        self.title_entry.grid(row=0, column=1, padx=5, pady=3)

        ttk.Label(form, text="Descripción:").grid(row=1, column=0, sticky="w", pady=3)
        self.description_entry = ttk.Entry(form, width=45)
        self.description_entry.grid(row=1, column=1, padx=5, pady=3)

        ttk.Button(form, text="Crear tarea", command=self.on_create_task).grid(
            row=2, column=1, sticky="e", pady=8
        )

    def _build_treeview(self):
        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        columns = ("id", "title", "description")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings")

        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Título")
        self.tree.heading("description", text="Descripción")

        self.tree.column("id", width=50, anchor="center", stretch=False)
        self.tree.column("title", width=180)
        self.tree.column("description", width=330)

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        ttk.Button(self, text="Eliminar seleccionada", command=self.on_delete_task).pack(
            pady=(0, 10)
        )
    
        # ---------- Lógica de la interfaz ----------
    def load_tasks(self):
        """Limpia el Treeview y lo vuelve a llenar con los datos del service."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for task in self.task_service.get_all_tasks():
            self.tree.insert("", tk.END, values=(task.id, task.title, task.description))

    def on_create_task(self):
        title = self.title_entry.get()
        description = self.description_entry.get()

        try:
            self.task_service.create_task(title, description)
        except ValueError as error:
            messagebox.showwarning("Datos inválidos", str(error))
            return

        self.title_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)
        self.load_tasks()

    def on_delete_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Sin selección", "Selecciona una tarea de la tabla.")
            return

        task_id = int(self.tree.item(selected[0], "values")[0])

        if not messagebox.askyesno("Confirmar", "¿Eliminar la tarea seleccionada?"):
            return

        try:
            self.task_service.delete_task(task_id)
        except ValueError as error:
            messagebox.showwarning("Error", str(error))
            return

        self.load_tasks()