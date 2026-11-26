class Task:
    """Modelo de dominio: representa una tarea."""

    def __init__(self, id: int, title: str, description: str):
        self.id = id
        self.title = title
        self.description = description

    def __repr__(self) -> str:
        return f"Task(id={self.id}, title={self.title!r}, description={self.description!r})"
