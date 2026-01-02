# Service Interface Contract: TodoService Extension

**Feature**: List Todos
**Date**: 2025-12-27
**Version**: 1.0.0

## Overview

This document defines the extension to the existing `TodoService` class for the List Todos feature. A single new method (`list_all()`) is added to enable retrieval of all todos for display.

## TodoService Class Extension

### Existing Context

**Reference**: See `/specs/001-add-todo/contracts/service-interface.md` for the base TodoService definition.

**Existing Methods**:
- `__init__(self) -> None` - Initialize storage
- `add(self, title: str, description: str) -> Todo` - Add new todo

**Existing Attributes**:
- `_todos: list[Todo]` - Internal storage
- `_next_id: int` - ID counter

## New Method

### list_all()

Retrieve all todos from storage for display purposes.

**Signature**:
```python
def list_all(self) -> list[Todo]:
    """Return all todos in storage.

    Returns:
        List of all Todo instances in insertion order (may be empty)

    Performance:
        O(1) - returns reference to internal list

    Postconditions:
        - Returned list maintains insertion order (sorted by ID)
        - Empty list if no todos exist
        - Todos are not modified by this operation
    """
```

**Parameters**: None

**Returns**:
- **Type**: `list[Todo]`
- **Description**: All todos currently in storage
- **Order**: Insertion order (by ID, ascending)
- **Empty Case**: Returns `[]` if no todos exist

**Side Effects**: None (read-only operation)

**Exceptions**: None

**Example Usage**:
```python
service = TodoService()

# Empty list case
todos = service.list_all()
assert todos == []

# Add some todos
service.add("Buy groceries", "Get milk and bread")
service.add("Call dentist", "Schedule appointment")

# List all
todos = service.list_all()
assert len(todos) == 2
assert todos[0].id == 1
assert todos[0].title == "Buy groceries"
assert todos[1].id == 2
assert todos[1].title == "Call dentist"
```

**Design Notes**:
- **Read-Only**: Does not modify storage or todo state
- **Direct Reference**: Returns actual `_todos` list (not a copy)
  - Rationale: In-memory, single-session scope - no need for defensive copying
  - Alternative: Could return `list(self._todos)` for immutability
- **No Filtering**: Returns all todos without any filtering
- **No Sorting**: Returns in natural storage order (by ID)
- **Thread Safety**: Not required (single-threaded CLI application)

## Implementation Details

### Minimal Implementation

```python
def list_all(self) -> list[Todo]:
    """Return all todos in storage.

    Returns:
        List of all Todo instances in insertion order (may be empty)
    """
    return self._todos
```

**Line Count**: 4 lines (well under 20-line constitutional limit)

**Type Safety**: Full type hints present

**Complexity**: O(1) - direct attribute access

### Alternative Implementation (Defensive Copy)

```python
def list_all(self) -> list[Todo]:
    """Return all todos in storage.

    Returns:
        Copy of all Todo instances in insertion order (may be empty)
    """
    return list(self._todos)
```

**When to Use**: If immutability is critical (not needed for hackathon scope)

## Usage Pattern

### From CLI Handler

```python
# In handle_list() function
def handle_list(args, service: TodoService) -> None:
    """Handle the list command to display all todos."""
    todos = service.list_all()

    if not todos:
        print("No todos found")
        return

    # Format and print todos
    print_header()
    for todo in todos:
        print_todo_row(todo)
```

### Data Flow

```
CLI Handler (list_handler.py)
    ↓ calls
TodoService.list_all()
    ↓ returns
list[Todo] (or [])
    ↓ used by
Formatting Logic
    ↓ produces
Console Output
```

## Interface Guarantees

### Stability Guarantees

**Will Not Change**:
- `list_all()` signature (no parameters → list[Todo])
- Return type (list of Todo instances)
- Ordering (insertion order by ID)
- Empty list handling (returns [])

**May Change** (in future features):
- Could add optional parameters for filtering: `list_all(completed: bool | None = None)`
- Could add sorting: `list_all(sort_by: str = "id")`
- NOT IN CURRENT SCOPE

### Type Safety

**Full type annotations**:
```python
def list_all(self) -> list[Todo]:
```

**Type checking**: Should pass mypy with no errors

### Error Handling Philosophy

**Service Layer**: No exceptions for normal operations

**Rationale**:
- Empty list is valid state (not an error)
- Read operation has no failure modes
- Returns empty list `[]` when no todos exist

## Testing Contract

### Unit Test Cases (Future)

If unit tests are added (not required for hackathon), test these scenarios:

**Test: Empty list**
```python
service = TodoService()
todos = service.list_all()
assert todos == []
assert len(todos) == 0
```

**Test: List after adding todos**
```python
service = TodoService()
todo1 = service.add("First", "Description 1")
todo2 = service.add("Second", "Description 2")

todos = service.list_all()
assert len(todos) == 2
assert todos[0] == todo1
assert todos[1] == todo2
```

**Test: List maintains order**
```python
service = TodoService()
for i in range(5):
    service.add(f"Todo {i}", f"Desc {i}")

todos = service.list_all()
for i, todo in enumerate(todos, start=1):
    assert todo.id == i
```

**Test: Read-only operation**
```python
service = TodoService()
service.add("Test", "Description")

todos_before = service.list_all()
count_before = len(todos_before)

# Multiple reads shouldn't change state
todos_after = service.list_all()
count_after = len(todos_after)

assert count_before == count_after == 1
```

## Implementation Checklist

For the List feature, TodoService must:

- ✅ Implement `list_all(self) -> list[Todo]`
- ✅ Return reference to `_todos` attribute
- ✅ Handle empty list case (return [])
- ✅ Include complete type hints
- ✅ Include docstring following PEP 257
- ✅ Keep method under 20 lines (actually 1-4 lines)
- ✅ No side effects (read-only)

## Dependency Graph

```
TodoService.list_all() (new method)
    ↓ returns
list[Todo] (existing Todo model)

CLI Handler (list_handler.py)
    ↓ calls
TodoService.list_all()
    ↓ iterates
Todo instances for display
```

**Dependency Rule**: Service layer depends only on models (Todo), not on CLI layer.

## Comparison with Existing Method

### add() Method (Existing)

- **Purpose**: Create and store new todo
- **Parameters**: title, description
- **Returns**: Single Todo instance
- **Side Effects**: Modifies `_todos` list, increments `_next_id`
- **Complexity**: O(1)

### list_all() Method (New)

- **Purpose**: Retrieve all todos for display
- **Parameters**: None
- **Returns**: List of Todo instances
- **Side Effects**: None (read-only)
- **Complexity**: O(1)

**Both methods**:
- Have complete type hints
- Have docstrings
- Are under 20 lines
- Follow SOLID principles

## Future Method Additions (Not in Current Scope)

These methods are planned for future features but NOT implemented in List feature:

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
    """Update existing todo's title and/or description."""
```

### toggle_complete() - For Complete Feature

```python
def toggle_complete(self, todo_id: int) -> bool:
    """Toggle todo's completion status."""
```

## Summary

TodoService extension for List feature is minimal:
- **New Method**: `list_all()` - simple retrieval method
- **Implementation**: 1-4 lines of code
- **Type-Safe**: Full type hints
- **Read-Only**: No side effects
- **Simple**: Returns direct reference to internal list
- **Fast**: O(1) complexity

This extension follows constitutional principles (simplicity, single responsibility) and integrates cleanly with the existing TodoService design.
