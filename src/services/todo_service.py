"""Todo service for managing in-memory todo storage with file persistence."""

import json
from pathlib import Path

from src.models.todo import Todo


class TodoService:
    """Manages in-memory todo storage and operations with file persistence.

    Attributes:
        _todos: Internal list storing all Todo instances
        _next_id: Counter for generating auto-incrementing IDs
        _storage_path: Path to JSON file for persistence
    """

    def __init__(self, storage_path: str | None = None) -> None:
        """Initialize todo storage, loading from file if it exists.

        Args:
            storage_path: Optional path to storage file. Defaults to 'todos.json' in current directory.
        """
        if storage_path is None:
            storage_path = "todos.json"
        self._storage_path = Path(storage_path)
        self._todos: list[Todo] = []
        self._next_id: int = 1
        self._load()

    def _load(self) -> None:
        """Load todos from storage file if it exists."""
        if not self._storage_path.exists():
            return

        try:
            with open(self._storage_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self._todos = [
                    Todo(
                        id=item["id"],
                        title=item["title"],
                        description=item["description"],
                        completed=item["completed"],
                    )
                    for item in data.get("todos", [])
                ]
                self._next_id = data.get("next_id", 1)
                if self._todos and self._next_id == 1:
                    self._next_id = max(todo.id for todo in self._todos) + 1
        except (json.JSONDecodeError, KeyError, ValueError):
            self._todos = []
            self._next_id = 1

    def _save(self) -> None:
        """Save todos to storage file."""
        data = {
            "todos": [
                {
                    "id": todo.id,
                    "title": todo.title,
                    "description": todo.description,
                    "completed": todo.completed,
                }
                for todo in self._todos
            ],
            "next_id": self._next_id,
        }
        with open(self._storage_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def add(self, title: str, description: str) -> Todo:
        """Add a new todo to storage.

        Args:
            title: Non-empty todo title (pre-validated by caller)
            description: Non-empty todo description (pre-validated by caller)

        Returns:
            The newly created Todo instance with assigned ID
        """
        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
        )
        self._todos.append(todo)
        self._next_id += 1
        self._save()
        return todo

    def list_all(self) -> list[Todo]:
        """Return all todos in storage.

        Returns:
            List of all Todo instances in insertion order (may be empty)
        """
        return self._todos

    def get_by_id(self, todo_id: int) -> Todo | None:
        """Find a todo by its ID.

        Args:
            todo_id: The ID of the todo to find

        Returns:
            The Todo instance if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def update(self, todo_id: int, title: str, description: str) -> bool:
        """Update a todo's title and description.

        Args:
            todo_id: The ID of the todo to update
            title: New title (pre-validated as non-empty by caller)
            description: New description (pre-validated as non-empty by caller)

        Returns:
            True if todo was found and updated, False otherwise
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return False
        todo.title = title
        todo.description = description
        self._save()
        return True

    def delete(self, todo_id: int) -> bool:
        """Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if todo was found and deleted, False otherwise
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return False
        self._todos = [t for t in self._todos if t.id != todo_id]
        self._save()
        return True

    def toggle_complete(self, todo_id: int) -> bool:
        """Toggle a todo's completion status.

        Args:
            todo_id: The ID of the todo to toggle

        Returns:
            True if todo was found and toggled, False otherwise
        """
        todo = self.get_by_id(todo_id)
        if todo is None:
            return False
        todo.completed = not todo.completed
        self._save()
        return True
