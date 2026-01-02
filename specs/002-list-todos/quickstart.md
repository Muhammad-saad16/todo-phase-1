# Quickstart Guide: List Todos Feature

**Feature**: List Todos
**Date**: 2025-12-27
**For**: Developers implementing the List Todos feature

## Overview

This guide provides a step-by-step implementation path for the "List Todos" feature. Follow these steps in order to build the feature according to the specification and constitutional requirements.

## Prerequisites

Before starting implementation:

- ✅ Feature specification reviewed (`specs/002-list-todos/spec.md`)
- ✅ Implementation plan reviewed (`specs/002-list-todos/plan.md`)
- ✅ Research decisions reviewed (`specs/002-list-todos/research.md`)
- ✅ Data model reviewed (`specs/002-list-todos/data-model.md`)
- ✅ Contracts reviewed (`specs/002-list-todos/contracts/`)
- ✅ Constitution principles understood (`.specify/memory/constitution.md`)
- ✅ Add Todo feature already implemented (dependency)

## Implementation Steps

### Step 1: Extend TodoService with list_all() Method

**File**: `src/services/todo_service.py`

**Requirements**:
- Add `list_all()` method to existing TodoService class
- Return reference to `_todos` list
- Include complete type hints and docstring
- Keep method under 20 lines (should be 1-4 lines)

**Implementation**:
```python
def list_all(self) -> list[Todo]:
    """Return all todos in storage.

    Returns:
        List of all Todo instances in insertion order (may be empty)
    """
    return self._todos
```

**Acceptance Criteria**:
- [ ] Method added to TodoService class
- [ ] Returns `list[Todo]` type
- [ ] Type hints present
- [ ] Docstring present
- [ ] No side effects (read-only)
- [ ] Under 20 lines

**Reference**: See `contracts/service-interface.md` for exact signature

**Estimated Lines**: +5 lines to existing file

### Step 2: Implement List CLI Handler

**File**: `src/cli/list_handler.py` (NEW FILE)

**Requirements**:
- Define `handle_list(args, service: TodoService) -> None` function
- Call `service.list_all()` to get todos
- Check if list is empty, display "No todos found" if so
- Format and print table with header if todos exist
- Use ✓ for completed, ✗ for incomplete
- Complete type hints and docstring
- Max 20 lines (may need helper function for formatting)

**Formatting Logic**:
```python
def handle_list(args, service: TodoService) -> None:
    """Handle the list command to display all todos."""
    todos = service.list_all()

    if not todos:
        print("No todos found")
        return

    # Print header
    print(f"{'ID':<5} {'Status':<7} {'Title':<30} {'Description'}")
    print("-" * 70)

    # Print todos
    for todo in todos:
        status = "✓" if todo.completed else "✗"
        print(f"{todo.id:<5} {status:<7} {todo.title:<30} {todo.description}")
```

**Acceptance Criteria**:
- [ ] Function handles empty list with message
- [ ] Prints table header with column names
- [ ] Prints separator line
- [ ] Formats each todo as table row
- [ ] Uses correct status indicators (✓/✗)
- [ ] Function under 20 lines
- [ ] Complete type hints and docstring

**Reference**: See `contracts/cli-interface.md` for exact output format

**Estimated Lines**: ~20 lines (at limit, consider extracting helpers)

### Step 3: Update Main Entry Point

**File**: `src/main.py` (EXISTING FILE)

**Requirements**:
- Import `handle_list` from `src.cli.list_handler`
- Add "list" subcommand to argparse in `create_parser()`
- Route to `handle_list()` in `main()` function
- Maintain under 20 lines per function

**Parser Extension** (in `create_parser()`):
```python
list_parser = subparsers.add_parser("list", help="List all todos")
# No additional arguments needed
```

**Routing Addition** (in `main()`):
```python
if args.command == "add":
    handle_add(args, service)
elif args.command == "list":
    handle_list(args, service)
```

**Acceptance Criteria**:
- [ ] "list" subcommand added to parser
- [ ] Routing to `handle_list()` added
- [ ] Both functions still under 20 lines
- [ ] Type hints and docstrings maintained

