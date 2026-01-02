"""CLI handler for the delete command."""

import sys
from argparse import Namespace

from src.services.todo_service import TodoService


def handle_delete(args: Namespace, service: TodoService) -> None:
    """Handle the delete command to remove a todo.

    Args:
        args: Parsed command-line arguments with id
        service: TodoService instance for managing todos

    Exits:
        1 if todo not found
        0 if todo is deleted successfully
    """
    success = service.delete(args.id)
    if success:
        print(f"Todo #{args.id} deleted successfully")
    else:
        print(f"Todo #{args.id} not found")
        sys.exit(1)
