"""Task model representing a todo item."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a todo item with id, title, description, and status."""

    id: int
    title: str
    description: str
    status: str = "incomplete"
