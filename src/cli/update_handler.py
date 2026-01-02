"""CLI handler for the update command."""

import sys
from argparse import Namespace

from src.services.todo_service import TodoService


def _validate_inputs(title: str, description: str) -> None:
    """Validate title and description are non-empty."""
    if title.strip() == "":
        print("Title cannot be empty")
        sys.exit(1)
    if description.strip() == "":
        print("Description cannot be empty")
        sys.exit(1)


def handle_update(args: Namespace, service: TodoService) -> None:
    """Handle the update command to modify an existing todo.

    Args:
        args: Parsed command-line arguments with id, title, and description
        service: TodoService instance for managing todos

    Exits:
        1 if validation fails or todo not found
        0 if todo is updated successfully
    """
    _validate_inputs(args.title, args.description)
    success = service.update(args.id, args.title, args.description)
    if success:
        print(f"Todo #{args.id} updated successfully")
    else:
        print(f"Todo #{args.id} not found")
        sys.exit(1)
