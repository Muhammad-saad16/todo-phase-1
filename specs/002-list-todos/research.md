# Research: List Todos Feature

**Feature**: List Todos
**Date**: 2025-12-27
**Phase**: 0 (Outline & Research)

## Overview

This document consolidates research findings and design decisions for the "List Todos" feature. All technical infrastructure is already in place from the Add Todo feature, so this document focuses on the new components needed for listing functionality.

## Technology Stack (Inherited from Add Feature)

### Python Version & Package Manager

**Decision**: Python 3.13+ with UV package manager

**Rationale**: Already established in Add Todo feature. No changes needed.

### CLI Framework

**Decision**: Python standard library `argparse` module

**Rationale**: Already configured in Add feature. Will add new `list` subcommand to existing parser structure.

### Data Storage

**Decision**: In-memory Python list within TodoService

**Rationale**: Already implemented. Will add `list_all()` method to retrieve all todos from `_todos` list.

## New Components for List Feature

### 1. Output Formatting Strategy

**Decision**: Simple formatted table with aligned columns

**Rationale**:
- CLI output needs to be readable and scannable
- Table format with columns: ID | Status | Title | Description
- Use string formatting with width specifications for alignment
- No external table libraries needed (keep zero dependencies)

**Alternatives Considered**:
- Rich library (tabulate, prettytable): Rejected - adds external dependency
- Simple list format: Rejected - less readable for multiple todos
- JSON output: Rejected - not user-friendly for CLI display

**Implementation Approach**:
- Calculate column widths based on content
- Use f-strings with width specifiers: `f"{id:<5} {status:<7} {title:<30} {description}"`
- Header row with separators for clarity

### 2. Status Indicators

**Decision**: Unicode characters ✓ and ✗

**Rationale**:
- Spec explicitly requires ✓ (U+2713 CHECK MARK) for completed
- Spec explicitly requires ✗ (U+2717 BALLOT X) for incomplete
- Modern terminals support unicode
- Visually distinct and intuitive

**Alternatives Considered**:
- ASCII alternatives ([X] / [ ]): Rejected - spec requires unicode
- Color coding: Rejected - not specified, adds complexity
- Emoji: Rejected - spec specifies specific unicode characters

### 3. Empty List Handling

**Decision**: Display "No todos found" message

**Rationale**:
- Spec explicitly requires this message
- Provides clear feedback to users
- Prevents confusing empty output
- User-friendly for new users or empty sessions

**Implementation**:
```python
if not todos:
    print("No todos found")
    return
```

### 4. TodoService Method Design

**Decision**: Add `list_all() -> list[Todo]` method to TodoService

**Rationale**:
- Simple retrieval method
- Returns copy or reference to `_todos` list
- No filtering or sorting needed (display in ID order)
- Follows service layer pattern from Add feature

**Method Signature**:
```python
def list_all(self) -> list[Todo]:
    """Return all todos in storage.

    Returns:
        List of all Todo instances (may be empty)
    """
    return self._todos
```

**Notes**:
- Returns actual list reference (safe since in-memory, single session)
- Could return copy (`list(self._todos)`) for immutability but not needed for hackathon scope

## Architecture Patterns (Inherited)

### Service Layer Pattern

**Decision**: TodoService continues as singleton managing state

**Rationale**: Already established. Add one new method (`list_all()`).

### Command Handler Pattern

**Decision**: New `list_handler.py` in `src/cli/`

**Rationale**:
- Follows same pattern as `add_handler.py`
- Single responsibility: format and display todos
- Encapsulates formatting logic separate from main routing

**Handler Structure**:
- `handle_list(args, service: TodoService) -> None`
- Calls `service.list_all()`
- Formats output
- Prints to stdout

## Formatting Specifications

### Table Format

```
ID    Status    Title                Description
------------------------------------------------------------------
1     ✗         Buy groceries        Get milk, bread, and eggs
2     ✓         Call dentist         Schedule appointment for next week
3     ✗         Review PR #42        Check code quality and tests
```

**Column Widths**:
- ID: 5 characters (left-aligned)
- Status: 7 characters (centered with indicator)
- Title: Dynamic (minimum 20, expand as needed)
- Description: Remaining space (no truncation per spec)

**Header**:
- Column names
- Separator line (dashes)
- Blank line before data rows (optional, for readability)

**Alignment**:
- ID: Left-aligned
- Status: Centered
- Title: Left-aligned
- Description: Left-aligned

### Status Indicator Mapping

```python
status_symbol = "✓" if todo.completed else "✗"
```

## Best Practices Applied

### Python CLI Output

1. **Direct print() to stdout**: Simple and effective for CLI
2. **No colors**: Keep it simple, terminal-agnostic
3. **Readable spacing**: Use whitespace for column separation
4. **Header row**: Clearly label columns
5. **Empty state message**: Helpful user feedback

### Code Quality (Constitutional Requirements)

1. **Type Hints**: `handle_list(args, service: TodoService) -> None`
2. **Docstrings**: Module, function docstrings
3. **Max 20 Lines**: Formatting logic may need helper function
4. **SOLID**: Single responsibility (list handler only displays)
5. **DRY**: No duplication with add handler

## Integration Points

### Current Feature (List Todos)
- **Input**: `list` subcommand (no additional arguments)
- **Processing**: TodoService.list_all() → Format → Print
- **Output**: Formatted table or "No todos found"

### Integration with Add Feature
- **Shared**: TodoService, Todo model, main.py argparse setup
- **New**: list subcommand, list_handler, list_all() method

### Future Features
- **Update/Delete/Complete**: Will use `list_all()` or `get_by_id()` to find todos
- **Filtering/Sorting**: Could extend `list_all()` with parameters (not in current scope)

## Performance Considerations

**Expected Performance**:
- List operation: O(n) - iterate all todos for formatting
- Target: <10ms for <100 todos
- Memory: Minimal - no copying, direct iteration

**No Optimization Needed**:
- Small scale (hackathon scope)
- In-memory is fast
- No I/O bottlenecks

## Open Questions & Decisions

### Q1: Should we paginate long lists?
**Answer**: No. Spec doesn't require it, hackathon scope assumes <100 todos. Terminal scrollback is sufficient.

### Q2: Should we truncate long titles/descriptions?
**Answer**: No. Spec says "no length limits" from Add feature. Display full text.

### Q3: Should we sort todos?
**Answer**: Display in storage order (by ID). Spec says "in the order they are stored".

### Q4: Should we add colors for completed/incomplete?
**Answer**: No. Not specified. Keep simple with unicode indicators only.

### Q5: How to handle very wide terminals vs narrow ones?
**Answer**: Use reasonable column widths. Let terminal handle wrapping if needed.

## Summary

All technical decisions finalized. No new external dependencies. Architecture extends Add feature cleanly. Simple table format with unicode status indicators. Ready to proceed to Phase 1 (design artifacts).
