# Research: Mark Complete Todo

**Feature**: 005-complete-todo
**Date**: 2025-12-27
**Status**: Complete

## Research Questions

### Q1: How should toggle completion be implemented in the service layer?

**Decision**: Add `toggle_complete(todo_id: int) -> bool` method to TodoService class

**Rationale**:
- Consistent with existing service methods (update, delete) that return bool for success/failure
- Leverages existing `get_by_id()` method for lookup (DRY principle)
- Simple boolean toggle operation: `todo.completed = not todo.completed`
- Returns True if todo found and toggled, False if not found

**Alternatives Considered**:
- Separate `mark_complete()` and `mark_incomplete()` methods
  - **Rejected**: Requires two methods vs one, more code duplication
- Accept target status as parameter: `set_complete(todo_id: int, status: bool)`
  - **Rejected**: Less intuitive UX, requires user to know current state
- Return the Todo object instead of bool
  - **Rejected**: Inconsistent with update() and delete() patterns

**Implementation Pattern** (from existing delete method):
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

**Line count**: 8 lines (well under 20-line constitutional limit)

---

### Q2: What message format should be used for success feedback?

**Decision**: Context-aware messages based on new status:
- "Todo #X marked as complete" (when toggled to True)
- "Todo #X marked as incomplete" (when toggled to False)

**Rationale**:
- Provides clear feedback about the action that occurred
- Matches user mental model (they see the result, not just "toggled")
- Consistent with spec requirements (FR-004, FR-005)
- Requires checking todo.completed after toggle to determine message

**Alternatives Considered**:
- Generic "Todo #X status toggled" message
  - **Rejected**: Less informative, user doesn't know new state without checking list
- "Todo #X marked as [complete/incomplete]" with emoji (✓/✗)
  - **Rejected**: Redundant with list display, adds visual clutter
- No message, just exit code
  - **Rejected**: Poor UX, no confirmation of action

**Implementation**:
```python
status_msg = "complete" if todo.completed else "incomplete"
print(f"Todo #{todo_id} marked as {status_msg}")
```

---

### Q3: Does the list command need modification?

**Decision**: No modifications needed to list_handler.py

**Rationale**:
- List handler already displays completion status with ✓/✗ indicators (verified in code review)
- Current implementation: `status = "✓" if todo.completed else "✗"`
- Requirement FR-010 already satisfied by existing code

**Code Evidence** (from src/cli/list_handler.py:24-26):
```python
for todo in todos:
    status = "✓" if todo.completed else "✗"
    print(f"{todo.id:<5} {status:<7} {todo.title:<30} {todo.description}")
```

**Alternatives Considered**:
- Add "Complete" column header
  - **Rejected**: "Status" column already exists and is clear
- Use different indicators (☑/☐, [X]/[ ])
  - **Rejected**: ✓/✗ is already implemented and universally understood

---

### Q4: What error handling is required?

**Decision**: Follow established pattern from delete/update features

**Rationale**:
- Consistency with existing error handling
- User familiarity with error messages
- Clear exit codes (0 for success, 1 for error)

**Error Cases**:
1. **Non-existent ID**: "Todo #X not found" → exit(1)
2. **Non-integer ID**: Handled by argparse automatically
3. **Empty list**: Same as non-existent ID (service.get_by_id returns None)

**Implementation Pattern** (from delete_handler.py):
```python
if not service.toggle_complete(args.id):
    print(f"Todo #{args.id} not found")
    sys.exit(1)

# If we get here, toggle succeeded
todo = service.get_by_id(args.id)  # Get updated todo for status message
status_msg = "complete" if todo.completed else "incomplete"
print(f"Todo #{args.id} marked as {status_msg}")
```

**Note**: Requires second lookup to get updated todo for message. Total function will be ~10 lines (under 20-line limit).

---

### Q5: What testing approach should be used?

**Decision**: Manual test script at repository root (test_complete_feature.py)

**Rationale**:
- Constitutional requirement: manual testing only, no automated framework
- Follows pattern from test_delete_feature.py
- Validates all acceptance scenarios from spec

