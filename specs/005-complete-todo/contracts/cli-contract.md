# CLI Contract: handle_complete()

**Feature**: 005-complete-todo
**Date**: 2025-12-27
**Contract Type**: CLI Handler Function

## Function Signature

```python
def handle_complete(args: Namespace, service: TodoService) -> None:
    """Handle the complete command to toggle a todo's completion status.

    Args:
        args: Parsed command-line arguments containing todo ID
        service: TodoService instance for toggling completion status
    """
```

## Contract Specification

### Input Contract

**Parameter 1**: `args`
- **Type**: `argparse.Namespace`
- **Required Attribute**: `args.id: int`
- **Validation**: ID already validated as integer by argparse (type=int)
- **Example**: `Namespace(id=1)`, `Namespace(id=42)`

**Parameter 2**: `service`
- **Type**: `TodoService`
- **State**: Must be initialized instance with `toggle_complete()` method
- **Lifecycle**: Created by main.py, passed to handler

### Output Contract

**Return Type**: `None`
- Function does not return a value
- Communicates via stdout and exit codes

**Exit Codes**:
- `0`: Success (todo found and toggled)
- `1`: Error (todo not found)

**Output Messages**:

**Success Messages** (context-aware):
```
Todo #1 marked as complete      # When toggled to True
Todo #2 marked as incomplete    # When toggled to False
```

**Error Messages**:
```
Todo #99 not found              # When ID doesn't exist
```

### Side Effects

**Stdout Output**:
- ALWAYS prints exactly one message (success or error)
- Message format follows spec (FR-004, FR-005, FR-006)
- Newline appended by print() automatically

**Process Exit**:
- `sys.exit(1)` called on error (non-existent ID)
- Normal return (exit code 0) on success
- Process termination on error (no further code executes)

**Service State**:
- On success: Todo's `completed` field toggled via `service.toggle_complete()`
- On error: No state changes (service.toggle_complete() returns False)

### Preconditions

**Required**:
- `args.id` must be an integer (enforced by argparse before handler called)
- `service` must be a valid TodoService instance
- `service.toggle_complete()` and `service.get_by_id()` methods must exist

**Optional**:
- Todo with `args.id` may or may not exist (handler handles both cases)

### Postconditions

**When todo found**:
- Message printed to stdout indicating new completion status
- Todo's `completed` field toggled in service
- Function returns normally (exit code 0)

**When todo not found**:
- Error message printed to stdout
- Process exits with code 1 (via sys.exit)
- No service state changes

## Behavioral Contracts

### Control Flow

```python
1. Call service.toggle_complete(args.id)
2. If returns False:
   a. Print "Todo #X not found"
   b. sys.exit(1)
3. If returns True:
   a. Call service.get_by_id(args.id) to get updated todo
   b. Check todo.completed value
   c. Print "Todo #X marked as complete" or "Todo #X marked as incomplete"
   d. Return normally (exit code 0)
```

### Message Determination Logic

```python
# After successful toggle, determine message:
todo = service.get_by_id(args.id)
status_msg = "complete" if todo.completed else "incomplete"
print(f"Todo #{args.id} marked as {status_msg}")
```

**Why Second Lookup**:
- Need to know NEW status (after toggle) for correct message
- Cannot determine from boolean return value alone
- Service method returns True for both directions of toggle

## Examples

### Example 1: Toggle Incomplete → Complete

**Input**:
```python
args = Namespace(id=1)
service = TodoService()
service.add("Buy milk", "From store")  # Creates Todo id=1, completed=False
```

**Execution**:
```python
handle_complete(args, service)
```

**Output** (stdout):
```
Todo #1 marked as complete
```

**Exit Code**: 0

**State Change**:
```python
# Before: completed=False
# After:  completed=True
```

### Example 2: Toggle Complete → Incomplete

**Input**:
```python
args = Namespace(id=2)
service = TodoService()
todo = service.add("Read book", "Chapter 5")  # Creates Todo id=2
todo.completed = True  # Manually set to complete first
```

**Execution**:
```python
handle_complete(args, service)
```

**Output** (stdout):
```
Todo #2 marked as incomplete
```

**Exit Code**: 0

**State Change**:
```python
# Before: completed=True
# After:  completed=False
```

### Example 3: Non-Existent ID

**Input**:
```python
args = Namespace(id=99)
service = TodoService()
service.add("Todo 1", "Desc 1")  # Only id=1 exists
```

**Execution**:
```python
handle_complete(args, service)
# Process exits here
```

**Output** (stdout):
```
Todo #99 not found
```

**Exit Code**: 1 (via sys.exit)

**State Change**: None (service unchanged)

### Example 4: Empty List

**Input**:
```python
args = Namespace(id=1)
service = TodoService()  # No todos added
```

**Execution**:
```python
handle_complete(args, service)
# Process exits here
```

**Output** (stdout):
```
Todo #1 not found
```

**Exit Code**: 1 (via sys.exit)

**State Change**: None

## Performance Contract

### Time Complexity

**Total**: O(n) where n = number of todos
- `service.toggle_complete(args.id)`: O(n) for lookup
- `service.get_by_id(args.id)`: O(n) for second lookup (only on success)
- String formatting: O(1)
- Print: O(1)

**Note**: Two O(n) lookups = 2n = O(n) overall

### Space Complexity

**Memory**: O(1)
- Fixed-size Namespace object
- One string allocation for message
- No data structure allocations

### Response Time

Per specification SC-004: "Users receive immediate feedback for every completion attempt"
- Handler executes synchronously
- No delays or async operations
- Total time dominated by service lookups (under 10ms per SC-005)

