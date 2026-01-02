"""Todo data model."""

from dataclasses import dataclass


@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique numeric identifier (auto-assigned)
        title: Todo title (required, non-empty)
        description: Todo description (required, non-empty)
        completed: Completion status (defaults to False)
    """

    id: int
    title: str
    description: str
    completed: bool = False
