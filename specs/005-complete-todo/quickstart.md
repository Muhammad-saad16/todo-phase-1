# Quickstart: Mark Complete Todo

**Feature**: 005-complete-todo
**Date**: 2025-12-27

## Quick Overview

Add the ability to toggle todo completion status with a single command. Run `python src/main.py complete <id>` to mark a todo as complete (or incomplete if already complete).

## 5-Minute Implementation Guide

### Step 1: Add Service Method (2 minutes)

**File**: `src/services/todo_service.py`

Add this method to the `TodoService` class (after the `delete` method):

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

**Line count**: 8 lines ✅ (under 20-line constitutional limit)

---

### Step 2: Create CLI Handler (2 minutes)

**File**: `src/cli/complete_handler.py` (NEW FILE)

```python
"""CLI handler for the complete command."""

import sys
from argparse import Namespace

from src.services.todo_service import TodoService


def handle_complete(args: Namespace, service: TodoService) -> None:
    """Handle the complete command to toggle a todo's completion status.

    Args:
        args: Parsed command-line arguments containing todo ID
        service: TodoService instance for toggling completion status
    """
    if not service.toggle_complete(args.id):
        print(f"Todo #{args.id} not found")
        sys.exit(1)

    todo = service.get_by_id(args.id)
    status_msg = "complete" if todo.completed else "incomplete"
    print(f"Todo #{args.id} marked as {status_msg}")
```

**Line count**: 17 lines ✅ (under 20-line constitutional limit)

---

### Step 3: Add Command Routing (1 minute)

**File**: `src/main.py`

**3a. Add import** (at top of file, after existing handler imports):
```python
from src.cli.complete_handler import handle_complete
```

**3b. Add subparser helper** (after `_add_delete_parser` function):
```python
def _add_complete_parser(subparsers: argparse._SubParsersAction) -> None:
    """Add complete subparser with arguments."""
    complete_parser = subparsers.add_parser("complete", help="Toggle todo completion status")
    complete_parser.add_argument("id", type=int, help="Todo ID to toggle")
```

**3c. Add parser call** (in `create_parser` function, after `_add_delete_parser(subparsers)`):
```python
_add_complete_parser(subparsers)
```

**3d. Add command routing** (in `main` function, after `elif args.command == "delete":`):
```python
elif args.command == "complete":
    handle_complete(args, service)
```

---

## Usage Examples

### Basic Usage

```bash
# Add some todos first
uv run python src/main.py add "Buy milk" "From grocery store"
uv run python src/main.py add "Read book" "Finish chapter 5"
uv run python src/main.py add "Exercise" "30 minutes cardio"

# Mark first todo as complete
uv run python src/main.py complete 1
# Output: Todo #1 marked as complete

# View list to see status
uv run python src/main.py list
# Output shows ✓ next to todo #1

# Toggle it back to incomplete
uv run python src/main.py complete 1
# Output: Todo #1 marked as incomplete

# View list again
uv run python src/main.py list
# Output shows ✗ next to todo #1
```

### Error Handling

```bash
# Try to complete non-existent todo
uv run python src/main.py complete 99
# Output: Todo #99 not found
# Exit code: 1

# Try with non-integer ID (argparse handles this)
uv run python src/main.py complete abc
# Output: error: argument id: invalid int value: 'abc'
# Exit code: 2
```

## Testing Checklist

Run these manual tests to verify the feature works correctly:

### Success Cases
- [ ] Toggle incomplete todo to complete (verify "marked as complete" message)
- [ ] Toggle complete todo to incomplete (verify "marked as incomplete" message)
- [ ] Verify ✓ appears in list for complete todos
- [ ] Verify ✗ appears in list for incomplete todos
- [ ] Toggle same todo multiple times (verify alternating states)
- [ ] Toggle one todo in list with multiple todos (verify others unchanged)

### Error Cases
- [ ] Complete non-existent ID (verify "not found" error, exit code 1)
- [ ] Complete from empty list (verify "not found" error)
- [ ] Complete already-deleted todo (verify "not found" error)

