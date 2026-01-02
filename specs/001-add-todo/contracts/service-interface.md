# Service Interface Contract: TodoService

**Feature**: Add Todo
**Date**: 2025-12-27
**Version**: 1.0.0

## Overview

This document defines the internal API contract for the `TodoService` class, which manages in-memory todo storage and business logic. This is the programmatic interface used by CLI handlers and future features.

## TodoService Class

### Responsibility

Centralized state management for all todo operations. Single source of truth for in-memory todo storage.

### Location

**Module**: `src/services/todo_service.py`

**Import**:
```python
from src.services.todo_service import TodoService
```

### Class Definition

```python
class TodoService:
    """Manages in-memory todo storage and operations.

    This class provides a centralized service for all todo-related
    business logic, including storage, retrieval, and ID generation.

    Attributes:
        _todos: Internal list storing all Todo instances
        _next_id: Counter for generating auto-incrementing IDs
    """
```

## Public Methods

### add()

Add a new todo to storage with auto-generated ID.

**Signature**:
```python
def add(self, title: str, description: str) -> Todo:
    """Add a new todo to storage.

    Args:
        title: Non-empty todo title (must be pre-validated by caller)
        description: Non-empty todo description (must be pre-validated by caller)

    Returns:
        The newly created Todo instance with assigned ID

    Preconditions:
        - title is non-empty (caller responsible for validation)
        - description is non-empty (caller responsible for validation)

    Postconditions:
        - Todo is added to internal storage
        - Todo has unique auto-incremented ID
        - _next_id is incremented
        - Todo.completed is False
    """
```

**Parameters**:

| Name | Type | Required | Constraints | Description |
|------|------|----------|-------------|-------------|
| `title` | `str` | Yes | Non-empty, pre-validated | Todo title |
| `description` | `str` | Yes | Non-empty, pre-validated | Todo description |

**Returns**:
- **Type**: `Todo`
- **Description**: The newly created todo with assigned ID
- **Fields**:
  - `id`: Auto-generated unique integer (1, 2, 3, ...)
  - `title`: The provided title (unchanged)
  - `description`: The provided description (unchanged)
  - `completed`: Always `False` for new todos

**Side Effects**:
1. Creates new `Todo` instance
2. Appends todo to `_todos` list
3. Increments `_next_id` counter
4. Returns the created todo

**Exceptions**: None (assumes valid input from caller)

**Example Usage**:
```python
service = TodoService()

# Add first todo
todo1 = service.add("Buy groceries", "Get milk, bread, and eggs")
assert todo1.id == 1
assert todo1.title == "Buy groceries"
assert todo1.description == "Get milk, bread, and eggs"
assert todo1.completed == False

# Add second todo
todo2 = service.add("Call dentist", "Schedule appointment")
assert todo2.id == 2
```

**Design Notes**:
- **No validation**: Service assumes CLI layer has validated inputs
- **ID assignment**: Sequential integers starting from 1
- **Immutability**: Returned Todo is mutable (needed for future update/complete features)
- **Thread safety**: Not required (single-threaded CLI application)

## Private Attributes

### _todos

**Type**: `list[Todo]`

**Description**: Internal list storing all Todo instances in insertion order.

**Access**: Private (name-mangled with single underscore)

**Initialization**: Empty list `[]` in `__init__`

**Operations**:
- Append: O(1) on each add
- Iteration: O(n) for list/search operations (future features)
- Search: O(n) linear scan by ID (future features)

**Not Exposed**: External code should not access `_todos` directly

### _next_id

**Type**: `int`

**Description**: Counter for generating auto-incrementing IDs.

**Access**: Private (name-mangled with single underscore)

**Initialization**: `1` in `__init__`

**Behavior**:
- Starts at 1 for first todo
- Increments after each successful add
- Never decrements (even if todos are deleted in future)
- Resets to 1 on application restart (new TodoService instance)

**Not Exposed**: External code should not access `_next_id` directly

## Constructor

### \_\_init\_\_()

**Signature**:
```python
def __init__(self) -> None:
    """Initialize empty todo storage with ID counter starting at 1."""
```

**Parameters**: None

**Behavior**:
1. Initialize `_todos` as empty list
2. Initialize `_next_id` to 1

**Example**:
```python
service = TodoService()
# service._todos == []
# service._next_id == 1
```

## Future Methods (Planned Interface)

These methods are NOT implemented in the current "Add" feature but are part of the planned interface for future features.

### list_all() - For View Feature

```python
def list_all(self) -> list[Todo]:
    """Return all todos in storage.

    Returns:
        List of all Todo instances (may be empty)
    """
```

### get_by_id() - For Update/Delete/Complete Features

```python
def get_by_id(self, todo_id: int) -> Todo | None:
    """Find todo by ID.

    Args:
        todo_id: The ID to search for

    Returns:
        Todo instance if found, None otherwise
    """
```

### update() - For Update Feature

