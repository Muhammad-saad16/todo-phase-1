# Research: Interactive Mode Implementation

**Feature**: 006-interactive-mode
**Date**: 2025-12-28
**Purpose**: Resolve technical decisions for implementing interactive REPL with persistent TodoService

## Research Questions

### Q1: How to detect interactive vs command-line mode?

**Decision**: Check `len(sys.argv) == 1` in main()

**Rationale**:
- `sys.argv[0]` is always the script name
- `len(sys.argv) == 1` means no additional arguments → interactive mode
- `len(sys.argv) > 1` means command provided → command-line mode
- Simple, explicit, Pythonic

**Alternatives Considered**:
- Check for specific `--interactive` flag: Rejected - adds friction, users want zero-config interactive mode
- Use argparse with `nargs='?'`: Rejected - more complex, less explicit, harder to read

**Implementation**:
```python
def main() -> None:
    if len(sys.argv) == 1:
        run_interactive()  # Interactive mode
    else:
        run_command_mode()  # Command-line mode (existing behavior)
```

---

### Q2: How to parse user input with quote handling?

**Decision**: Use `shlex.split()` from Python standard library

**Rationale**:
- Standard shell-like quote parsing (handles `"foo bar"` and `'foo bar'`)
- Handles escaped quotes correctly (`"Bob\'s PR"`)
- Part of stdlib (no external dependencies)
- Well-tested, battle-hardened
- Proper handling of edge cases (unclosed quotes, backslashes)

**Alternatives Considered**:
- Manual string splitting with `str.split()`: Rejected - doesn't handle quotes, would break on `add "Title with spaces"`
- regex-based parsing: Rejected - complex, error-prone, hard to maintain
- `cmd.Cmd` module: Rejected - overkill, adds state management we don't need

**Implementation**:
```python
import shlex

def parse_input(user_input: str) -> list[str]:
    """Parse user input handling quotes like shell."""
    try:
        return shlex.split(user_input)
    except ValueError:  # Unclosed quotes
        return []  # Treat as invalid input
```

---

### Q3: How to reuse existing command handlers without modifying them?

**Decision**: Create synthetic `Namespace` objects and call existing handlers directly

**Rationale**:
- Existing handlers expect `argparse.Namespace` objects with specific attributes
- We can construct Namespace manually: `Namespace(command="add", title="...", description="...")`
- Zero modifications to existing handlers (DRY principle)
- Maintains identical behavior between modes

**Alternatives Considered**:
- Refactor handlers to accept plain arguments: Rejected - violates DRY, requires changing 5 handlers
- Create wrapper functions: Rejected - adds indirection without benefit
- Use argparse to parse interactive input: Rejected - argparse designed for sys.argv, not interactive strings

**Implementation**:
```python
from argparse import Namespace

# For "add" command
args = Namespace(command="add", title=parts[1], description=parts[2])
handle_add(args, service)

# For "update" command
args = Namespace(command="update", id=int(parts[1]), title=parts[2], description=parts[3])
handle_update(args, service)
```

---

### Q4: How to prevent sys.exit() from terminating interactive session?

**Decision**: Wrap handler calls in try/except to catch SystemExit

**Rationale**:
- Existing handlers call `sys.exit(1)` on errors
- SystemExit is an exception (not inherited from Exception)
- Catching SystemExit prevents session termination
- Preserves existing handler error reporting (error message already printed)

**Alternatives Considered**:
- Modify handlers to return error codes: Rejected - violates DRY, changes 5 files
- Use subprocess to isolate handlers: Rejected - massive overhead, loses shared TodoService
- Monkey-patch sys.exit: Rejected - fragile, hard to reason about

**Implementation**:
```python
try:
    handle_delete(args, service)
except SystemExit:
    pass  # Error already printed by handler, continue session
```

---

### Q5: How to handle Ctrl+C gracefully?

**Decision**: Use try/except KeyboardInterrupt around input() loop

**Rationale**:
- `input()` raises KeyboardInterrupt on Ctrl+C
- Catching it allows clean exit message
- Standard Python pattern for REPLs
- Works cross-platform (Linux, macOS, Windows)

**Alternatives Considered**:
- `signal.signal(signal.SIGINT, handler)`: Rejected - overkill, platform-specific (no SIGINT on Windows)
- Ignore KeyboardInterrupt: Rejected - would show traceback
- Use readline module: Rejected - not in stdlib on Windows, adds complexity

**Implementation**:
```python
def run_interactive(service: TodoService) -> None:
    print("Todo CLI - Interactive Mode")
    print("Type 'help' for available commands or 'exit' to quit")

    try:
        while True:
            user_input = input("todo> ")
            # ... handle command ...
    except KeyboardInterrupt:
        print("\nGoodbye!")
```

---

### Q6: How to organize interactive mode code in main.py?

