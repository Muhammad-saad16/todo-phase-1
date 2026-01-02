# Data Model: Add Todo Feature

**Feature**: Add Todo
**Date**: 2025-12-27
**Phase**: 1 (Design & Contracts)

## Overview

This document defines the data entities, relationships, validation rules, and state management for the "Add Todo" feature. The data model is designed to support both the current "Add" feature and the four remaining features (View, Update, Delete, Complete).

## Entities

### Todo

The core entity representing a single todo item.

**Attributes**:

| Field | Type | Required | Default | Validation | Description |
|-------|------|----------|---------|------------|-------------|
| `id` | `int` | Yes | Auto-generated | Must be positive integer | Unique identifier, auto-incremented starting from 1 |
| `title` | `str` | Yes | None | Must be non-empty after `.strip()` | The todo's title (main description) |
| `description` | `str` | Yes | None | Must be non-empty after `.strip()` | Detailed description of the todo |
| `completed` | `bool` | No | `False` | None | Completion status flag |

**Invariants**:
1. Each todo must have a unique ID within the application session
2. IDs are sequential integers starting from 1
3. Title and description cannot be empty or whitespace-only
4. Once created, ID never changes
5. Completed status can be toggled (future feature)

**Python Implementation** (Dataclass):

```python
from dataclasses import dataclass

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

**Design Rationale**:
- Dataclass satisfies constitutional mandate (Principle I)
- Immutability not enforced (completed status needs mutation for future toggle feature)
- No methods on dataclass (follows anemic domain model - logic in service layer)
- Simple, type-safe, and sufficient for in-memory storage

## Relationships

### Current Feature (Add)
- **No relationships**: Todo entities are independent
- **Collection**: TodoService maintains a list of Todo instances
- **Lookup**: By ID (linear search through list)

### Future Features
- **View**: Display all todos (iterate list)
- **Update**: Find by ID, mutate title/description
- **Delete**: Find by ID, remove from list
- **Complete**: Find by ID, toggle completed flag

**No parent/child relationships or foreign keys needed** - todos are flat, independent entities.

## Validation Rules

### Pre-Creation Validation (CLI Layer)

Validation occurs **before** creating Todo instance to ensure data integrity.

**Rule V1: Title Validation**
- **Condition**: `title.strip() == ""`
- **Error**: "Title cannot be empty"
- **Action**: Do not create todo, exit with error message
- **Test Cases**:
  - Empty string `""` → FAIL
  - Whitespace only `"   "` → FAIL
  - Non-empty `"Buy groceries"` → PASS

**Rule V2: Description Validation**
- **Condition**: `description.strip() == ""`
- **Error**: "Description cannot be empty"
- **Action**: Do not create todo, exit with error message
- **Test Cases**:
  - Empty string `""` → FAIL
  - Whitespace only `"   "` → FAIL
  - Non-empty `"Get milk and bread"` → PASS

**Validation Order**:
1. Validate title first
2. If title fails, show error and exit (don't check description)
3. If title passes, validate description
4. If description fails, show error and exit
5. If both pass, proceed to create todo

### Service Layer Assumptions

TodoService assumes all inputs are pre-validated by CLI layer:
- Title is non-empty
- Description is non-empty
- No null/None values

This separation keeps service layer focused on business logic, not input validation.

## State Transitions

### Todo Lifecycle

```
[User Input]
    ↓
[Validation] → (FAIL) → [Error Message + Exit]
    ↓ (PASS)
[Create Todo with ID]
    ↓
[Add to Storage]
    ↓
[Todo: completed=False] ──(Future: Complete command)──> [Todo: completed=True]
    ↓                                                           ↓
[Todo exists in memory] ←───────────────(Future: Update)───────┘
    ↓
(Future: Delete command) → [Removed from storage]
```

**State Definitions**:
1. **Non-existent**: Todo not yet created
2. **Active (Incomplete)**: Todo created with `completed=False`
3. **Active (Complete)**: Todo created with `completed=True` (future feature)
4. **Deleted**: Todo removed from storage (future feature)

**State Rules**:
- Todos are created in "Active (Incomplete)" state
- Cannot transition from deleted back to active (deletion is permanent within session)
- Can toggle between complete/incomplete multiple times (future feature)

## Storage Model

### TodoService: In-Memory Storage

**Data Structure**: Python `list[Todo]`

**Storage Properties**:
- **Type**: In-memory list (session-scoped)
- **Initialization**: Empty list `[]` when TodoService is created
- **Growth**: Dynamic (list appends on each add)
- **Persistence**: None (all data lost on application exit)
- **Concurrency**: Not applicable (single-threaded CLI)

**TodoService Structure**:

```python
class TodoService:
    """Manages in-memory todo storage and operations.

    Attributes:
        _todos: Internal list storing all Todo instances
        _next_id: Counter for generating auto-incrementing IDs
    """

    def __init__(self) -> None:
        """Initialize empty todo storage."""
        self._todos: list[Todo] = []
        self._next_id: int = 1

    def add(self, title: str, description: str) -> Todo:
        """Add a new todo to storage.

        Args:
            title: Non-empty todo title (pre-validated)
            description: Non-empty todo description (pre-validated)

        Returns:
            The newly created Todo instance with assigned ID
        """
        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            completed=False
        )
        self._todos.append(todo)
        self._next_id += 1
        return todo