```python
def update(self, todo_id: int, title: str | None = None,
           description: str | None = None) -> bool:
    """Update existing todo's title and/or description.

    Args:
        todo_id: ID of todo to update
        title: New title (if provided)
        description: New description (if provided)

    Returns:
        True if updated, False if todo not found
    """
```

### delete() - For Delete Feature

```python
def delete(self, todo_id: int) -> bool:
    """Delete todo by ID.

    Args:
        todo_id: ID of todo to delete

    Returns:
        True if deleted, False if todo not found
    """
```

### toggle_complete() - For Complete Feature

```python
def toggle_complete(self, todo_id: int) -> bool:
    """Toggle todo's completion status.

    Args:
        todo_id: ID of todo to toggle

    Returns:
        True if toggled, False if todo not found
    """
```

## Usage Pattern

### Singleton Pattern (Recommended)

**Approach**: Create single TodoService instance in main.py, share across handlers

**Example**:
```python
# src/main.py
from src.services.todo_service import TodoService

# Create singleton instance
todo_service = TodoService()

# Pass to handlers
if args.command == "add":
    from src.cli.add_handler import handle_add
    handle_add(args, todo_service)
```

**Rationale**:
- Maintains state across multiple commands in single session
- Simple and sufficient for CLI application
- No need for global variables or complex DI framework

### Alternative: Global Instance

**Approach**: Define module-level instance in todo_service.py

**Example**:
```python
# src/services/todo_service.py
class TodoService:
    # ... class definition ...

# Module-level singleton
_instance = TodoService()

def get_instance() -> TodoService:
    """Get the singleton TodoService instance."""
    return _instance
```

**Not Recommended**: Harder to test, couples callers to module structure

## Interface Guarantees

### Stability Guarantees

**Will Not Change**:
- `add()` signature (title, description → Todo)
- ID generation (sequential integers starting from 1)
- Return type (Todo instance)
- Non-mutating semantics (service doesn't modify input strings)

**May Change** (in future features):
- Additional methods (list_all, get_by_id, update, delete, toggle_complete)
- Additional optional parameters on existing methods
- Internal storage structure (list → dict for O(1) lookup)

### Type Safety

**All methods are fully typed**:
- Function signatures include complete type hints
- Return types explicitly declared
- Optional parameters use `| None` syntax (Python 3.10+)
- Type checking via mypy should pass with no errors

### Error Handling Philosophy

**Service Layer**: Assumes valid input (no validation exceptions)

**Rationale**:
- CLI layer is responsible for validation
- Service layer focuses on business logic
- Fail-fast at system boundary (CLI), not in service

**Future Error Cases**:
- "Todo not found" → return None or False (not exception)
- "Invalid ID" → return None or False (not exception)

## Testing Contract

### Unit Test Cases (Future)

If unit tests are added (not required for hackathon), test these scenarios:

**Test: Add single todo**
```python
service = TodoService()
todo = service.add("Test", "Description")
assert todo.id == 1
assert todo.title == "Test"
assert todo.description == "Description"
assert todo.completed == False
```

**Test: Add multiple todos (ID increment)**
```python
service = TodoService()
todo1 = service.add("First", "Desc 1")
todo2 = service.add("Second", "Desc 2")
todo3 = service.add("Third", "Desc 3")
assert todo1.id == 1
assert todo2.id == 2
assert todo3.id == 3
```

**Test: Independence of instances**
```python
service1 = TodoService()
service2 = TodoService()
todo1 = service1.add("Test", "Desc")
todo2 = service2.add("Test", "Desc")
assert todo1.id == 1
assert todo2.id == 1  # Different instances, independent counters
```

## Implementation Checklist

For the Add feature, TodoService must:

- ✅ Define `__init__` to initialize `_todos` and `_next_id`
- ✅ Implement `add(title: str, description: str) -> Todo`
- ✅ Create Todo instance with current `_next_id`
- ✅ Append todo to `_todos` list
- ✅ Increment `_next_id` after append
- ✅ Return the created Todo instance
- ✅ Include complete type hints on all methods
- ✅ Include docstrings following PEP 257
- ✅ Keep add() method under 20 lines (constitutional limit)

## Dependency Graph

```
TodoService (service layer)
    ↓ depends on
Todo (data model)
    ↓ imported from
src.models.todo

CLI Handler (presentation layer)
    ↓ depends on
TodoService (service layer)
    ↓ creates/uses
Todo instances
```

**Dependency Rule**: Service layer depends only on models, not on CLI layer. This enables testing and reuse.

## Summary

TodoService provides a clean, type-safe, single-responsibility interface for todo storage and operations:
- **Simple**: Single method (`add`) for current feature
- **Extensible**: Future methods planned but not implemented
- **Type-safe**: Full type hints, no runtime type errors
- **Stateful**: Maintains in-memory storage and ID counter
- **Singleton-friendly**: Designed for single shared instance

This contract serves as the specification for TodoService implementation and integration testing.
