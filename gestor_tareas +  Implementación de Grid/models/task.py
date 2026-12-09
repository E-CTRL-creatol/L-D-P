PRIORITIES = ["Alta", "Media", "Baja"]
STATUSES = ["Pendiente", "En progreso", "Completada"]
AVAILABLE_TAGS = ["Estudio", "Trabajo", "Personal", "Urgente", "Proyecto"]


class Task:
    """Modelo de dominio: representa una tarea."""

    def __init__(
        self,
        id: int,
        title: str,
        description: str,
        priority: str = "Media",
        status: str = "Pendiente",
        important: bool = False,
        tags: list[str] | None = None,
    ):
        self.id = id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.important = important
        self.tags = tags or []

    def __repr__(self) -> str:
        return (
            f"Task(id={self.id}, title={self.title!r}, description={self.description!r}, "
            f"priority={self.priority!r}, status={self.status!r}, "
            f"important={self.important}, tags={self.tags})"
        )
