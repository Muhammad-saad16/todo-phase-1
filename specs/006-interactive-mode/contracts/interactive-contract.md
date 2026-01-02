# Interactive Mode Function Contracts

**Feature**: 006-interactive-mode
**Date**: 2025-12-28
**Purpose**: Define contracts for interactive mode functions in src/main.py

## Function: run_interactive

**Location**: `src/main.py` (module level)

### Signature
```python
def run_interactive(service: TodoService) -> None:
    """Run interactive REPL with persistent TodoService.

    Displays welcome message, enters input loop, processes commands,
    and exits gracefully on 'exit' command or Ctrl+C.

    Args:
        service: TodoService instance that persists across all commands

    Returns:
        None (function exits when user requests exit)
    """
```

### Input Contract

**Parameters**:
- `service: TodoService` (required)
  - Must be initialized TodoService instance
  - Will be modified by commands (add/update/delete/complete)
  - State persists across all commands in session

**Preconditions**:
- service is a valid TodoService instance
- service._todos is initialized (empty list acceptable)
- service._next_id is initialized (typically 1 for empty service)

### Output Contract

**Returns**: `None`
- Function does not return a value
- Exits when user types 'exit' or presses Ctrl+C/Ctrl+D

**Side Effects**:
- Prints welcome message to stdout
- Prints usage hint to stdout
- Enters input loop displaying "todo> " prompt
- Calls parse_and_execute for each user input
- Prints "Goodbye!" message before exiting
- Modifies service state via command handlers

**Exceptions**:
- Does NOT raise exceptions (catches KeyboardInterrupt and EOFError internally)
- Exits cleanly on Ctrl+C, Ctrl+D

### Behavior

**Welcome Sequence**:
```
Todo CLI - Interactive Mode
Type 'help' for available commands or 'exit' to quit
todo>
```

**Command Loop**:
1. Display prompt "todo> "
2. Wait for user input (blocking)
3. Pass input to parse_and_execute
4. If parse_and_execute returns True (exit requested), break loop
5. Repeat from step 1

**Exit Conditions**:
- User types 'exit' → parse_and_execute returns True → print "Goodbye!" → return
- User presses Ctrl+C → KeyboardInterrupt caught → print "\nGoodbye!" → return
- User presses Ctrl+D → EOFError caught → print "Goodbye!" → return

### Examples

```python
# Example 1: Interactive session with multiple commands
service = TodoService()
run_interactive(service)
# User session:
# todo> add "Task" "Description"
# Todo #1 added successfully
# todo> list
# [displays todo]
# todo> exit
# Goodbye!
# Function returns

# Example 2: Empty input handling
service = TodoService()
run_interactive(service)
# User session:
# todo> <Enter>
# todo> <Enter>
# todo> exit
# Goodbye!

# Example 3: Ctrl+C exit
service = TodoService()
run_interactive(service)
# User session:
# todo> add "Test" "Test"
# Todo #1 added successfully
# todo> <Ctrl+C>
#
# Goodbye!
```

### Performance

- **Time Complexity**: O(1) per loop iteration (excluding handler execution)
- **Space Complexity**: O(1) local variables
- **Blocking**: Yes - blocks on input() waiting for user

---

## Function: parse_and_execute

**Location**: `src/main.py` (module level)

### Signature
```python
def parse_and_execute(user_input: str, service: TodoService) -> bool:
    """Parse and execute user command, return True if exit requested.

    Parses input using shlex, routes to appropriate handler, catches
    SystemExit to prevent session termination on errors.

    Args:
        user_input: Raw string from input() prompt
        service: TodoService instance to pass to handlers

    Returns:
        True if user typed 'exit', False otherwise
    """
```

### Input Contract

**Parameters**:
- `user_input: str` (required)
  - Raw string from user (may contain quotes, spaces, special chars)
  - May be empty string
  - May contain unclosed quotes (handled gracefully)

- `service: TodoService` (required)
  - TodoService instance to pass to handlers
  - May be modified by handlers (add/update/delete/complete)

**Preconditions**:
- user_input is a string (empty acceptable)
- service is valid TodoService instance

### Output Contract

**Returns**: `bool`
- `True` if user typed 'exit' command
- `False` for all other commands (including errors)

**Side Effects**:
- Calls appropriate handler based on command
- Handlers print messages to stdout
- Handlers modify service state (add/update/delete/complete)
- Prints error messages for invalid commands
- Catches SystemExit from handlers (prevents session termination)

**Exceptions**:
- Does NOT raise exceptions (catches all internally)
- ValueError from shlex.split (unclosed quotes) caught and handled

### Behavior

**Parse Phase**:
1. Strip whitespace from user_input
2. If empty → return False (no command)
3. Call shlex.split(user_input)
4. If ValueError (unclosed quotes) → print error → return False

