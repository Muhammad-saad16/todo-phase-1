"""Test script for List Todos feature - demonstrates functionality in single session."""

from src.models.todo import Todo
from src.services.todo_service import TodoService
from src.cli.list_handler import handle_list
from argparse import Namespace

print("=" * 70)
print("Test 1: Empty list")
print("=" * 70)
service = TodoService()
args = Namespace()
handle_list(args, service)

print("\n" + "=" * 70)
print("Test 2: List with single todo")
print("=" * 70)
service = TodoService()
service.add("Buy groceries", "Get milk, bread, and eggs")
handle_list(args, service)

print("\n" + "=" * 70)
print("Test 3: List with multiple todos (mixed status)")
print("=" * 70)
service = TodoService()
todo1 = service.add("Buy groceries", "Get milk, bread, and eggs")
todo2 = service.add("Call dentist", "Schedule appointment for next week")
todo3 = service.add("Review PR #42", "Check code quality and tests")
# Manually mark one as completed for testing
todo2.completed = True
handle_list(args, service)

print("\n" + "=" * 70)
print("Test 4: Special characters")
print("=" * 70)
service = TodoService()
service.add("Review John's PR", "Check code & tests")
handle_list(args, service)

print("\n" + "=" * 70)
print("Test 5: Unicode characters")
print("=" * 70)
service = TodoService()
service.add("Café meeting ☕", "Discuss roadmap 🚀")
handle_list(args, service)

print("\n" + "=" * 70)
print("All manual tests completed!")
print("=" * 70)
