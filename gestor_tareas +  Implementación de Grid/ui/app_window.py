import tkinter as tk
from tkinter import ttk, messagebox

from services.task_service import TaskService


class AppWindow(tk.Tk):
    """Ventana principal. Solo interactúa con el service, nunca con los datos.

    Todos los componentes se posicionan exclusivamente con .grid().
    """

    def __init__(self, task_service: TaskService):
        super().__init__()
        self.task_service = task_service

        self.title("Gestor de Tareas")
        self.geometry("820x640")
        self.minsize(720, 560)

        # Variables de control de los widgets
        self.priority_var = tk.StringVar()                      # Combobox
        self.status_var = tk.StringVar(value="Pendiente")       # Radiobutton
        self.important_var = tk.BooleanVar(value=False)         # Checkbutton

        # La ventana crece con la tabla (columna 0 y fila 1 estiran)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        self._build_form()
        self._build_treeview()
        self.load_tasks()

    # ---------- Construcción de la interfaz ----------
    def _build_form(self):
        form = ttk.LabelFrame(self, text="Nueva tarea", padding=10)
        form.grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=10)
        form.columnconfigure(1, weight=1)
        form.columnconfigure(2, weight=1)
        form.columnconfigure(3, weight=1)

        # Título y descripción (Entry)
        ttk.Label(form, text="Título:").grid(row=0, column=0, sticky="w", pady=3)
        self.title_entry = ttk.Entry(form)
        self.title_entry.grid(row=0, column=1, columnspan=3, sticky="ew", padx=5, pady=3)

        ttk.Label(form, text="Descripción:").grid(row=1, column=0, sticky="w", pady=3)
        self.description_entry = ttk.Entry(form)
        self.description_entry.grid(row=1, column=1, columnspan=3, sticky="ew", padx=5, pady=3)

        # COMBOBOX: prioridad
        ttk.Label(form, text="Prioridad:").grid(row=2, column=0, sticky="w", pady=3)
        self.priority_combo = ttk.Combobox(
            form,
            textvariable=self.priority_var,
            values=self.task_service.get_priorities(),
            state="readonly",
        )
        self.priority_combo.grid(row=2, column=1, sticky="ew", padx=5, pady=3)
        self.priority_combo.set("Media")
        self.priority_combo.bind("<<ComboboxSelected>>", self.on_priority_selected)

        # CHECKBUTTON: marcar como importante
        ttk.Checkbutton(
            form,
            text="Marcar como importante",
            variable=self.important_var,
            command=self.on_important_toggled,
        ).grid(row=2, column=2, columnspan=2, sticky="w", padx=5, pady=3)

        # RADIOBUTTON: estado (una única opción)
        ttk.Label(form, text="Estado:").grid(row=3, column=0, sticky="w", pady=3)
        for col, status in enumerate(self.task_service.get_statuses(), start=1):
            ttk.Radiobutton(
                form, text=status, variable=self.status_var, value=status
            ).grid(row=3, column=col, sticky="w", padx=5, pady=3)

        # LISTBOX: etiquetas (selección múltiple), ocupa 2 filas
        ttk.Label(form, text="Etiquetas:").grid(row=4, column=0, sticky="nw", pady=3)
        self.tags_listbox = tk.Listbox(
            form, selectmode=tk.MULTIPLE, height=4, exportselection=False
        )
        for tag in self.task_service.get_available_tags():
            self.tags_listbox.insert(tk.END, tag)
        self.tags_listbox.grid(
            row=4, column=1, rowspan=2, columnspan=2, sticky="ew", padx=5, pady=3
        )

        # Botones de acción
        ttk.Button(form, text="Crear tarea", command=self.on_create_task).grid(
            row=4, column=3, sticky="ew", padx=5, pady=3
        )
        ttk.Button(form, text="Limpiar formulario", command=self.on_clear_form).grid(
            row=5, column=3, sticky="ew", padx=5, pady=3
        )

    def _build_treeview(self):
        columns = ("id", "title", "description", "priority", "status", "important", "tags")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")

        headings = {
            "id": ("ID", 40, "center"),
            "title": ("Título", 130, "w"),
            "description": ("Descripción", 200, "w"),
            "priority": ("Prioridad", 70, "center"),
            "status": ("Estado", 90, "center"),
            "important": ("Importante", 75, "center"),
            "tags": ("Etiquetas", 140, "w"),
        }
        for key, (text, width, anchor) in headings.items():
            self.tree.heading(key, text=text)
            self.tree.column(key, width=width, anchor=anchor, stretch=(key != "id"))

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.grid(row=1, column=0, sticky="nsew", padx=(10, 0), pady=(0, 10))
        scrollbar.grid(row=1, column=1, sticky="ns", padx=(0, 10), pady=(0, 10))

        ttk.Button(self, text="Eliminar seleccionada", command=self.on_delete_task).grid(
            row=2, column=0, columnspan=2, pady=(0, 10)
        )

    # ---------- Lógica de la interfaz ----------
    def load_tasks(self):
        """Limpia el Treeview y lo vuelve a llenar con los datos del service."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for task in self.task_service.get_all_tasks():
            self.tree.insert(
                "",
                tk.END,
                values=(
                    task.id,
                    task.title,
                    task.description,
                    task.priority,
                    task.status,
                    "Sí" if task.important else "No",
                    ", ".join(task.tags),
                ),
            )

    def _selected_tags(self) -> list[str]:
        return [self.tags_listbox.get(i) for i in self.tags_listbox.curselection()]

    def on_priority_selected(self, _event=None):
        """Combobox: si la prioridad es Alta, sugiere marcarla como importante."""
        if self.priority_var.get() == "Alta" and not self.important_var.get():
            if messagebox.askyesno(
                "Prioridad alta", "La prioridad es Alta. ¿Marcar la tarea como importante?"
            ):
                self.important_var.set(True)

    def on_important_toggled(self):
        """Checkbutton: avisa del cambio de importancia."""
        if self.important_var.get():
            messagebox.showinfo("Importante", "Esta tarea se marcará como importante.")

    def on_clear_form(self):
        self.title_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)
        self.priority_combo.set("Media")
        self.status_var.set("Pendiente")
        self.important_var.set(False)
        self.tags_listbox.selection_clear(0, tk.END)

    def on_create_task(self):
        title = self.title_entry.get()
        description = self.description_entry.get()

        try:
            task = self.task_service.create_task(
                title,
                description,
                self.priority_var.get(),
                self.status_var.get(),
                self.important_var.get(),
                self._selected_tags(),
            )
        except ValueError as error:
            messagebox.showwarning("Datos inválidos", str(error))
            return
        except Exception as error:
            messagebox.showerror("Error inesperado", str(error))
            return

        self.on_clear_form()
        self.load_tasks()
        messagebox.showinfo("Tarea creada", f"La tarea «{task.title}» se creó correctamente.")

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
            messagebox.showerror("Error", str(error))
            return

        self.load_tasks()
        messagebox.showinfo("Eliminada", "La tarea fue eliminada.")
