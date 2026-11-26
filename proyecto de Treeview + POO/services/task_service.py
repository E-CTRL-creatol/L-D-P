from models.task import Task
from repositories.task_repository import TaskRepository


class TaskService:
    """Capa de lógica de negocio. La UI solo habla con esta clase."""

    def __init__(self, repository: TaskRepository):
        self._repository = repository

    def get_all_tasks(self) -> list[Task]:
        return self._repository.get_all()

    def create_task(self, title: str, description: str) -> Task:
        title = title.strip()
        description = description.strip()

        if not title:
            raise ValueError("El título es obligatorio.")
        if not description:
            raise ValueError("La descripción es obligatoria.")

        return self._repository.add(title, description)

    def delete_task(self, task_id: int) -> None:
     if not self._repository.delete(task_id):
        raise ValueError("La tarea no existe.")