**Decision**: Add 3 new functions at module level, update main() to route

**Rationale**:
- `run_interactive(service: TodoService) -> None`: Main REPL loop (~18 lines)
- `parse_and_execute(user_input: str, service: TodoService) -> bool`: Command dispatcher (~15 lines), returns True for 'exit'
- `show_help() -> None`: Display command list (~8 lines)
- All functions under 20-line limit
- Single Responsibility: each function has one job
- main() becomes simple router (3 lines)

**Alternatives Considered**:
- Single large function: Rejected - would exceed 20-line limit
- Separate module (src/cli/interactive.py): Rejected - overkill for 3 functions, adds file
- Class-based approach: Rejected - no state to manage, functions sufficient

**Structure**:
```python
# Existing imports + new ones
import shlex
from argparse import Namespace

# Existing functions (create_parser, _add_*_parser helpers, main)

def show_help() -> None:
    """Display available commands in interactive mode."""
    # Print help text (8 lines)

def parse_and_execute(user_input: str, service: TodoService) -> bool:
    """Parse and execute user command, return True if exit requested."""
    # Parse with shlex, route to handlers, return exit flag (15 lines)

def run_interactive(service: TodoService) -> None:
    """Run interactive REPL with persistent TodoService."""
    # Welcome, loop with input(), call parse_and_execute (18 lines)

def main() -> None:
    """Main entry point - route to interactive or command mode."""
    if len(sys.argv) == 1:
        service = TodoService()
        run_interactive(service)
    else:
        # Existing command-line mode logic
```

---

### Q7: How to handle empty input gracefully?

**Decision**: Check if input is empty/whitespace, show prompt again

**Rationale**:
- Empty input (just pressing Enter) is common user behavior
- Silent ignore (redisplay prompt) provides best UX
- No error message needed - user just wants to see prompt again
- Matches behavior of bash, python REPL, node REPL

**Alternatives Considered**:
- Show error message: Rejected - noisy, annoying for common action
- Exit on empty input: Rejected - surprising behavior
- Show help on empty input: Rejected - verbose, not requested

**Implementation**:
```python
user_input = input("todo> ").strip()
if not user_input:
    continue  # Redisplay prompt
```

---

### Q8: What should 'help' command display?

**Decision**: List 7 commands with one-line descriptions

**Rationale**:
- Users need quick reference for available commands
- One-line per command is sufficient (detailed errors on wrong usage)
- Matches spec assumption: "Simple list with one-line descriptions"
- Fits in ~8 lines (under 20-line limit)

**Format**:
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

---

## Best Practices Applied

### Python REPL Patterns
- Welcome message on startup (industry standard)
- Prompt with context ("todo> " indicates todo app)
- Graceful Ctrl+C handling (KeyboardInterrupt)
- Clean exit message ("Goodbye!")
- Empty input handling (silent continue)

### Error Handling
- Reuse existing handler error messages (DRY)
- Catch SystemExit to prevent session termination
- Invalid command shows helpful message (spec FR-020)
- Unclosed quotes treated as invalid input (shlex.split exception)

### Code Organization
- Functions under 20 lines (constitutional requirement)
- Single Responsibility Principle (each function one job)
- DRY: zero modifications to existing handlers
- Type hints on all functions (constitutional requirement)

### Backward Compatibility
- Command-line mode preserved exactly (spec FR-017)
- Existing handlers unchanged (spec FR-013)
- Same validation and error messages in both modes

---

## Performance Considerations

- shlex.split(): O(n) where n=length of input string, negligible for typical command length (<100 chars)
- Namespace creation: O(1), minimal overhead
- No additional data structures or caching needed
- Input loop has no measurable performance impact (<1ms per iteration)
- Target <100ms response time easily achieved (most time in handler logic)

---

## Security Considerations

- No eval() or exec() (command routing via explicit if/elif)
- shlex.split() is safe (no code execution, only string parsing)
- Input length not restricted (Python handles large strings gracefully)
- No file I/O or network operations in interactive mode
- Same validation as command-line mode (existing handlers enforce)

---

## Testing Strategy

Manual test script will cover:
1. **Interactive mode entry**: Run with no args → see welcome/prompt
2. **All 7 commands**: add, list, update, delete, complete, help, exit
3. **Data persistence**: add 3 → list → complete 1 → list → delete 1 → list (verify state)
4. **Error handling**: invalid command, wrong arguments, non-existent ID
5. **Edge cases**: empty input, Ctrl+C, Ctrl+D, quotes in input
6. **Backward compatibility**: command-line mode still works

---

## Summary

All technical questions resolved with stdlib-only solutions. Implementation requires 3 new functions in src/main.py, all under 20-line limit. Existing handlers reused without modification (DRY). Design achieves constitutional compliance and meets all functional requirements from spec.

**Next Phase**: Generate data-model.md and contracts/
