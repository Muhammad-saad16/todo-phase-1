# Data Model: Interactive Mode

**Feature**: 006-interactive-mode
**Date**: 2025-12-28
**Purpose**: Define data structures and state for interactive REPL mode

## Overview

Interactive Mode introduces **no new data models**. It reuses existing entities (Todo, TodoService) and adds three new functions to src/main.py for session management. The key architectural change is lifecycle: TodoService instance now persists across multiple commands instead of single command execution.

## Entities

### Existing Entities (No Changes)

#### Todo (dataclass)
- **Location**: src/models/todo.py
- **Fields**:
  - `id: int` - Unique identifier
  - `title: str` - Todo title
  - `description: str` - Todo description
  - `completed: bool` - Completion status (default False)
- **Validation**: Handled by TodoService methods
- **State Transitions**: None - immutable fields except `completed`

#### TodoService (class)
- **Location**: src/services/todo_service.py
- **Fields**:
  - `_todos: list[Todo]` - In-memory list of todos
  - `_next_id: int` - Counter for generating unique IDs
- **Methods**:
  - `add(title: str, description: str) -> Todo`
  - `list_all() -> list[Todo]`
  - `get_by_id(todo_id: int) -> Todo | None`
  - `update(todo_id: int, title: str, description: str) -> bool`
  - `delete(todo_id: int) -> bool`
  - `toggle_complete(todo_id: int) -> bool`
- **Lifecycle Change**:
  - **Before (Command Mode)**: New instance per command execution → destroyed after command
  - **After (Interactive Mode)**: Single instance created at session start → persists until exit

### New Functions (No New Data Structures)

All new code exists in src/main.py as module-level functions. No classes, no state beyond the TodoService instance passed as parameter.

#### run_interactive(service: TodoService) -> None
- **Purpose**: Main interactive REPL loop
- **Parameters**:
  - `service`: Persistent TodoService instance
- **Returns**: None (exits when user types 'exit' or Ctrl+C)
- **State**: No instance state, uses local variables only
- **Side Effects**: Prints welcome message, displays prompts, calls parse_and_execute in loop

#### parse_and_execute(user_input: str, service: TodoService) -> bool
- **Purpose**: Parse user input and route to appropriate handler
- **Parameters**:
  - `user_input`: Raw string from input() prompt
  - `service`: TodoService instance to pass to handlers
- **Returns**: bool (True if user typed 'exit', False otherwise)
- **State**: No state, pure function (same input → same output)
- **Side Effects**: Calls existing handlers which print messages and modify service

#### show_help() -> None
- **Purpose**: Display list of available commands
- **Parameters**: None
- **Returns**: None
- **State**: No state, pure function
- **Side Effects**: Prints help text to stdout

## State Management

### Session State

**Persistent State** (lives for duration of interactive session):
- `TodoService` instance created in main() before calling run_interactive()
- Contains `_todos` list and `_next_id` counter
- Modified by handlers (add/update/delete/complete)
- Destroyed when session exits (no persistence to disk)

**Transient State** (lives for single command):
- `user_input` string from input() prompt
- Parsed arguments from shlex.split()
- `Namespace` object constructed for handler
- All destroyed after command executes

### State Transitions

```
Application Start (No Args)
    ↓
Create TodoService Instance
    ↓
Enter Interactive Mode
    ↓
Display Welcome Message
    ↓
    ┌───────────────────────────────┐
    │  REPL Loop (Repeats)          │
    │  1. Display Prompt "todo> "   │
    │  2. Get User Input            │
    │  3. Parse Input               │
    │  4. Route to Handler          │
    │  5. Handler Modifies Service  │
    └───────────────────────────────┘
    ↓
User Types 'exit' or Ctrl+C
    ↓
Display Goodbye Message
    ↓
Exit (Destroy TodoService)
```

### Command-Specific State Flows

**Add Command**:
```
User: add "Title" "Desc"
    ↓
Parse: ["add", "Title", "Desc"]
    ↓
Create Namespace(command="add", title="Title", description="Desc")
    ↓
Call handle_add(args, service)
    ↓
Service._todos.append(new_todo), Service._next_id += 1
    ↓
Print "Todo #N added successfully"
    ↓
Return to Prompt (Service persists with new todo)
```

**List Command**:
```
User: list
    ↓
Parse: ["list"]
    ↓
Create Namespace(command="list")
    ↓
Call handle_list(args, service)
    ↓
Read Service._todos (no modification)
    ↓
Print table with all todos
    ↓
Return to Prompt (Service unchanged)
```

**Exit Command**:
```
User: exit
    ↓
Parse: ["exit"]
    ↓
Detect exit command (parse_and_execute returns True)
    ↓
Break REPL loop
    ↓
Print "Goodbye!"
    ↓
Return from run_interactive()
    ↓
main() exits, Python destroys TodoService
```

## Validation Rules

No new validation needed. Existing handlers enforce:

- **Add**: Title and description non-empty (FR-006 from spec 001-add-todo)
- **Update**: ID exists, title and description non-empty (FR from spec 003-update-todo)
- **Delete**: ID exists (FR from spec 004-delete-todo)
- **Complete**: ID exists (FR from spec 005-complete-todo)

Interactive mode adds:
- **Command Validation**: Command must be one of [add, list, update, delete, complete, help, exit]
- **Argument Count**: Each command requires specific number of arguments
- **Quote Handling**: shlex.split() handles quotes, raises ValueError on unclosed quotes

## Error Handling

### Command Parsing Errors

```python
# Invalid command
User: "foo"
    → parse_and_execute detects unknown command
    → Print "Unknown command: foo. Type 'help' for available commands."
    → Return to prompt (no sys.exit)

# Wrong argument count
User: "add"  (missing title and description)
    → argparse raises error when creating Namespace
    → Print specific error message
    → Return to prompt (no sys.exit)

# Unclosed quotes
User: "add "Title  (missing closing quote)
    → shlex.split() raises ValueError
    → Catch exception, print error
    → Return to prompt
```

### Handler Errors (Existing)

```python
# Todo not found
User: "delete 99"
    → handle_delete calls service.delete(99)
    → Returns False (ID doesn't exist)
    → Prints "Todo #99 not found"
    → Calls sys.exit(1)
    → Interactive mode catches SystemExit
    → Return to prompt (session continues)
```

### Session Interruption

```python
# Ctrl+C during input
User: <Ctrl+C>
    → input() raises KeyboardInterrupt
    → Catch in run_interactive()
    → Print "\nGoodbye!"
    → Exit cleanly (no traceback)

# Ctrl+D / EOF
User: <Ctrl+D>
    → input() raises EOFError
    → Catch in run_interactive()
    → Print "Goodbye!"
    → Exit cleanly
```

## Performance Characteristics

- **Memory**: O(n) where n = number of todos in session (same as command mode)
- **Time Complexity**:
  - Command parsing: O(m) where m = length of input string (typically <100 chars)
  - Handler execution: O(n) for list/get_by_id/update/delete/complete (linear search)
  - add: O(1) append operation
- **Scalability**: Supports 100+ todos per constitutional scope, no performance degradation expected

## Thread Safety

Not applicable - single-threaded application. Interactive mode is synchronous: one command executed at a time, no concurrent access to TodoService.

## Summary

Interactive Mode introduces zero new data models. It adds three stateless functions that orchestrate existing handlers and manage session lifecycle. The only architectural change is TodoService instance persistence across commands instead of single command execution. This minimal design achieves maximum code reuse (DRY) while meeting all functional requirements.

**Next**: Generate contracts/ directory with function contracts
