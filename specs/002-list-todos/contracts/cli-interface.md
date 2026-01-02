# CLI Interface Contract: List Todos

**Feature**: List Todos
**Date**: 2025-12-27
**Version**: 1.0.0

## Overview

This document defines the command-line interface contract for the "List Todos" feature. The contract specifies exact command syntax, output format, and behavior for displaying all todos.

## Command Specification

### List Command

**Syntax**:
```bash
python src/main.py list
```

**Alternative (using UV)**:
```bash
uv run src/main.py list
```

**Description**: Display all todos with their ID, title, description, and completion status in a formatted table.

## Arguments

### Positional Arguments

None. The `list` command takes no additional arguments.

### Optional Arguments

None for this feature.

## Success Response

### Non-Empty List Output

**Format**: Formatted table with header and rows

**Template**:
```
ID    Status    Title                           Description
------------------------------------------------------------------------
{id}  {status}  {title}                         {description}
{id}  {status}  {title}                         {description}
...
```

**Example** (3 todos, 1 completed):
```
ID    Status    Title                           Description
------------------------------------------------------------------------
1     ✗         Buy groceries                   Get milk, bread, and eggs
2     ✓         Call dentist                    Schedule appointment for next week
3     ✗         Review PR #42                   Check code quality and tests
```

**Column Specifications**:
- **ID**: Left-aligned, 5 characters wide
- **Status**: 7 characters wide (includes unicode character)
  - `✓` for completed todos (completed=True)
  - `✗` for incomplete todos (completed=False)
- **Title**: Left-aligned, minimum 20 characters (expand as needed)
- **Description**: Left-aligned, no truncation (full text)

**Header**:
- Column names: "ID", "Status", "Title", "Description"
- Separator line: dashes (min 70 characters)

**Exit Code**: 0

### Empty List Output

**Format**: Plain text message

**Message**:
```
No todos found
```

**Exit Code**: 0

**Behavior**:
- Displayed when TodoService has zero todos
- No table header or separators shown
- Single line output

## Output Examples

### Example 1: List with Multiple Todos

**Context**: User has added 3 todos, completed 1

**Command**:
```bash
python src/main.py list
```

**Output**:
```
ID    Status    Title                           Description
------------------------------------------------------------------------
1     ✗         Buy groceries                   Get milk, bread, and eggs
2     ✓         Call dentist                    Schedule appointment for next week
3     ✗         Review PR #42                   Check code quality and tests
```

**Notes**:
- Todo #2 is marked complete (✓)
- Todos #1 and #3 are incomplete (✗)
- All displayed in ID order

### Example 2: List with Single Todo

**Context**: User has added 1 todo, not completed

**Command**:
```bash
python src/main.py list
```

**Output**:
```
ID    Status    Title                           Description
------------------------------------------------------------------------
1     ✗         Buy groceries                   Get milk, bread, and eggs
```

### Example 3: Empty List

**Context**: No todos have been added

**Command**:
```bash
python src/main.py list
```

**Output**:
```
No todos found
```

### Example 4: List with Long Text

**Context**: Todo has very long title and description

**Command**:
```bash
python src/main.py list
```

**Output**:
```
ID    Status    Title                                                Description
--------------------------------------------------------------------------------------------
1     ✗         This is a very long title that extends beyond the normal width    This is a very long description with lots of details about what needs to be done including multiple sentences and specific instructions
```

**Notes**:
- No truncation (per spec: no length limits)
- Terminal handles text wrapping if needed
- Columns maintain alignment

### Example 5: List After Add Operations

**Context**: User adds todos in one session, then lists them

**Command Sequence**:
```bash
python src/main.py add "Buy groceries" "Get milk and bread"
python src/main.py add "Call dentist" "Schedule appointment"
python src/main.py list
```

**Final Output (from list command)**:
```
ID    Status    Title                           Description
------------------------------------------------------------------------
1     ✗         Buy groceries                   Get milk and bread
2     ✗         Call dentist                    Schedule appointment
```

**Note**: In in-memory implementation, each command is a separate execution, so IDs restart. This example shows expected output if run in a single session (which requires modification for persistence).

## Interface Stability

### Backward Compatibility

**Guaranteed**:
- Command name `list` will not change
- No arguments required (simple invocation)
- Status indicators ✓ and ✗ will remain consistent
- "No todos found" message will not change
- Table format with header will remain

