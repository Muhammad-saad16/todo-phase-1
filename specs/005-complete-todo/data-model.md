# Data Model: Mark Complete Todo

**Feature**: 005-complete-todo
**Date**: 2025-12-27

## Overview

This feature uses the existing Todo dataclass model with no modifications. The `completed` boolean field already exists and is used by the list command to display status indicators.

## Entities

### Todo (EXISTING - No Changes)

**Location**: `src/models/todo.py`

**Definition**:
```python
@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique numeric identifier (auto-assigned)
        title: Todo title (required, non-empty)
        description: Todo description (required, non-empty)
        completed: Completion status (defaults to False)
    """

    id: int
    title: str
    description: str
    completed: bool = False
```

**Field Details**:

| Field | Type | Required | Default | Validation | Description |
|-------|------|----------|---------|------------|-------------|
| `id` | `int` | Yes | N/A | Auto-assigned by TodoService | Unique identifier, auto-increments |
| `title` | `str` | Yes | N/A | Non-empty (validated by add handler) | Todo title |
| `description` | `str` | Yes | N/A | Non-empty (validated by add handler) | Todo description |
| `completed` | `bool` | No | `False` | Boolean only | Completion status flag |

**Used By This Feature**:
- `completed` field: Toggled by `toggle_complete()` service method
- `id` field: Used to identify which todo to toggle

**State Transitions**:
```
Initial State: completed = False (when created via add command)
              ↓
Toggle Complete Command
              ↓
New State: completed = not completed
```

**Toggle Logic**:
```python
# Before toggle
todo.completed → False (or True)

# Toggle operation
todo.completed = not todo.completed

# After toggle
todo.completed → True (or False)
```

---

## Service Layer Model

### TodoService (MODIFIED - Add one method)

**Location**: `src/services/todo_service.py`

**Existing Methods** (unchanged):
- `add(title: str, description: str) -> Todo`
- `list_all() -> list[Todo]`
- `get_by_id(todo_id: int) -> Todo | None`
- `update(todo_id: int, title: str, description: str) -> bool`
- `delete(todo_id: int) -> bool`

**New Method**:
```python
def toggle_complete(self, todo_id: int) -> bool:
    """Toggle a todo's completion status.

    Args:
        todo_id: The ID of the todo to toggle

    Returns:
        True if todo was found and toggled, False otherwise
    """
    todo = self.get_by_id(todo_id)
    if todo is None:
        return False
    todo.completed = not todo.completed
    return True
```

**Method Signature**:
- **Input**: `todo_id: int` - ID of the todo to toggle
- **Output**: `bool` - Success flag (True if found and toggled, False if not found)
- **Side Effect**: Mutates `completed` field of the Todo object in `_todos` list

**Error Handling**:
- Returns `False` if `todo_id` does not exist in storage
- No exceptions raised (follows established pattern)

**Complexity**: O(n) for lookup via get_by_id(), acceptable for <100 todos per spec

---

## CLI Handler Model

### complete_handler (NEW)

**Location**: `src/cli/complete_handler.py`

**Function Signature**:
```python
def handle_complete(args: Namespace, service: TodoService) -> None:
    """Handle the complete command to toggle a todo's completion status.

    Args:
        args: Parsed command-line arguments containing todo ID
        service: TodoService instance for toggling completion status
    """
```

**Input Model**:
```python
args: Namespace
    └── id: int  # Todo ID to toggle (validated by argparse as integer)
```

**Output Model**:
- **Success**: Print status message and exit with code 0
- **Error**: Print error message and exit with code 1

**Message Formats**:
```python
# Success messages (context-aware)
"Todo #1 marked as complete"     # When toggled from False → True
"Todo #2 marked as incomplete"   # When toggled from True → False

# Error message
"Todo #99 not found"              # When ID doesn't exist
```

---

## State Management

### In-Memory Storage (EXISTING)

**Location**: `TodoService._todos` (private list)

**Type**: `list[Todo]`

**Operations**:
1. **Lookup**: `get_by_id(todo_id)` returns Todo or None
2. **Toggle**: Mutate `completed` field directly on Todo object
3. **Persistence**: In-memory only, cleared when application exits

**Concurrency**: Not applicable (single-threaded CLI application)

**State Invariants**:
- Each todo has unique ID (enforced by auto-increment)
- IDs never reused (even after delete)
- `completed` field is always boolean (enforced by dataclass type)

---

## Validation Rules

### Input Validation

**todo_id**:
- **Type**: Must be integer (enforced by argparse `type=int`)
- **Range**: No explicit range check (any int accepted, non-existent returns error)
- **Format**: Argparse handles non-integer input automatically

