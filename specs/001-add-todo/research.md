# Research: Add Todo Feature

**Feature**: Add Todo
**Date**: 2025-12-27
**Phase**: 0 (Outline & Research)

## Overview

This document consolidates research findings and design decisions for the "Add Todo" feature. All technical unknowns from the Technical Context have been resolved through analysis of the feature specification and project constitution.

## Technology Stack Decisions

### 1. Python Version & Package Manager

**Decision**: Python 3.13+ with UV package manager

**Rationale**:
- Constitutional mandate requires Python 3.13+ for latest type hinting features
- UV package manager is constitutionally required (no pip, venv, or poetry allowed)
- UV provides fast, reliable dependency resolution and execution via `uv run`
- Python 3.13 provides improved error messages and performance

**Alternatives Considered**:
- Python 3.11/3.12: Rejected due to constitutional requirement for 3.13+
- pip/venv: Rejected due to constitutional mandate for UV
- Poetry: Rejected due to constitutional mandate for UV

### 2. CLI Argument Parsing

**Decision**: Python standard library `argparse` module

**Rationale**:
- Zero external dependencies (constitutional preference for simplicity)
- Built-in, well-documented, and sufficient for basic command structure
- Supports positional arguments for title and description
- Native error handling for missing/invalid arguments
- Future-proof for additional commands (view, update, delete, complete)

**Alternatives Considered**:
- Click library: Rejected - adds external dependency for minimal benefit in hackathon scope
- Typer library: Rejected - adds external dependency, overkill for 5 simple commands
- sys.argv parsing: Rejected - lacks validation, error handling, and help generation

### 3. Data Storage Strategy

**Decision**: In-memory Python list within TodoService singleton class

**Rationale**:
- Feature specification explicitly states "in-memory storage"
- No persistence required between application sessions
- Simple list provides O(1) append, O(n) search by ID
- TodoService class centralizes state management per constitutional mandate
- Supports future features (view, update, delete) with same storage

**Alternatives Considered**:
- SQLite database: Rejected - spec requires in-memory only, adds complexity
- File-based storage: Rejected - spec explicitly prohibits persistence
- Dictionary storage: Rejected - list with ID-based lookup is simpler and sufficient

### 4. Data Model Design

**Decision**: Python dataclass for Todo entity

**Rationale**:
- Constitutional mandate requires dataclasses for all data models
- Provides automatic `__init__`, `__repr__`, `__eq__` methods
- Type safety with full type hints
- Immutability support via `frozen=True` (if needed)
- Zero runtime overhead compared to manual classes

**Spec-defined attributes**:
- `id: int` - Auto-incrementing unique identifier
- `title: str` - Non-empty title (validated before creation)
- `description: str` - Non-empty description (validated before creation)
- `completed: bool` - Completion status (defaults to False)

**Alternatives Considered**:
- NamedTuple: Rejected - less flexible, no default values support
- Regular class: Rejected - violates constitutional dataclass mandate
- Dictionary: Rejected - violates constitutional prohibition on dict-based models

### 5. Validation Strategy

**Decision**: Pre-creation validation in CLI handler with explicit error messages

**Rationale**:
- Fail fast: validate before calling TodoService
- Clear separation: CLI handles user input, service handles business logic
- Spec defines exact error messages: "Title cannot be empty", "Description cannot be empty"
- Whitespace-only strings treated as empty (`.strip()` check)

**Validation Rules** (from spec):
1. Title must not be empty or whitespace-only
2. Description must not be empty or whitespace-only
3. Validation errors prevent todo creation (no partial state)

**Alternatives Considered**:
- Service-layer validation: Rejected - CLI already has the raw input, better to validate early
- Pydantic models: Rejected - adds external dependency, overkill for simple validation
- No validation: Rejected - violates spec requirements FR-002, FR-003

## Architecture Patterns

### 1. Service Layer Pattern

**Decision**: TodoService class as singleton managing all todo operations

**Rationale**:
- Constitutional requirement for centralized state management
- Single source of truth for in-memory todo storage
- Encapsulates business logic (ID generation, storage, retrieval)
- Testable independently of CLI layer
- Supports all 5 features with consistent interface

**TodoService Responsibilities**:
- Maintain in-memory list of todos
- Generate auto-incrementing IDs
- Add new todos to storage
- Future: retrieve, update, delete todos

**Alternatives Considered**:
- Global list variable: Rejected - poor encapsulation, harder to test
- Repository pattern: Rejected - over-engineering for in-memory storage
- Direct storage access from CLI: Rejected - violates separation of concerns

### 2. Command Handler Pattern