```

**ID Generation Strategy**:
- Start at 1 for first todo
- Increment counter after each add
- Counter never resets during session (even if todos deleted)
- Counter resets to 1 on application restart

**Search Strategy** (for future features):
```python
def get_by_id(self, todo_id: int) -> Todo | None:
    """Find todo by ID (linear search).

    Args:
        todo_id: The ID to search for

    Returns:
        Todo instance if found, None otherwise
    """
    for todo in self._todos:
        if todo.id == todo_id:
            return todo
    return None
```

**Performance Characteristics**:
- Add: O(1) - list append + increment
- Search by ID: O(n) - linear scan (acceptable for small N < 100)
- List all: O(n) - iterate all items
- Delete: O(n) - find + list.remove()

## Data Integrity Constraints

### Uniqueness Constraints
- **UC1**: Each todo must have a unique ID
  - **Enforcement**: Auto-incrementing counter guarantees uniqueness
  - **Validation**: No validation needed (guaranteed by design)

### Referential Integrity
- **Not applicable**: No foreign keys or relationships

### Business Rules
- **BR1**: Title cannot be empty
  - **Enforcement**: Pre-creation validation in CLI layer
  - **Error**: "Title cannot be empty"

- **BR2**: Description cannot be empty
  - **Enforcement**: Pre-creation validation in CLI layer
  - **Error**: "Description cannot be empty"

- **BR3**: IDs must be sequential positive integers
  - **Enforcement**: TodoService ID counter (1, 2, 3, ...)
  - **Validation**: Automatic via counter increment

### Data Quality Rules
- **DQ1**: Whitespace-only strings treated as empty
  - **Implementation**: `input.strip()` before validation

- **DQ2**: No maximum length constraints
  - **Rationale**: Feature spec does not define limits
  - **Implementation**: Accept any length string

## Entity Access Patterns

### Add Todo (Current Feature)
**Flow**: CLI → Validate → TodoService.add() → Return Todo → Print success

**Data Access**:
1. CLI receives title and description from command line
2. CLI validates inputs (strip + check empty)
3. CLI calls `service.add(title, description)`
4. Service creates Todo with next ID
5. Service appends to internal list
6. Service returns Todo instance
7. CLI prints "Todo #{id} added successfully"

### View All Todos (Future Feature)
**Flow**: CLI → TodoService.list_all() → Return todos → Print formatted list

### Update Todo (Future Feature)
**Flow**: CLI → TodoService.get_by_id() → Mutate fields → Print success

### Delete Todo (Future Feature)
**Flow**: CLI → TodoService.delete(id) → Remove from list → Print success

### Complete Todo (Future Feature)
**Flow**: CLI → TodoService.get_by_id() → Toggle completed → Print success

## Schema Evolution

### Version 1 (Current - Add Feature)
- Todo: id, title, description, completed
- No changes needed

### Future Considerations
**Potential Extensions** (NOT in scope for hackathon):
- Add `created_at: datetime` timestamp
- Add `priority: int` field (1-5 scale)
- Add `tags: list[str]` for categorization
- Add `due_date: datetime | None` for deadlines

**Migration Strategy** (if needed):
- Add new fields with default values to Todo dataclass
- Update service layer to handle new fields
- CLI handlers remain backward-compatible

**Current Scope**: No schema changes planned. Data model is finalized for all 5 basic features.

## Summary

The data model is simple, type-safe, and sufficient for all 5 planned features:
- **Todo entity**: 4 fields (id, title, description, completed)
- **Storage**: In-memory list managed by TodoService
- **Validation**: Pre-creation checks in CLI layer
- **Relationships**: None (flat structure)
- **State**: Simple lifecycle (create → active → optionally complete/delete)

This design follows constitutional mandates (dataclasses, type hints, separation of concerns) and supports future features without modification.
