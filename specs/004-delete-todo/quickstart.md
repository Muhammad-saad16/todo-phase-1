# Quickstart Guide: Delete Todo Feature

## Implementation Steps

### Step 1: Extend TodoService (src/services/todo_service.py)
Add delete() method (10 lines including docstring)

```python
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
    return True
```

### Step 2: Create Delete Handler (src/cli/delete_handler.py)
Create handle_delete() function (~15 lines)
- Call service.delete()
- Print success or error message
- Exit with appropriate status code

```python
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
```

### Step 3: Update Main (src/main.py)
Add delete subparser with id argument (type=int)
Add routing: elif args.command == "delete"

## Test Scenarios

1. Delete existing todo (verify removal from list)
2. Delete non-existent ID (verify "not found" error)
3. Delete from empty list (verify "not found" error)
4. Delete todo and verify remaining IDs unchanged
5. Delete last remaining todo (verify list becomes empty)
6. Delete already-deleted todo (verify "not found" error)
7. Delete completed todo (verify works same as active)

## Total New Code: ~35 lines
- Service layer: 10 lines (delete method)
- Handler layer: 15 lines (handle_delete function)
- Main routing: 5 lines (subparser + routing)
- All other infrastructure reused from Update feature (get_by_id)
