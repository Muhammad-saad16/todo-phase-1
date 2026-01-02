"""CLI handler for the add command."""

import sys
from argparse import Namespace

from src.services.todo_service import TodoService


def handle_add(args: Namespace, service: TodoService) -> None:
    """Handle the add command to create a new todo.

    Args:
        args: Parsed command-line arguments with title and description
        service: TodoService instance for managing todos

    Exits:
        1 if validation fails (empty title or description)
        0 if todo is added successfully
    """
    # Validate title
    if args.title.strip() == "":
        print("Title cannot be empty")
        sys.exit(1)

    # Validate description
    if args.description.strip() == "":
        print("Description cannot be empty")
        sys.exit(1)

    # Add todo and print success message
    todo = service.add(args.title, args.description)
    print(f"Todo #{todo.id} added successfully")
