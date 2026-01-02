"""Main entry point for Todo CLI application."""

import argparse
import shlex
import sys
from argparse import Namespace

from src.cli.add_handler import handle_add
from src.cli.complete_handler import handle_complete
from src.cli.delete_handler import handle_delete
from src.cli.list_handler import handle_list
from src.cli.update_handler import handle_update
from src.services.todo_service import TodoService


def _add_update_parser(subparsers: argparse._SubParsersAction) -> None:
    """Add update subparser with arguments."""
    update_parser = subparsers.add_parser("update", help="Update an existing todo")
    update_parser.add_argument("id", type=int, help="Todo ID to update")
    update_parser.add_argument("title", type=str, help="New todo title")
    update_parser.add_argument("description", type=str, help="New todo description")


def _add_delete_parser(subparsers: argparse._SubParsersAction) -> None:
    """Add delete subparser with arguments."""
    delete_parser = subparsers.add_parser("delete", help="Delete an existing todo")
    delete_parser.add_argument("id", type=int, help="Todo ID to delete")


def _add_complete_parser(subparsers: argparse._SubParsersAction) -> None:
    """Add complete subparser with arguments."""
    complete_parser = subparsers.add_parser("complete", help="Toggle todo completion status")
    complete_parser.add_argument("id", type=int, help="Todo ID to toggle")


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser.

    Returns:
        Configured ArgumentParser with add, list, update, delete, and complete subcommands
    """
    parser = argparse.ArgumentParser(description="Todo CLI Application")
    subparsers = parser.add_subparsers(dest="command", required=True)
    add_parser = subparsers.add_parser("add", help="Add a new todo")
    add_parser.add_argument("title", type=str, help="Todo title")
    add_parser.add_argument("description", type=str, help="Todo description")
    subparsers.add_parser("list", help="List all todos")
    _add_update_parser(subparsers)
    _add_delete_parser(subparsers)
    _add_complete_parser(subparsers)
    return parser


def _execute_command(command: str, parts: list[str], service: TodoService) -> None:
    """Execute parsed command with error handling.

    Args:
        command: The command name (first element from parsed input)
        parts: All parsed parts including command
        service: TodoService instance to pass to handlers
    """
    try:
        if command == "help":
            show_help()
        elif command == "list":
            handle_list(Namespace(command="list"), service)
        elif command == "add" and len(parts) == 3:
            handle_add(Namespace(command="add", title=parts[1], description=parts[2]), service)
        elif command == "update" and len(parts) == 4:
            handle_update(Namespace(command="update", id=int(parts[1]), title=parts[2], description=parts[3]), service)
        elif command == "delete" and len(parts) == 2:
            handle_delete(Namespace(command="delete", id=int(parts[1])), service)
        elif command == "complete" and len(parts) == 2:
            handle_complete(Namespace(command="complete", id=int(parts[1])), service)
        else:
            print(f"Unknown command: {command}. Type 'help' for available commands.")
    except (ValueError, SystemExit):
        pass


def parse_and_execute(user_input: str, service: TodoService) -> bool:
    """Parse and execute user command, return True if exit requested.

    Args:
        user_input: Raw string from input() prompt
        service: TodoService instance to pass to handlers

    Returns:
        True if user typed 'exit', False otherwise
    """
    user_input = user_input.strip()
    if not user_input:
        return False

    try:
        parts = shlex.split(user_input)
    except ValueError:
        print("Error: Unclosed quotes in input")
        return False

    if parts[0] == "exit":
        return True

    _execute_command(parts[0], parts, service)
    return False


def show_help() -> None:
    """Display available commands in interactive mode."""
    print("Available commands:")
    print("  add \"title\" \"description\"  - Add a new todo")
    print("  list                       - List all todos")
    print("  update <id> \"title\" \"desc\" - Update existing todo")
    print("  delete <id>                - Delete todo by ID")
    print("  complete <id>              - Toggle todo completion status")
    print("  help                       - Show this help message")
    print("  exit                       - Exit interactive mode")


def run_interactive(service: TodoService) -> None:
    """Run interactive REPL with persistent TodoService.

    Args:
        service: TodoService instance that persists across all commands
    """
    print("Todo CLI - Interactive Mode")
    print("Type 'help' for available commands or 'exit' to quit")

    try:
        while True:
            user_input = input("todo> ")
            should_exit = parse_and_execute(user_input, service)
            if should_exit:
                print("Goodbye!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")


def main() -> None:
    """Main entry point for Todo CLI application."""
    if len(sys.argv) == 1:
        service = TodoService()
        run_interactive(service)
        return

    parser = create_parser()
    args = parser.parse_args()
    service = TodoService()

    if args.command == "add":
        handle_add(args, service)
    elif args.command == "list":
        handle_list(args, service)
    elif args.command == "update":
        handle_update(args, service)
    elif args.command == "delete":
        handle_delete(args, service)
    elif args.command == "complete":
        handle_complete(args, service)


if __name__ == "__main__":
    main()