**Decision**: Dedicated handler modules in `src/cli/` for each command

**Rationale**:
- Constitutional mandate for `src/cli/` directory
- Clean separation: one handler per command type
- Single Responsibility Principle (SOLID)
- Each handler < 20 lines (constitutional max function length)
- Easy to add new commands (view, update, delete, complete)

**Handler Structure**:
- `add_handler.py`: Validates input, calls TodoService.add(), prints result
- Future: `view_handler.py`, `update_handler.py`, etc.

**Alternatives Considered**:
- Single CLI file with all commands: Rejected - violates 20-line function limit
- Command classes: Rejected - over-engineering, adds unnecessary abstraction
- Inline in main.py: Rejected - violates separation of concerns

### 3. Error Handling Strategy

**Decision**: Explicit validation with user-friendly error messages, no exceptions for validation failures

**Rationale**:
- Validation failures are expected user errors, not exceptional conditions
- Print error message and exit cleanly (no stack traces for user errors)
- Spec defines exact error message format
- Constitutional requirement for comprehensive error handling

**Error Categories**:
1. Validation errors: Print message, exit (e.g., "Title cannot be empty")
2. Future - Not found errors: Print message, exit (e.g., "Todo #5 not found")

**Alternatives Considered**:
- Custom exception classes: Rejected - over-engineering for simple CLI
- Return codes: Rejected - less user-friendly than direct messages
- Logging: Rejected - adds complexity, not needed for hackathon scope

## Best Practices Applied

### Python CLI Best Practices

1. **Entry Point**: `main.py` as single entry point with `if __name__ == "__main__"` guard
2. **Argument Parsing**: Use `argparse` with subparsers for command routing
3. **Exit Codes**: 0 for success, 1 for user errors (standard Unix convention)
4. **Output**: Direct `print()` to stdout (stderr not needed for simple CLI per spec)

### Code Quality (Constitutional Requirements)

1. **Type Hints**: All functions, methods, and class attributes fully typed
2. **Docstrings**: Module, class, and function docstrings following PEP 257
3. **Max Function Length**: 20 lines (excluding docstrings/comments)
4. **No Code Duplication**: DRY principle strictly enforced
5. **SOLID Principles**: Single responsibility, dependency inversion (service layer)

### Project Organization

1. **Absolute Imports**: All imports from `src/` root (e.g., `from src.models.todo import Todo`)
2. **Module Structure**: Clear separation - models, services, cli, main
3. **File Naming**: Snake_case for modules (e.g., `todo_service.py`)
4. **Class Naming**: PascalCase for classes (e.g., `TodoService`, `Todo`)

## Performance Considerations

**Expected Performance**:
- Add operation: O(1) - append to list + ID increment
- Target: <10ms for add with <100 todos in memory
- Memory usage: Minimal - Python strings + small dataclass overhead

**No Optimization Needed**:
- In-memory storage is inherently fast
- Small scale (<100 todos typical for single session)
- No I/O operations to optimize

## Integration Points

### Current Feature (Add Todo)
- **Input**: Command-line arguments (title, description)
- **Processing**: Validation → TodoService.add() → Success message
- **Output**: "Todo #X added successfully" or validation error

### Future Features (Interface Design)
- **View**: TodoService.list_all() → returns List[Todo]
- **Update**: TodoService.update(id, title?, description?) → updates existing
- **Delete**: TodoService.delete(id) → removes from storage
- **Complete**: TodoService.toggle_complete(id) → flips completed flag

All future features will use the same TodoService and Todo dataclass established in this feature.

## Open Questions & Decisions

### Q1: Should validation be in CLI or Service layer?
**Answer**: CLI layer validates raw input, Service layer assumes valid data. This follows fail-fast principle and keeps service layer focused on business logic.

### Q2: How to handle ID generation?
**Answer**: TodoService maintains internal counter, auto-increments on each add. Counter resets to 1 on application restart (in-memory).

### Q3: What happens if user provides both title and description as empty?
**Answer**: Validate title first (as it's the first positional argument), show "Title cannot be empty". User must fix one error at a time.

### Q4: Should we validate maximum length for title/description?
**Answer**: No. Feature spec has no length constraints. Accept any length string (Python strings are dynamically sized).

### Q5: How to structure main.py for future commands?
**Answer**: Use argparse subparsers. Main parser routes to command-specific handlers. Each command imports its handler and delegates.

## Summary

All technical decisions are finalized. No external dependencies beyond Python standard library and UV package manager. Architecture is simple, follows constitutional mandates, and supports all 5 planned features. Ready to proceed to Phase 1 (design artifacts).