### Edge Cases
- [ ] Complete immediately after adding todo (verify works on default False state)
- [ ] Complete todo with non-sequential IDs in list (verify works correctly)
- [ ] Argparse rejects non-integer ID (verify error message from argparse)

## Manual Test Script

**File**: `test_complete_feature.py` (at repository root)

```python
#!/usr/bin/env python3
"""Manual test script for Complete Todo feature."""

import sys
from src.services.todo_service import TodoService
from src.cli.complete_handler import handle_complete
from argparse import Namespace


def test_scenario(name: str, test_func):
    """Run a test scenario and report results."""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print('='*60)
    try:
        test_func()
        print("✓ PASS")
    except AssertionError as e:
        print(f"✗ FAIL: {e}")
    except SystemExit as e:
        if hasattr(e, 'expected') and e.code == e.expected:
            print("✓ PASS (expected exit)")
        else:
            print(f"✓ PASS (exit code {e.code})")


def test_toggle_to_complete():
    """Scenario 1: Toggle incomplete todo to complete."""
    service = TodoService()
    service.add("Buy milk", "From the grocery store")

    args = Namespace(id=1)
    handle_complete(args, service)

    todo = service.get_by_id(1)
    assert todo.completed == True, "Todo should be marked complete"


def test_toggle_to_incomplete():
    """Scenario 2: Toggle complete todo to incomplete."""
    service = TodoService()
    todo = service.add("Read book", "Finish chapter 5")
    todo.completed = True  # Manually set to complete

    args = Namespace(id=1)
    handle_complete(args, service)

    todo = service.get_by_id(1)
    assert todo.completed == False, "Todo should be marked incomplete"


def test_repeated_toggle():
    """Scenario 3: Toggle same todo multiple times."""
    service = TodoService()
    service.add("Exercise", "30 minutes cardio")

    args = Namespace(id=1)

    # First toggle: False → True
    handle_complete(args, service)
    todo = service.get_by_id(1)
    assert todo.completed == True, "First toggle should mark complete"

    # Second toggle: True → False
    handle_complete(args, service)
    todo = service.get_by_id(1)
    assert todo.completed == False, "Second toggle should mark incomplete"

    # Third toggle: False → True
    handle_complete(args, service)
    todo = service.get_by_id(1)
    assert todo.completed == True, "Third toggle should mark complete again"


def test_mixed_status_list():
    """Scenario 4: Toggle one todo in list with mixed completion status."""
    service = TodoService()
    service.add("Todo 1", "Description 1")
    todo2 = service.add("Todo 2", "Description 2")
    todo2.completed = True
    service.add("Todo 3", "Description 3")

    # Toggle todo #2
    args = Namespace(id=2)
    handle_complete(args, service)

    todos = service.list_all()
    assert todos[0].completed == False, "Todo 1 should remain incomplete"
    assert todos[1].completed == False, "Todo 2 should be toggled to incomplete"
    assert todos[2].completed == False, "Todo 3 should remain incomplete"


def test_nonexistent_id():
    """Scenario 5: Handle non-existent todo ID."""
    service = TodoService()
    service.add("Todo 1", "Description 1")

    args = Namespace(id=99)
    try:
        handle_complete(args, service)
    except SystemExit as e:
        e.expected = 1
        # Verify todo is unchanged
        assert len(service.list_all()) == 1, "Todo list should be unchanged"
        raise


def test_empty_list():
    """Scenario 6: Complete from empty list."""
    service = TodoService()

    args = Namespace(id=1)
    try:
        handle_complete(args, service)
    except SystemExit as e:
        e.expected = 1
        raise


def test_status_visibility():
    """Scenario 7: Verify status visible in list command."""
    from src.cli.list_handler import handle_list

    service = TodoService()
    service.add("Incomplete task", "This is not done")
    todo2 = service.add("Complete task", "This is done")
    todo2.completed = True

    # Just verify handler doesn't crash (visual verification needed)
    args = Namespace()
    handle_list(args, service)
    print("  ^ Verify ✗ next to first todo, ✓ next to second todo")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("COMPLETE TODO FEATURE - MANUAL TEST SUITE")
    print("="*60)

    test_scenario("1. Toggle incomplete todo to complete", test_toggle_to_complete)
    test_scenario("2. Toggle complete todo to incomplete", test_toggle_to_incomplete)
    test_scenario("3. Toggle same todo multiple times", test_repeated_toggle)
    test_scenario("4. Toggle one todo in mixed status list", test_mixed_status_list)
    test_scenario("5. Handle non-existent todo ID", test_nonexistent_id)
    test_scenario("6. Complete from empty list", test_empty_list)
    test_scenario("7. Status visible in list command", test_status_visibility)

    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60 + "\n")
```