**Command Routing**:
- Command is parts[0] (first element after split)
- Route to handler based on command:
  - `"add"` → create Namespace(command="add", title=parts[1], description=parts[2])
  - `"list"` → create Namespace(command="list")
  - `"update"` → create Namespace(command="update", id=int(parts[1]), title=parts[2], description=parts[3])
  - `"delete"` → create Namespace(command="delete", id=int(parts[1]))
  - `"complete"` → create Namespace(command="complete", id=int(parts[1]))
  - `"help"` → call show_help()
  - `"exit"` → return True
  - Unknown command → print error message → return False

**Handler Execution**:
- Wrap handler call in try/except SystemExit
- SystemExit caught → pass (error already printed by handler)
- Continue session (return False)

### Examples

```python
# Example 1: Add command
service = TodoService()
result = parse_and_execute('add "Title" "Description"', service)
# Prints: Todo #1 added successfully
# Returns: False
# service now contains 1 todo

# Example 2: List command
service = TodoService()
service.add("Task", "Desc")
result = parse_and_execute("list", service)
# Prints: table with 1 todo
# Returns: False

# Example 3: Exit command
service = TodoService()
result = parse_and_execute("exit", service)
# Returns: True (no print)

# Example 4: Invalid command
service = TodoService()
result = parse_and_execute("foo", service)
# Prints: Unknown command: foo. Type 'help' for available commands.
# Returns: False

# Example 5: Empty input
service = TodoService()
result = parse_and_execute("", service)
# Returns: False (silent, no print)

# Example 6: Unclosed quotes
service = TodoService()
result = parse_and_execute('add "Title', service)
# Prints: Error: Unclosed quotes in input
# Returns: False

# Example 7: Handler error (todo not found)
service = TodoService()
result = parse_and_execute("delete 99", service)
# Prints: Todo #99 not found
# Returns: False (SystemExit caught, session continues)
```

### Error Handling

| Error | Behavior |
|-------|----------|
| Empty input | Return False (silent) |
| Unknown command | Print error + hint to use 'help', return False |
| Unclosed quotes (shlex ValueError) | Print error, return False |
| Wrong argument count | Print error, return False |
| Invalid ID (not an integer) | Catch ValueError, print error, return False |
| Todo not found (handler sys.exit) | Catch SystemExit, return False (error already printed) |

### Performance

- **Time Complexity**: O(m + n) where m=input length, n=todos for get_by_id
- **Space Complexity**: O(m) for parsed parts list
- **Blocking**: No - executes synchronously then returns

---

## Function: show_help

**Location**: `src/main.py` (module level)

### Signature
```python
def show_help() -> None:
    """Display available commands in interactive mode.

    Prints list of all 7 commands with syntax and brief descriptions.
    """
```

### Input Contract

**Parameters**: None

**Preconditions**: None

### Output Contract

**Returns**: `None`

**Side Effects**:
- Prints help text to stdout

**Exceptions**: None

### Behavior

**Output Format**:
```
Available commands:
  add "title" "description"  - Add a new todo
  list                       - List all todos
  update <id> "title" "desc" - Update existing todo
  delete <id>                - Delete todo by ID
  complete <id>              - Toggle todo completion status
  help                       - Show this help message
  exit                       - Exit interactive mode
```

### Examples

```python
# Example 1: Display help
show_help()
# Prints help text (no return value)
```

### Performance

- **Time Complexity**: O(1) - fixed output
- **Space Complexity**: O(1) - no allocation
- **Blocking**: No - prints and returns immediately

---

## Integration Contracts

### main() Function Modification

**Existing Signature**:
```python
def main() -> None:
    """Main entry point for Todo CLI application."""
```

**New Behavior**:
```python
def main() -> None:
    """Main entry point for Todo CLI application."""
    if len(sys.argv) == 1:
        # Interactive mode
        service = TodoService()
        run_interactive(service)
    else:
        # Command-line mode (existing logic)
        parser = create_parser()
        args = parser.parse_args()
        service = TodoService()
        # ... existing command routing ...
```

**Contract Change**:
- **Before**: Always parses sys.argv with argparse, executes single command, exits
- **After**: Checks sys.argv length → interactive mode if len==1, command mode if len>1
- **Backward Compatibility**: Command-line mode behavior unchanged (spec FR-017)

### Namespace Objects

**Contract**: Synthetic Namespace objects must match existing handler expectations

**add command**:
```python
Namespace(command="add", title=str, description=str)
```

**list command**:
```python
Namespace(command="list")
```

**update command**:
```python
Namespace(command="update", id=int, title=str, description=str)
```

**delete command**:
```python
Namespace(command="delete", id=int)
```

**complete command**:
```python
Namespace(command="complete", id=int)
```

---

## Summary

Three new functions with clear contracts:
1. **run_interactive**: Session manager (REPL loop, welcome/goodbye messages)
2. **parse_and_execute**: Command dispatcher (parse, route, handle errors)
3. **show_help**: Help text display (print command list)

All functions:
- Under 20 lines (constitutional compliance)
- Complete type hints (Args and Returns documented)
- No exceptions raised (all errors handled internally)
- Stateless (no instance variables, pure functions)
- Reuse existing handlers (DRY principle)

**Next**: Generate quickstart.md for 5-minute implementation guide
