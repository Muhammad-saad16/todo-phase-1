"""CLI handler for the list command."""

from argparse import Namespace

from src.services.todo_service import TodoService


def handle_list(args: Namespace, service: TodoService) -> None:
    """Handle the list command to display all todos.

    Args:
        args: Parsed command-line arguments (unused for list command)
        service: TodoService instance for retrieving todos
    """
    todos = service.list_all()

    if not todos:
        print("No todos found")
        return

    print(f"{'ID':<5} {'Status':<7} {'Title':<30} {'Description'}")
    print("-" * 70)

    for todo in todos:
        status = "[X]" if todo.completed else "[ ]"
        print(f"{todo.id:<5} {status:<7} {todo.title:<30} {todo.description}")
