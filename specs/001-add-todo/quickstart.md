# Quickstart Guide: Add Todo Feature

**Feature**: Add Todo
**Date**: 2025-12-27
**For**: Developers implementing the Add Todo feature

## Overview

This guide provides a step-by-step implementation path for the "Add Todo" feature. Follow these steps in order to build the feature according to the specification and constitutional requirements.

## Prerequisites

Before starting implementation:

- ✅ Feature specification reviewed (`specs/001-add-todo/spec.md`)
- ✅ Implementation plan reviewed (`specs/001-add-todo/plan.md`)
- ✅ Research decisions reviewed (`specs/001-add-todo/research.md`)
- ✅ Data model reviewed (`specs/001-add-todo/data-model.md`)
- ✅ Contracts reviewed (`specs/001-add-todo/contracts/`)
- ✅ Constitution principles understood (`.specify/memory/constitution.md`)

## Project Setup

### 1. Initialize UV Project

**If not already initialized**:

```bash
# Initialize UV project with Python 3.13
uv init --python 3.13

# Verify UV installation
uv --version
```

**Expected**: UV project with `pyproject.toml` created

### 2. Create Directory Structure

```bash
# Create source directories
mkdir -p src/models
mkdir -p src/services
mkdir -p src/cli

# Create __init__.py files (if needed for imports)
touch src/__init__.py
touch src/models/__init__.py
touch src/services/__init__.py
touch src/cli/__init__.py
```

**Expected Structure**:
```
src/
├── __init__.py
├── models/
│   └── __init__.py
├── services/
│   └── __init__.py
└── cli/
    └── __init__.py
```

## Implementation Steps

### Step 1: Implement Todo Data Model

**File**: `src/models/todo.py`

**Requirements**:
- Define `Todo` dataclass
- Fields: `id: int`, `title: str`, `description: str`, `completed: bool = False`
- Include complete type hints
- Include docstring with attribute descriptions
- Follow PEP 257 docstring conventions

**Acceptance Criteria**:
- [ ] Dataclass decorator applied
- [ ] All 4 fields defined with correct types
- [ ] `completed` has default value `False`
- [ ] Class and attribute docstrings present
- [ ] No validation logic (validation in CLI layer)
- [ ] No methods (anemic domain model)

**Reference**: See `contracts/service-interface.md` for exact dataclass structure

**Estimated Lines**: ~15 lines (including docstring)

### Step 2: Implement TodoService

**File**: `src/services/todo_service.py`

**Requirements**:
- Define `TodoService` class
- Private attributes: `_todos: list[Todo]`, `_next_id: int`
- `__init__()` method: initialize empty list and counter
- `add(title: str, description: str) -> Todo` method
- Complete type hints on all methods
- Docstrings for class and all public methods
- Max 20 lines per method (constitutional requirement)

**add() Method Logic**:
1. Create `Todo` instance with `_next_id`, title, description, `completed=False`
2. Append todo to `_todos` list
3. Increment `_next_id`
4. Return the created todo

**Acceptance Criteria**:
- [ ] `__init__` initializes `_todos = []` and `_next_id = 1`
- [ ] `add()` creates Todo with sequential IDs (1, 2, 3, ...)
- [ ] `add()` appends to internal list
- [ ] `add()` increments counter after append
- [ ] `add()` returns created Todo instance
- [ ] All type hints present
- [ ] All docstrings present
- [ ] No method exceeds 20 lines

**Reference**: See `contracts/service-interface.md` for exact interface

**Estimated Lines**: ~30 lines (including docstrings)

### Step 3: Implement Add CLI Handler

**File**: `src/cli/add_handler.py`

**Requirements**:
- Define `handle_add(args, service: TodoService) -> None` function
- Extract title and description from args
- Validate title (strip, check empty)
- Validate description (strip, check empty)
- Call `service.add()` if validation passes
- Print success message: "Todo #X added successfully"
- Print error messages and exit(1) on validation failure
- Complete type hints
- Docstring for function
- Max 20 lines (constitutional requirement)

**Validation Logic**:
```python
# Validate title
if args.title.strip() == "":
    print("Title cannot be empty")
    exit(1)

# Validate description
if args.description.strip() == "":
    print("Description cannot be empty")
    exit(1)
```

**Success Output**:
```python
todo = service.add(args.title, args.description)
print(f"Todo #{todo.id} added successfully")
```

