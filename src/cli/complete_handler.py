"""CLI handler for the complete command."""

import sys
from argparse import Namespace

from src.services.todo_service import TodoService


def handle_complete(args: Namespace, service: TodoService) -> None:
    """Handle the complete command to toggle a todo's completion status.

    Args:
        args: Parsed command-line arguments containing todo ID
        service: TodoService instance for toggling completion status
    """
    if not service.toggle_complete(args.id):
        print(f"Todo #{args.id} not found")
        sys.exit(1)

    todo = service.get_by_id(args.id)
    status_msg = "complete" if todo.completed else "incomplete"
    print(f"Todo #{args.id} marked as {status_msg}")
