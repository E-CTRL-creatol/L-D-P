from models.task import Task, PRIORITIES, STATUSES, AVAILABLE_TAGS
from repositories.task_repository import TaskRepository


class TaskService:
    """Capa de lógica de negocio. La UI solo habla con esta clase."""

    def __init__(self, repository: TaskRepository):
        self._repository = repository

    # ---------- Catálogos que usa la UI para llenar sus widgets ----------
    def get_priorities(self) -> list[str]:
        return list(PRIORITIES)

    def get_statuses(self) -> list[str]:
        return list(STATUSES)

    def get_available_tags(self) -> list[str]:
        return list(AVAILABLE_TAGS)

    # ---------- Operaciones ----------
    def get_all_tasks(self) -> list[Task]:
        return self._repository.get_all()

    def create_task(
        self,
        title: str,
        description: str,
        priority: str,
        status: str,
        important: bool,
        tags: list[str],
    ) -> Task:
        title = title.strip()
        description = description.strip()

        if not title:
            raise ValueError("El título es obligatorio.")
        if not description:
            raise ValueError("La descripción es obligatoria.")
        if priority not in PRIORITIES:
            raise ValueError("Selecciona una prioridad de la lista.")
        if status not in STATUSES:
            raise ValueError("Selecciona un estado.")

        return self._repository.add(title, description, priority, status, important, tags)

    def delete_task(self, task_id: int) -> None:
        if not self._repository.delete(task_id):
            raise ValueError("La tarea no existe.")