**Acceptance Criteria**:
- [ ] Validates title before description
- [ ] Uses `.strip()` to detect whitespace-only strings
- [ ] Prints exact error messages from spec
- [ ] Exits with code 1 on validation failure
- [ ] Calls `service.add()` with raw title/description (not stripped)
- [ ] Prints exact success message format
- [ ] Function under 20 lines
- [ ] Complete type hints and docstring

**Reference**: See `contracts/cli-interface.md` for exact validation and output format

**Estimated Lines**: ~20 lines (at limit, may need to extract validation)

### Step 4: Implement Main Entry Point

**File**: `src/main.py`

**Requirements**:
- Import argparse, TodoService, add_handler
- Create argument parser with description
- Add subparsers for commands
- Define "add" subcommand with title and description positional arguments
- Create TodoService instance
- Parse arguments
- Route to appropriate handler based on command
- Include `if __name__ == "__main__":` guard
- Complete type hints on any helper functions
- Docstring for module

**Argument Parser Structure**:
```python
import argparse
from src.services.todo_service import TodoService
from src.cli.add_handler import handle_add

def main() -> None:
    """Main entry point for Todo CLI application."""
    parser = argparse.ArgumentParser(description="Todo CLI Application")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new todo")
    add_parser.add_argument("title", type=str, help="Todo title")
    add_parser.add_argument("description", type=str, help="Todo description")

    args = parser.parse_args()
    service = TodoService()

    if args.command == "add":
        handle_add(args, service)

if __name__ == "__main__":
    main()
```

**Acceptance Criteria**:
- [ ] Argparse configured with subparsers
- [ ] "add" subcommand defined with 2 positional arguments
- [ ] TodoService singleton created
- [ ] Command routing implemented
- [ ] `if __name__ == "__main__"` guard present
- [ ] Complete type hints (main() -> None)
- [ ] Module docstring present

**Reference**: See `contracts/cli-interface.md` for exact argument structure

**Estimated Lines**: ~25 lines

### Step 5: Configure UV Project

**File**: `pyproject.toml`

**Add project metadata** (if not already present):

```toml
[project]
name = "todo-cli"
version = "0.1.0"
description = "Simple in-memory Todo CLI application"
requires-python = ">=3.13"
dependencies = []

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

**Acceptance Criteria**:
- [ ] Python version set to >=3.13
- [ ] No external dependencies listed
- [ ] Project name and version defined

**Note**: Adjust if different build system is used

## Testing Instructions

### Manual Test Execution

**Test 1: Add first todo (success)**
```bash
uv run src/main.py add "Buy groceries" "Get milk, bread, and eggs"
```
**Expected Output**: `Todo #1 added successfully`

**Test 2: Add second todo (ID increment)**
```bash
uv run src/main.py add "Call dentist" "Schedule appointment for next week"
```
**Expected Output**: `Todo #2 added successfully`

**Test 3: Empty title (validation error)**
```bash
uv run src/main.py add "" "Some description"
```
**Expected Output**: `Title cannot be empty`

**Test 4: Whitespace-only title (validation error)**
```bash
uv run src/main.py add "   " "Some description"
```
**Expected Output**: `Title cannot be empty`

**Test 5: Empty description (validation error)**
```bash
uv run src/main.py add "Buy groceries" ""
```
**Expected Output**: `Description cannot be empty`

**Test 6: Whitespace-only description (validation error)**
```bash
uv run src/main.py add "Buy groceries" "   "
```
**Expected Output**: `Description cannot be empty`

**Test 7: Both empty (title error first)**
```bash
uv run src/main.py add "" ""
```
**Expected Output**: `Title cannot be empty`

**Test 8: Missing arguments**
```bash
uv run src/main.py add "Only title"
```
**Expected Output**: argparse error about missing description

**Test 9: Special characters**
```bash
uv run src/main.py add "Review John's PR" "Check code & tests"
```
**Expected Output**: `Todo #N added successfully` (where N is next ID)

**Test 10: Unicode characters**
```bash
uv run src/main.py add "Café meeting ☕" "Discuss roadmap 🚀"
```
**Expected Output**: `Todo #N added successfully`

### Test Session Workflow

**Run all tests in a single session to verify ID increment**:

```bash
# Start fresh session
uv run src/main.py add "First" "First todo"
# Expected: Todo #1 added successfully

uv run src/main.py add "Second" "Second todo"
# Expected: Todo #2 added successfully

uv run src/main.py add "Third" "Third todo"
# Expected: Todo #3 added successfully
```

**Note**: Each command is a separate invocation, so state is NOT shared. IDs will always restart from 1. This is expected behavior for in-memory storage.

## Code Quality Checklist

