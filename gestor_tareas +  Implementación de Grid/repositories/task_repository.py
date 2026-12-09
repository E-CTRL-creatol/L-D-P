from models.task import Task


class TaskRepository:
    """Capa de acceso a datos (almacenamiento en memoria)."""

    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id = 1
        self._seed()

    def _seed(self):
        """Datos iniciales de ejemplo."""
        self.add("Estudiar POO", "Repasar clases, objetos y herencia",
                 "Alta", "En progreso", True, ["Estudio"])
        self.add("Practicar Tkinter", "Crear una ventana con Treeview",
                 "Media", "Pendiente", False, ["Estudio", "Proyecto"])

    def get_all(self) -> list[Task]:
        return list(self._tasks)

    def add(
        self,
        title: str,
        description: str,
        priority: str = "Media",
        status: str = "Pendiente",
        important: bool = False,
        tags: list[str] | None = None,
    ) -> Task:
        task = Task(self._next_id, title, description, priority, status, important, tags)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def delete(self, task_id: int) -> bool:
        for task in self._tasks:
            if task.id == task_id:
                self._tasks.remove(task)
                return True
        return False