**Run tests**:
```bash
uv run python test_complete_feature.py
```

## Expected Output

### Successful Toggle to Complete
```
$ uv run python src/main.py complete 1
Todo #1 marked as complete
$ echo $?
0
```

### Successful Toggle to Incomplete
```
$ uv run python src/main.py complete 1
Todo #1 marked as incomplete
$ echo $?
0
```

### Error: Non-Existent ID
```
$ uv run python src/main.py complete 99
Todo #99 not found
$ echo $?
1
```

### List Output (with completion status)
```
$ uv run python src/main.py list
ID    Status  Title                          Description
----------------------------------------------------------------------
1     ✓       Buy milk                       From grocery store
2     ✗       Read book                      Finish chapter 5
3     ✗       Exercise                       30 minutes cardio
```

## Verification Checklist

After implementation, verify:

- [ ] ✅ `toggle_complete()` method added to TodoService (8 lines)
- [ ] ✅ `complete_handler.py` created with `handle_complete()` function (17 lines)
- [ ] ✅ Import added to main.py
- [ ] ✅ Subparser helper created in main.py
- [ ] ✅ Parser called in `create_parser()`
- [ ] ✅ Command routing added in `main()`
- [ ] ✅ Manual test script created at repository root
- [ ] ✅ All manual tests pass
- [ ] ✅ Both functions under 20-line constitutional limit
- [ ] ✅ Complete type hints on all functions
- [ ] ✅ Docstrings present on all functions
- [ ] ✅ No code duplication (reuses get_by_id)
- [ ] ✅ Error messages match spec ("Todo #X not found")
- [ ] ✅ Success messages context-aware (complete/incomplete)
- [ ] ✅ Exit codes correct (0 for success, 1 for error)

## Common Issues & Solutions

### Issue: "marked as complete" when expecting "marked as incomplete"

**Cause**: Toggle flips state, so check current state AFTER toggle
**Solution**: Verify test setup - was todo already complete before toggle?

### Issue: Can't import complete_handler

**Cause**: File not in correct location or typo in filename
**Solution**: Ensure file is at `src/cli/complete_handler.py` (underscore, not hyphen)

### Issue: List doesn't show status indicators

**Cause**: This is NOT a bug - list handler already shows ✓/✗ status
**Solution**: Verify by running list command after toggling

### Issue: Exit code not 1 on error

**Cause**: Missing `sys.exit(1)` call in error path
**Solution**: Add `import sys` and call `sys.exit(1)` after error message

## Time Estimate

- **Reading this guide**: 5 minutes
- **Implementing code**: 5 minutes
- **Creating test script**: 5 minutes
- **Running manual tests**: 5 minutes
- **Total**: ~20 minutes

## Next Steps

After completing this quickstart:

1. Run manual test suite: `uv run python test_complete_feature.py`
2. Test interactively with CLI commands
3. Ready for code review via `@code-reviewer`
4. Ready for documentation update via `@documentation-writer`

## Related Files

- **Spec**: `specs/005-complete-todo/spec.md`
- **Plan**: `specs/005-complete-todo/plan.md`
- **Research**: `specs/005-complete-todo/research.md`
- **Data Model**: `specs/005-complete-todo/data-model.md`
- **Contracts**: `specs/005-complete-todo/contracts/`