**Test Scenarios** (from spec):
1. Toggle incomplete todo to complete (verify ✓ in list)
2. Toggle complete todo to incomplete (verify ✗ in list)
3. Toggle mixed status todos (verify only target changes)
4. Handle non-existent ID (verify error message)
5. Handle empty list (verify error message)
6. Handle already-deleted todo (verify error message)
7. Verify exit codes (0 for success, 1 for error)
8. Verify repeated toggling (complete → incomplete → complete)
9. Verify argparse handles non-integer IDs

**Test Structure**:
```python
def test_scenario(name: str, test_func):
    """Run a test scenario and report results."""
    print(f"\nTEST: {name}")
    try:
        test_func()
        print("✓ PASS")
    except AssertionError as e:
        print(f"✗ FAIL: {e}")
```

---

## Technology Decisions

### Python Standard Library Only

**Decision**: Use only Python standard library (argparse, sys, dataclasses)

**Rationale**:
- Constitutional requirement from Principle I
- No external dependencies needed for this feature
- argparse sufficient for CLI parsing
- sys.exit() for exit codes

**Dependencies Used**:
- `argparse.Namespace`: For parsed arguments
- `sys.exit()`: For error exit codes
- `dataclasses.dataclass`: For Todo model (already existing)

---

### UV Package Manager

**Decision**: All Python execution via `uv run python src/main.py complete <id>`

**Rationale**:
- Constitutional requirement (Principle II)
- Consistent with all other features
- No pip, venv, or poetry allowed

---

## Best Practices Applied

### SOLID Principles

**Single Responsibility**:
- TodoService: Manages todo state and operations
- complete_handler: Handles CLI interaction and user feedback
- main.py: Routes commands to appropriate handlers

**Open/Closed**:
- Adding complete command extends functionality without modifying existing handlers
- New handler file (complete_handler.py) follows established pattern

**Liskov Substitution**: Not applicable (no inheritance used)

**Interface Segregation**: Not applicable (no complex interfaces)

**Dependency Inversion**:
- Handlers depend on TodoService abstraction, not concrete implementation
- Service passed as parameter to handler (dependency injection pattern)

### DRY (Don't Repeat Yourself)

**Reused Patterns**:
- Service method pattern: `def method(self, todo_id: int) -> bool`
- Handler pattern: `def handle_command(args: Namespace, service: TodoService) -> None`
- Error handling pattern: Check return value, print message, sys.exit(1)
- Command routing pattern: Add subparser, add to if/elif chain in main()

**Reused Code**:
- `service.get_by_id()`: Used for lookup (no duplication)
- Argparse configuration: Follows add/update/delete pattern
- Error messages: Consistent format with other features

### Type Safety

**Type Hints Required** (Constitutional requirement):
```python
def toggle_complete(self, todo_id: int) -> bool:
def handle_complete(args: Namespace, service: TodoService) -> None:
```

**Benefits**:
- IDE autocomplete and error detection
- Runtime type checking possible with mypy
- Self-documenting code

---

## Implementation Estimate

### Code Changes

**New Files** (1):
- `src/cli/complete_handler.py`: ~17 lines (under 20-line limit)

**Modified Files** (2):
- `src/services/todo_service.py`: Add toggle_complete method (~8 lines)
- `src/main.py`: Add complete command routing (~5 lines for subparser, 2 lines for routing)

**Test Files** (1):
- `test_complete_feature.py`: ~150 lines (9 test scenarios, similar to test_delete_feature.py)

**Total New Code**: ~32 lines of application code

### Complexity Assessment

**Service Layer**: Simple (8 lines, no loops, one conditional)
**CLI Layer**: Simple (17 lines, one conditional, two prints)
**Integration**: Simple (follows established pattern exactly)

**Risk Level**: LOW
- No new patterns introduced
- Minimal code changes
- Well-defined behavior
- Existing list display already supports feature

---

## Conclusion

All research questions resolved. No NEEDS CLARIFICATION markers remain. Ready for Phase 1 (data-model and contracts).

**Key Insights**:
1. Toggle pattern simpler than separate complete/uncomplete commands
2. List command already displays status (no modifications needed)
3. Service method follows exact pattern from delete feature
4. Handler follows exact pattern from delete feature
5. Total implementation under 35 lines of code
6. Zero constitutional violations

**Next Steps**: Generate data-model.md and contracts/
