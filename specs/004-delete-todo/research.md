# Research: Delete Todo Feature

**Feature**: Delete Todo
**Date**: 2025-12-27
**Phase**: 0 (Outline & Research)

## Technology Stack (Inherited)

All technology decisions inherit from Add, List, and Update features - no new dependencies.

## Key Design Decisions

### 1. Delete Method Design

**Decision**: `delete(todo_id: int) -> bool`
**Returns**: True if found and deleted, False if not found

**Rationale**:
- Matches the pattern established by update() method
- Boolean return allows caller to distinguish success vs not-found
- Simple signature - deletion doesn't require additional parameters

**Alternatives Considered**:
- `delete(todo_id: int) -> None` with exception on not-found: Rejected - exceptions for control flow is anti-pattern
- `delete(todo_id: int) -> Todo | None` returning deleted todo: Rejected - unnecessary complexity, caller doesn't need deleted data
- `delete(todo_id: int) -> tuple[bool, str]` with message: Rejected - handler should own message formatting

### 2. List Mutation Strategy

**Decision**: Use list comprehension to create new list excluding deleted todo
**Implementation**: `self._todos = [t for t in self._todos if t.id != todo_id]`

**Rationale**:
- Preserves original IDs of remaining todos (no re-indexing)
- Simple, pythonic approach
- O(n) performance acceptable for <100 todos
- Immutable approach avoids index-based deletion bugs

**Alternatives Considered**:
- `list.remove()` with ID lookup: Rejected - requires finding todo first, two iterations
- Index-based deletion with `del`: Rejected - requires index lookup, error-prone
- Filter with `filter()` function: Rejected - list comprehension more readable

### 3. ID Lookup Reuse

**Decision**: Reuse existing `get_by_id()` method from Update feature
**Flow**: delete() calls get_by_id() to verify existence before deletion

**Rationale**:
- DRY principle - avoid duplicating ID lookup logic
- Consistent behavior across update and delete operations
- get_by_id() already handles not-found case (returns None)

**Alternatives Considered**:
- Inline ID lookup in delete(): Rejected - code duplication
- Separate _find_index() helper: Rejected - get_by_id() already exists

### 4. Error Handling Strategy

**Decision**: Return False for not-found, let handler print error and exit
**Division of Responsibility**:
- Service layer: Returns success/failure as boolean
- Handler layer: Interprets result, prints messages, exits with appropriate code

**Rationale**:
- Separation of concerns (service doesn't know about CLI)
- Matches pattern from update_handler
- Service remains testable without CLI dependencies

### 5. No Confirmation Prompt

**Decision**: Immediate deletion without confirmation
**Rationale** (from spec assumptions):
- Single-step operation keeps CLI simple
- In-memory storage means no persistent data loss risk
- Users can easily re-add if deleted by mistake
- Matches typical CLI tool behavior (e.g., rm without -i)

**Alternatives Considered**:
- Add --force flag: Rejected - unnecessary complexity for hackathon scope
- Interactive confirmation: Rejected - violates simplicity principle

All decisions finalized. Ready for Phase 1.