**Reference**: See `contracts/cli-interface.md` for command structure

**Estimated Lines**: +3-4 lines to existing file

## Testing Instructions

### Manual Test Execution

**Prerequisite**: Ensure Add feature is working to create test data

**Test 1: List multiple todos with mixed status**
```bash
# Setup: Add 3 todos (simulate completed by manually testing or future Complete feature)
PYTHONPATH=. python3 src/main.py add "Buy groceries" "Get milk, bread, and eggs"
PYTHONPATH=. python3 src/main.py add "Call dentist" "Schedule appointment for next week"
PYTHONPATH=. python3 src/main.py add "Review PR #42" "Check code quality and tests"

# Test: List all (note: in separate runs, IDs restart; this shows expected output if same session)
PYTHONPATH=. python3 src/main.py list
```
**Expected Output**:
```
ID    Status    Title                           Description
------------------------------------------------------------------------
1     ✗         Buy groceries                   Get milk, bread, and eggs
2     ✗         Call dentist                    Schedule appointment for next week
3     ✗         Review PR #42                   Check code quality and tests
```

**Test 2: Empty list**
```bash
# Run on fresh start (no todos added yet)
PYTHONPATH=. python3 src/main.py list
```
**Expected Output**:
```
No todos found
```

**Test 3: List with single todo**
```bash
PYTHONPATH=. python3 src/main.py add "Single todo" "Just one item"
PYTHONPATH=. python3 src/main.py list
```
**Expected Output**:
```
ID    Status    Title                           Description
------------------------------------------------------------------------
1     ✗         Single todo                     Just one item
```

**Test 4: Special characters**
```bash
PYTHONPATH=. python3 src/main.py add "Review John's PR" "Check code & tests"
PYTHONPATH=. python3 src/main.py list
```
**Expected Output**: Should display special characters correctly

**Test 5: Unicode characters**
```bash
PYTHONPATH=. python3 src/main.py add "Café meeting ☕" "Discuss roadmap 🚀"
PYTHONPATH=. python3 src/main.py list
```
**Expected Output**: Should display unicode correctly along with ✓/✗ indicators

**Note on In-Memory Limitation**: Each command runs independently, so todos don't persist between commands. For true testing, you would need to:
- Add persistence (out of scope)
- Or create a test script that runs multiple operations in one session
- Or manually modify TodoService to persist between calls (testing only)

### Test Checklist

- [ ] Empty list displays "No todos found"
- [ ] Single todo displays in table format
- [ ] Multiple todos display with correct alignment
- [ ] Status indicator ✗ appears for incomplete todos
- [ ] Status indicator ✓ appears for completed todos (when Complete feature added)
- [ ] Special characters display correctly
- [ ] Unicode characters display correctly
- [ ] Long text displays without truncation
- [ ] Header row displays correctly
- [ ] Separator line displays correctly

## Code Quality Checklist

Before considering the feature complete, verify:

### Constitutional Compliance

- [ ] **Principle I: Code Quality**
  - [ ] Python 3.13+ used
  - [ ] Complete type hints on all functions/methods
  - [ ] SOLID principles followed (SRP: list_handler only displays)
  - [ ] No function exceeds 20 lines
  - [ ] Todo dataclass unchanged (existing from Add)
  - [ ] Comprehensive error handling (empty list case)

- [ ] **Principle II: Project Structure**
  - [ ] UV package manager used exclusively
  - [ ] New file in correct location (`src/cli/list_handler.py`)
  - [ ] Absolute imports from `src/` root

- [ ] **Principle III: Spec-Driven Development**
  - [ ] Specification followed exactly (no deviations)
  - [ ] All acceptance scenarios from spec.md satisfied
  - [ ] All functional requirements (FR-001 to FR-010) met

- [ ] **Principle IV: Testing**
  - [ ] All manual test cases executed successfully
  - [ ] Both success and empty list cases validated
  - [ ] Edge cases tested (special characters, unicode)