**completed field**:
- **Type**: Must be boolean (enforced by dataclass)
- **Values**: Only True or False (no null/None allowed by default)

### Business Rules

**Toggle Rules**:
1. Todo must exist in storage (checked via `get_by_id()`)
2. Toggle always flips boolean state (no idempotency)
3. Toggle does not affect other fields (title, description, id remain unchanged)

**Error Cases**:
1. **Non-existent ID**: Service returns False, handler prints error
2. **Non-integer ID**: argparse rejects before handler executes
3. **Empty list**: Service returns False (get_by_id returns None)

---

## Data Flow

### Complete Command Flow

```
User Input: python src/main.py complete 1
    ↓
argparse: Validate ID as integer
    ↓
main.py: Route to handle_complete(args, service)
    ↓
handle_complete: Call service.toggle_complete(args.id)
    ↓
toggle_complete: Lookup todo via get_by_id()
    ↓
    ├─ If found: Toggle completed field, return True
    │      ↓
    │  handle_complete: Get updated todo, check status, print success message
    │      ↓
    │  Exit code 0
    │
    └─ If not found: Return False
           ↓
       handle_complete: Print error message, exit code 1
```

### State Mutation

```
Before: _todos = [Todo(id=1, title="Buy milk", description="...", completed=False)]
                    ↓
User runs: python src/main.py complete 1
                    ↓
After:  _todos = [Todo(id=1, title="Buy milk", description="...", completed=True)]
                    ↓
User runs: python src/main.py complete 1 (again)
                    ↓
After:  _todos = [Todo(id=1, title="Buy milk", description="...", completed=False)]
```

---

## Schema (Dataclass Definition)

### Todo Schema

```python
# src/models/todo.py (NO CHANGES)

from dataclasses import dataclass

@dataclass
class Todo:
    id: int              # Primary key (auto-increment)
    title: str           # Required, non-empty
    description: str     # Required, non-empty
    completed: bool = False  # Default False, toggled by this feature
```

**No Migration Required**: Field already exists with default value False.

---

## Relationships

### Entity Relationships

**TodoService → Todo**:
- One-to-Many: TodoService manages multiple Todo instances
- Composition: TodoService owns and controls lifecycle of Todos
- Access: Via `_todos` list (private, in-memory)

**complete_handler → TodoService**:
- Dependency: Handler depends on service for business logic
- Injection: Service passed as parameter (dependency injection pattern)

**main.py → complete_handler**:
- Control Flow: main.py invokes handler based on command argument
- Stateless: Handler has no state, receives service on each call

---

## Performance Characteristics

### Time Complexity

| Operation | Complexity | Justification |
|-----------|-----------|---------------|
| `get_by_id()` | O(n) | Linear search through list |
| `toggle_complete()` | O(n) | Dominated by get_by_id() lookup |
| Total toggle | O(n) | Single lookup + boolean flip |

**Note**: O(n) is acceptable for <100 todos per spec (SC-005: under 10ms)

### Space Complexity

| Operation | Complexity | Justification |
|-----------|-----------|---------------|
| `toggle_complete()` | O(1) | No new allocations, mutates in-place |
| Message strings | O(1) | Fixed-size format strings |

---

## Consistency Guarantees

**Atomicity**: Not applicable (no transactions in in-memory list)

**Consistency**:
- Type safety enforced by dataclass
- Boolean toggle always produces valid state (True ↔ False)

**Isolation**: Not applicable (single-threaded)

**Durability**: Not applicable (in-memory only, no persistence)

---

## Testing Implications

### Test Data Setup

```python
# Create test service with sample todos
service = TodoService()
service.add("Buy milk", "From grocery store")  # ID 1, completed=False
service.add("Read book", "Chapter 5")          # ID 2, completed=False
service.add("Exercise", "30 min cardio")       # ID 3, completed=False
```

### State Verification

```python
# Toggle and verify
service.toggle_complete(1)
todo = service.get_by_id(1)
assert todo.completed == True  # Verify toggle worked

# Toggle again
service.toggle_complete(1)
todo = service.get_by_id(1)
assert todo.completed == False  # Verify toggle reversed
```

### Edge Cases

```python
# Non-existent ID
result = service.toggle_complete(99)
assert result == False  # Should return False, not raise exception

# Empty list
empty_service = TodoService()
result = empty_service.toggle_complete(1)
assert result == False  # Should handle gracefully
```

---

## Conclusion

**Data Model Status**: ✅ Complete - No new entities required

**Key Points**:
1. Todo model already supports completion feature (no changes needed)
2. Single new service method: `toggle_complete()`
3. Single new CLI handler: `handle_complete()`
4. All type safety enforced by existing dataclass
5. No database schema changes (in-memory only)
6. No migration required

**Next**: Generate API contracts
