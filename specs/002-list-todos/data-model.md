# Data Model: List Todos Feature

**Feature**: List Todos
**Date**: 2025-12-27
**Phase**: 1 (Design & Contracts)

## Overview

This document defines the data model for the "List Todos" feature. This feature reuses the existing Todo entity from the Add feature and extends the TodoService with a retrieval method. No new entities are introduced.

## Entities

### Todo (Existing)

The Todo entity is already defined in the Add Todo feature. No modifications needed.

**Reference**: See `/specs/001-add-todo/data-model.md` for complete Todo entity definition.

**Attributes** (for reference):
- `id: int` - Unique identifier
- `title: str` - Todo title
- `description: str` - Todo description
- `completed: bool` - Completion status (default: False)

**Usage in List Feature**:
- Retrieved from TodoService via `list_all()` method
- Displayed with all four attributes in formatted table
- `completed` field determines status indicator (✓ or ✗)

## Service Layer Extensions

### TodoService.list_all() Method

**Purpose**: Retrieve all todos for display

**Signature**:
```python
def list_all(self) -> list[Todo]:
    """Return all todos in storage.

    Returns:
        List of all Todo instances in storage order (may be empty)
    """
```

**Implementation**:
- Returns reference to internal `_todos` list
- No filtering or sorting applied
- Empty list if no todos exist

**Usage**:
- Called by `handle_list()` in list_handler
- Provides data for formatting and display

## Data Flow

### List Command Flow

```
User Input: `python src/main.py list`
    ↓
main.py routes to handle_list()
    ↓
handle_list() calls service.list_all()
    ↓
TodoService returns list[Todo]
    ↓
handle_list() formats todos as table
    ↓
Print formatted output to stdout
```

### Empty List Flow

```
User Input: `python src/main.py list`
    ↓
main.py routes to handle_list()
    ↓
handle_list() calls service.list_all()
    ↓
TodoService returns [] (empty list)
    ↓
handle_list() detects empty list
    ↓
Print "No todos found"
```

## Data Presentation

### Display Format

Each todo is formatted as a table row with four columns:

| Field | Source | Format | Example |
|-------|--------|--------|---------|
| ID | `todo.id` | Left-aligned, width 5 | `1    ` |
| Status | `todo.completed` | Unicode indicator, width 7 | `✗     ` or `✓     ` |
| Title | `todo.title` | Left-aligned, min width 20 | `Buy groceries       ` |
| Description | `todo.description` | Left-aligned, no truncation | `Get milk, bread, and eggs` |

### Status Indicator Logic

```python
status_symbol = "✓" if todo.completed else "✗"
```

- Completed (True) → ✓ (U+2713 CHECK MARK)
- Incomplete (False) → ✗ (U+2717 BALLOT X)

## Storage Model (No Changes)

### TodoService Internal Storage

**Data Structure**: `list[Todo]` (existing from Add feature)

**Storage Properties**:
- In-memory list
- Ordered by insertion (ID order)
- No modifications to storage structure

**New Access Pattern**:
- **Read All**: `list_all()` returns all todos
- **Existing**: `add()` appends new todos (from Add feature)

## Data Integrity

### Existing Constraints (From Add Feature)

- **Uniqueness**: Each todo has unique ID
- **Non-empty**: Titles and descriptions are non-empty
- **Ordering**: Todos maintain insertion order

### List Feature Requirements

- **Read-Only**: List operation doesn't modify todos
- **Complete Set**: All todos displayed, no filtering
- **Consistent Order**: Display matches storage order (by ID)

## Relationships

**No new relationships introduced**. Todo entities remain independent.

## State Transitions

**No state changes** in this feature. List operation is read-only.

Future features (Update, Complete) will modify todo state, but List only displays current state.

## Entity Access Patterns

### List All Todos

**Flow**: CLI → TodoService.list_all() → Return all todos → Format & Display

**Data Access**:
1. CLI calls `service.list_all()`
2. Service returns `_todos` list
3. CLI iterates over todos for formatting
4. CLI prints formatted table

**Performance**: O(n) where n = number of todos

### Empty List Check

**Flow**: CLI → TodoService.list_all() → Return [] → Display message

**Data Access**:
1. CLI calls `service.list_all()`
2. Service returns empty list `[]`
3. CLI checks `if not todos:`
4. CLI prints "No todos found"

**Performance**: O(1)

## Schema Evolution

### Current Version (List Feature)

No schema changes. Uses existing Todo entity.

### Future Considerations

**Potential Extensions** (NOT in scope):
- Add filtering: `list_all(completed: bool | None = None)` to filter by status
- Add sorting: `list_all(sort_by: str = "id")` to sort by different fields
- Add pagination: `list_all(offset: int, limit: int)` for large lists

**Migration Strategy**: Not needed. No schema changes.

## Summary

The data model for List feature is minimal:
- **Entities**: Reuses existing Todo entity (no changes)
- **Service Extension**: Adds `list_all()` method to TodoService
- **Data Flow**: Retrieval → Format → Display (read-only)
- **Storage**: No changes to existing in-memory list
- **Performance**: O(n) iteration for display, O(1) for empty check

This design follows constitutional principles (simple, no unnecessary complexity) and integrates cleanly with the Add feature infrastructure.