- [ ] **Principle V: Documentation**
  - [ ] Module docstrings present
  - [ ] Function docstrings present (all public functions)
  - [ ] Inline comments for non-obvious logic (if any)

### Code Review Checklist

- [ ] No code duplication
- [ ] No unused imports
- [ ] No hardcoded values (except status indicators and message from spec)
- [ ] No global variables
- [ ] No print() statements for debugging (only user-facing output)
- [ ] Consistent naming conventions (snake_case, PascalCase)
- [ ] No TODO comments in final code

## Common Pitfalls

### Pitfall 1: Using Wrong Status Indicators

**Wrong**:
```python
status = "[X]" if todo.completed else "[ ]"  # ASCII, not unicode
```

**Correct**:
```python
status = "✓" if todo.completed else "✗"  # Unicode as specified
```

### Pitfall 2: Not Handling Empty List

**Wrong**:
```python
def handle_list(args, service: TodoService) -> None:
    todos = service.list_all()
    print_header()  # Prints header even when empty!
    for todo in todos:
        print_todo(todo)
```

**Correct**:
```python
def handle_list(args, service: TodoService) -> None:
    todos = service.list_all()
    if not todos:
        print("No todos found")
        return
    print_header()
    for todo in todos:
        print_todo(todo)
```

### Pitfall 3: Truncating Long Text

**Wrong**:
```python
title = todo.title[:30]  # Truncates long titles
```

**Correct**:
```python
title = todo.title  # No truncation, display full text
```

### Pitfall 4: Exceeding 20-Line Limit

If `handle_list()` exceeds 20 lines, extract helper functions:

**Before** (22 lines):
```python
def handle_list(args, service: TodoService) -> None:
    todos = service.list_all()
    if not todos:
        print("No todos found")
        return
    # Header logic (5 lines)
    # Row formatting logic (10 lines)
    # ... exceeds 20 lines
```

**After** (refactored):
```python
def print_header() -> None:
    """Print table header."""
    print(f"{'ID':<5} {'Status':<7} {'Title':<30} {'Description'}")
    print("-" * 70)

def print_todo_row(todo: Todo) -> None:
    """Print a single todo as table row."""
    status = "✓" if todo.completed else "✗"
    print(f"{todo.id:<5} {status:<7} {todo.title:<30} {todo.description}")

def handle_list(args, service: TodoService) -> None:
    """Handle the list command to display all todos."""
    todos = service.list_all()
    if not todos:
        print("No todos found")
        return
    print_header()
    for todo in todos:
        print_todo_row(todo)
```

## Next Steps

After completing this feature:

1. **Code Review**: Run `@code-reviewer` agent (constitutional requirement)
2. **Test Validation**: Use `@testing-expert` to validate manual test results
3. **Commit**: Create git commit with descriptive message
4. **Next Feature**: Proceed to "Update Todo", "Delete Todo", or "Complete Todo" feature

## Reference Links

**Specifications**:
- [Feature Spec](./spec.md)
- [Implementation Plan](./plan.md)
- [Research Decisions](./research.md)
- [Data Model](./data-model.md)

**Contracts**:
- [CLI Interface Contract](./contracts/cli-interface.md)
- [Service Interface Contract](./contracts/service-interface.md)

**Project Standards**:
- [Constitution](../../.specify/memory/constitution.md)
- [Development Workflow](../../CLAUDE.md)

**Related Features**:
- [Add Todo Feature](../001-add-todo/spec.md) (dependency)

## Summary

This quickstart provides a linear path to implement the List Todos feature:
1. Extend TodoService with `list_all()` method (1-4 lines)
2. Implement list_handler.py with formatting logic (~20 lines)
3. Update main.py with list subcommand (+3-4 lines)
4. Test with manual test scenarios (empty list, multiple todos, edge cases)
5. Verify constitutional compliance (type hints, docstrings, 20-line limit, SOLID)
6. Review and commit

Total new code: ~25-30 lines plus docstrings. Simple, clean extension of existing architecture.
