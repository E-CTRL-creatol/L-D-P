# Gestor de tareas (arquitectura por capas)

Actividad 6: Implementación de Grid (Python + Tkinter).

Arrancar: `python3 -B main.py`

Flujo: UI (AppWindow) -> Service (TaskService) -> Repository (TaskRepository) -> Model (Task)

## Widgets de Tkinter usados (todos posicionados con `.grid()`)

| Widget | Uso en la aplicación |
|---|---|
| Combobox | Elegir la prioridad de la tarea (Alta, Media, Baja) |
| Radiobutton | Elegir el estado (Pendiente, En progreso, Completada) |
| Checkbutton | Marcar la tarea como importante |
| Listbox | Seleccionar una o varias etiquetas |
| Messagebox | Validaciones, confirmaciones y mensajes de éxito/error |

Propiedades de grid aplicadas: `sticky`, `padx`, `pady`, `columnspan`, `rowspan`, `columnconfigure`/`rowconfigure` (con `weight`).