**Allowed Changes**:
- Optional flags for filtering (e.g., `--completed`, `--incomplete`) may be added in future
- Optional sorting flags (e.g., `--sort-by`) may be added in future
- Column widths may adjust for better readability
- NOT IN CURRENT SCOPE

### Versioning

**Current Version**: 1.0.0 (List feature only)

**Version Policy**: CLI interface is session-scoped (no persistent state), so versioning applies to command syntax and output format within a single application run.

## Implementation Requirements

### Argument Parsing

**Tool**: Python `argparse` module (existing from Add feature)

**Parser Extension**:
```python
# In main.py, add to existing parser
list_parser = subparsers.add_parser("list", help="List all todos")
# No additional arguments needed
```

### Output Generation

**Process**:
1. Handler calls `service.list_all()`
2. Check if list is empty:
   - If empty: print "No todos found", exit
3. Print header row
4. Print separator line
5. For each todo:
   - Determine status symbol: `"✓" if todo.completed else "✗"`
   - Format row with columns
   - Print row
6. Exit with code 0

**Formatting Example**:
```python
# Header
print(f"{'ID':<5} {'Status':<7} {'Title':<30} {'Description'}")
print("-" * 70)

# Rows
for todo in todos:
    status = "✓" if todo.completed else "✗"
    print(f"{todo.id:<5} {status:<7} {todo.title:<30} {todo.description}")
```

### Output Requirements

**Success Output**:
- Print to stdout (using `print()`)
- Multiple lines for table format
- Newline after each row

**Empty List Output**:
- Print to stdout (using `print()`)
- Single line: "No todos found"
- Newline at end

**No Additional Output**:
- No verbose logging
- No debug messages
- No progress indicators
- Just the table or message

## Testing Contract

### Manual Test Cases (From Spec)

**Test Case 1**: List with multiple todos
```bash
# Setup: Add 3 todos (2 incomplete, 1 completed)
Command: python src/main.py list
Expected: Table with 3 rows, correct status indicators
```

**Test Case 2**: Empty list
```bash
# Setup: Fresh application, no todos
Command: python src/main.py list
Expected: "No todos found"
```

**Test Case 3**: List with all incomplete
```bash
# Setup: Add 3 todos, none completed
Command: python src/main.py list
Expected: All todos show ✗ status
```

**Test Case 4**: List with all completed
```bash
# Setup: Add 3 todos, mark all completed
Command: python src/main.py list
Expected: All todos show ✓ status
```

### Edge Cases

**Test Case 5**: Long text handling
```bash
# Setup: Add todo with very long title and description
Command: python src/main.py list
Expected: Full text displayed, no truncation
```

**Test Case 6**: Special characters
```bash
# Setup: Add todo with special characters (from Add feature test)
Command: python src/main.py list
Expected: Special characters displayed correctly
```

**Test Case 7**: Unicode characters
```bash
# Setup: Add todo with unicode (emoji, accents)
Command: python src/main.py list
Expected: Unicode displayed correctly along with ✓/✗ indicators
```

## Future Extensions (Not in Current Scope)

**Planned Options** (for context, not implementation):
- `--completed` - Show only completed todos
- `--incomplete` - Show only incomplete todos
- `--sort-by <field>` - Sort by id, title, or status
- `--format <type>` - Output in different formats (json, csv)

**Not Planned**:
- Pagination (terminal scrollback sufficient)
- Interactive selection
- Inline editing
- Filtering by date (no dates in current data model)

## Integration with Existing Features

**Add Feature Integration**:
- Todos created via `add` command will appear in `list` output
- IDs assigned by `add` will display in list
- Validation from `add` ensures all listed todos have valid data

**Future Feature Integration**:
- **Update**: Modified todos will reflect in list
- **Delete**: Deleted todos won't appear in list
- **Complete**: Completed todos will show ✓ instead of ✗

## Summary

The CLI interface for List feature is simple and user-friendly:
- Zero-argument command: `list`
- Clear table format with headers
- Intuitive status indicators (✓/✗)
- Graceful empty list handling
- No truncation of content
- Follows Unix conventions (exit code 0)

This contract serves as the specification for CLI handler implementation and manual testing.