## Integration Contract

### Command Registration

**argparse Subparser** (in main.py):
```python
complete_parser = subparsers.add_parser("complete", help="Toggle todo completion status")
complete_parser.add_argument("id", type=int, help="Todo ID to toggle")
```

**Command Routing** (in main.py):
```python
if args.command == "complete":
    handle_complete(args, service)
```

### Dependencies

**Required Imports**:
```python
from argparse import Namespace
from src.services.todo_service import TodoService
import sys  # For sys.exit()
```

**Service Methods Used**:
- `service.toggle_complete(todo_id: int) -> bool`
- `service.get_by_id(todo_id: int) -> Todo | None`

### Caller Contract

**Caller**: `main()` function in `src/main.py`

**Caller Responsibilities**:
- Parse command-line arguments via argparse
- Create TodoService instance
- Route "complete" command to this handler
- Pass valid Namespace with `id` attribute
- Allow process exit (don't catch SystemExit)

## Error Handling Contract

### Input Validation

**argparse Handles**:
- Non-integer ID (e.g., "abc", "1.5"): argparse prints error and exits before handler called
- Missing ID: argparse prints usage error before handler called

**Handler Handles**:
- Non-existent ID: Handler prints "Todo #X not found" and exits with code 1

**Handler Does NOT Handle**:
- Type errors (prevented by argparse)
- Service exceptions (service doesn't raise any)

### Error Messages Format

**Specification Requirement** (FR-006):
- Format: `"Todo #X not found"` where X is the ID
- Example: `"Todo #99 not found"`
- No additional context or suggestions (keep simple)

### Exit Code Contract

**Success**: 0 (implicit return from function)
**Error**: 1 (explicit `sys.exit(1)`)

Per specification FR-007, FR-008:
- Exit code 0 = successful toggle
- Exit code 1 = todo not found

## Testing Contract

### Required Test Scenarios

**Success Path Tests**:
1. Toggle incomplete todo to complete (verify message says "complete")
2. Toggle complete todo to incomplete (verify message says "incomplete")
3. Verify exit code 0 on success
4. Verify state change in service

**Error Path Tests**:
1. Attempt to toggle non-existent ID (verify error message)
2. Attempt to toggle from empty list (verify error message)
3. Verify exit code 1 on error
4. Verify no state change on error

**Integration Tests**:
1. Test with non-sequential IDs (e.g., 1, 3, 7)
2. Test repeated toggling (verify alternating messages)
3. Test immediately after adding todo (verify "complete" message first)

### Test Assertions

```python
# Capture stdout
from io import StringIO
import sys

# Success test
old_stdout = sys.stdout
sys.stdout = StringIO()
try:
    handle_complete(args, service)
    output = sys.stdout.getvalue()
    assert "marked as complete" in output or "marked as incomplete" in output
finally:
    sys.stdout = old_stdout

# Error test
try:
    handle_complete(args, service)
    assert False, "Should have exited"
except SystemExit as e:
    assert e.code == 1
    # Verify error message printed (check stdout capture)
```

## User Experience Contract

### Message Clarity

**Requirements**:
- Messages must clearly indicate the action that occurred
- Status ("complete" or "incomplete") must reflect NEW state, not old state
- ID must be included in all messages for confirmation

**Rationale** (from research.md):
- Users need to know result, not just that "toggle" occurred
- Context-aware messages better than generic "status toggled"

### Consistency with Other Features

**Pattern Alignment**:
- Error message format matches delete/update: "Todo #X not found"
- Exit code convention matches other handlers: 0 = success, 1 = error
- Handler signature matches pattern: `def handle_X(args, service) -> None`

## Versioning

**Version**: 1.0.0
**Status**: Draft
**Breaking Changes**: None (new handler, no existing contracts modified)

## Compliance

**Constitutional Requirements**:
- ✅ Complete type hints: `def handle_complete(args: Namespace, service: TodoService) -> None`
- ✅ Function length: ~17 lines (under 20-line limit)
- ✅ Docstring: Complete with Args description
- ✅ No code duplication: Reuses service methods
- ✅ SOLID: Single Responsibility (handles CLI interaction only)

**Specification Requirements**:
- ✅ FR-001: Accept todo ID as command-line argument (via args.id)
- ✅ FR-004: Display "Todo #X marked as complete" message
- ✅ FR-005: Display "Todo #X marked as incomplete" message
- ✅ FR-006: Display "Todo #X not found" for non-existent IDs
- ✅ FR-007: Exit with status code 0 on success
- ✅ FR-008: Exit with status code 1 on error
- ✅ SC-004: Immediate feedback for every completion attempt

## Implementation Notes

### Why Two Lookups?

The handler calls `service.get_by_id()` twice:
1. Inside `toggle_complete()` (first lookup)
2. After successful toggle (second lookup)

**Rationale**:
- Cannot determine new status from boolean return value alone
- `True` could mean False→True OR True→False
- Need actual todo object to check `completed` field
- Performance impact minimal (O(n) + O(n) = O(2n) = O(n))

**Alternative Considered**:
- Have `toggle_complete()` return the Todo object instead of bool
  - **Rejected**: Inconsistent with update() and delete() patterns
  - **Rejected**: Would break service layer contract consistency

### Message Format Decision

**Chosen**: "Todo #X marked as {complete|incomplete}"

**Alternatives Rejected**:
- "Todo #X status toggled" - less informative
- "Todo #X is now {complete|incomplete}" - wordier, less action-oriented
- "Marked todo #X as {complete|incomplete}" - passive voice
- "✓ Todo #X" / "✗ Todo #X" - too terse, no verb