Before considering the feature complete, verify:

### Constitutional Compliance

- [ ] **Principle I: Code Quality**
  - [ ] Python 3.13+ used
  - [ ] Complete type hints on all functions/methods
  - [ ] SOLID principles followed (SRP: separate handlers, services, models)
  - [ ] No function exceeds 20 lines
  - [ ] Dataclass used for Todo model
  - [ ] Comprehensive error handling (title/description validation)

- [ ] **Principle II: Project Structure**
  - [ ] UV package manager used exclusively
  - [ ] All code under `src/` directory
  - [ ] Modules organized: `models/`, `services/`, `cli/`
  - [ ] Absolute imports from `src/` root

- [ ] **Principle III: Spec-Driven Development**
  - [ ] Specification followed exactly (no deviations)
  - [ ] All acceptance scenarios from spec.md satisfied
  - [ ] All functional requirements (FR-001 to FR-010) met

- [ ] **Principle IV: Testing**
  - [ ] All manual test cases executed successfully
  - [ ] Both success and error cases validated
  - [ ] Edge cases tested (special characters, unicode, whitespace)

- [ ] **Principle V: Documentation**
  - [ ] Module docstrings present
  - [ ] Class docstrings present
  - [ ] Function docstrings present (all public functions)
  - [ ] Inline comments for non-obvious logic (if any)

### Code Review Checklist

- [ ] No code duplication
- [ ] No unused imports
- [ ] No hardcoded values (except error messages from spec)
- [ ] No global variables (except module-level constants)
- [ ] No print() statements for debugging (only user-facing output)
- [ ] No unhandled exceptions
- [ ] Consistent naming conventions (snake_case, PascalCase)
- [ ] No TODO comments in final code

## Common Pitfalls

### Pitfall 1: Not Using strip() for Validation

**Wrong**:
```python
if args.title == "":  # Doesn't catch "   "
    print("Title cannot be empty")
```

**Correct**:
```python
if args.title.strip() == "":  # Catches both "" and "   "
    print("Title cannot be empty")
```

### Pitfall 2: Forgetting to Increment ID Counter

**Wrong**:
```python
def add(self, title: str, description: str) -> Todo:
    todo = Todo(id=self._next_id, title=title, description=description)
    self._todos.append(todo)
    return todo  # Forgot to increment!
```

**Correct**:
```python
def add(self, title: str, description: str) -> Todo:
    todo = Todo(id=self._next_id, title=title, description=description)
    self._todos.append(todo)
    self._next_id += 1  # Increment after creation
    return todo
```

### Pitfall 3: Validating Description Before Title

**Wrong**:
```python
# Description checked first - violates spec
if args.description.strip() == "":
    print("Description cannot be empty")
    exit(1)
if args.title.strip() == "":
    print("Title cannot be empty")
    exit(1)
```

**Correct**:
```python
# Title checked first per spec
if args.title.strip() == "":
    print("Title cannot be empty")
    exit(1)
if args.description.strip() == "":
    print("Description cannot be empty")
    exit(1)
```

### Pitfall 4: Using Wrong Error Message Format

**Wrong**:
```python
print("Error: Title is required")  # Wrong format
print("The title cannot be empty")  # Wrong format
```

**Correct**:
```python
print("Title cannot be empty")  # Exact format from spec
```

### Pitfall 5: Exceeding 20-Line Function Limit

If a function exceeds 20 lines, extract helper functions:

**Before** (25 lines):
```python
def handle_add(args, service: TodoService) -> None:
    # ... validation logic (10 lines)
    # ... service call (5 lines)
    # ... output logic (10 lines)
```

**After** (refactored):
```python
def validate_input(title: str, description: str) -> None:
    # ... validation logic
    pass

def handle_add(args, service: TodoService) -> None:
    validate_input(args.title, args.description)
    # ... service call
    # ... output logic
```

## Next Steps

After completing this feature:

1. **Code Review**: Run `@code-reviewer` agent (constitutional requirement)
2. **Test Validation**: Use `@testing-expert` to validate manual test results
3. **Commit**: Create git commit with descriptive message
4. **Next Feature**: Proceed to "View Todo" feature specification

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

## Summary

This quickstart provides a linear path to implement the Add Todo feature:
1. Set up project structure (directories, UV config)
2. Implement layers bottom-up: models → services → CLI → main
3. Test thoroughly with all manual test cases
4. Verify constitutional compliance
5. Review and commit

Follow this guide step-by-step to ensure a complete, spec-compliant implementation that adheres to all project standards.
