# Service Contract: TodoService.toggle_complete()

**Feature**: 005-complete-todo
**Date**: 2025-12-27
**Contract Type**: Service Layer Method

## Method Signature

```python
def toggle_complete(self, todo_id: int) -> bool:
    """Toggle a todo's completion status.

    Args:
        todo_id: The ID of the todo to toggle

    Returns:
        True if todo was found and toggled, False otherwise
    """
```

## Contract Specification

### Input Contract

**Parameter**: `todo_id`
- **Type**: `int`
- **Constraints**: Any integer value (positive, negative, or zero)
- **Validation**: None at service layer (caller responsible for validation)
- **Examples**:
  - Valid: `1`, `42`, `999`
  - Invalid (type): `"1"`, `1.5`, `None` (will fail at Python type level)

### Output Contract

**Return Type**: `bool`

**Return Values**:
- `True`: Todo with `todo_id` was found and its `completed` field was successfully toggled
- `False`: Todo with `todo_id` was not found (does not exist in `_todos` list)

**Guarantees**:
- Method ALWAYS returns a boolean (never None, never raises exception)
- Return value indicates success/failure unambiguously

### Side Effects

**State Mutation** (when returning True):
- **Target**: The `completed` field of the Todo object with matching ID
- **Operation**: Boolean flip via `todo.completed = not todo.completed`
- **Scope**: ONLY the `completed` field is modified; `id`, `title`, and `description` remain unchanged
- **Persistence**: Change persists in `_todos` list for application session lifetime

**No Mutation** (when returning False):
- No state changes occur
- `_todos` list remains unchanged

### Preconditions

**Required**:
- `TodoService` instance must be initialized (constructor called)
- `_todos` list must be initialized (handled by `__init__`)

**Optional**:
- Todo with `todo_id` may or may not exist (method handles both cases)
- `_todos` list may be empty (method returns False gracefully)

### Postconditions

**When returns True**:
- Todo with `todo_id` exists in `_todos`
- Todo's `completed` field has opposite value from before call
- All other todos in `_todos` remain unchanged
- `_next_id` counter remains unchanged
- Length of `_todos` list remains unchanged

**When returns False**:
- Todo with `todo_id` does not exist in `_todos`
- No state changes occurred
- `_todos` list identical to pre-call state

### Error Handling

**No Exceptions Raised**:
- Method NEVER raises exceptions
- Invalid ID returns False (graceful degradation)
- Empty list returns False (no special case needed)

**Type Errors**:
- If non-integer passed, Python type system will raise `TypeError` BEFORE method executes
- This is caller responsibility (handled by argparse in CLI layer)

## Behavioral Contracts

### Idempotency

**NOT Idempotent**:
- Calling twice with same ID produces different results:
  - 1st call: `False → True`, returns True
  - 2nd call: `True → False`, returns True
  - 3rd call: `False → True`, returns True
- Each call toggles state

### Atomicity

**Atomic Operation**:
- Boolean assignment is atomic in Python
- No intermediate state exists
- Either succeeds completely (toggle + return True) or fails completely (return False)

### Consistency

**Maintains Invariants**:
- Todo ID remains unique and unchanged
- `completed` field remains boolean type (cannot become None or other type)
- List order remains stable (no reordering)
- `_next_id` counter unaffected (IDs never change)

## Examples

### Example 1: Successful Toggle (Incomplete → Complete)

**Initial State**:
```python
_todos = [
    Todo(id=1, title="Buy milk", description="From store", completed=False)
]
```

**Method Call**:
```python
result = service.toggle_complete(1)
```

**Return Value**: `True`

**Final State**:
```python
_todos = [
    Todo(id=1, title="Buy milk", description="From store", completed=True)
]
```

### Example 2: Successful Toggle (Complete → Incomplete)

**Initial State**:
```python
_todos = [
    Todo(id=2, title="Read book", description="Chapter 5", completed=True)
]
```

**Method Call**:
```python
result = service.toggle_complete(2)
```

**Return Value**: `True`

**Final State**:
```python
_todos = [
    Todo(id=2, title="Read book", description="Chapter 5", completed=False)
]
```

### Example 3: Non-Existent ID

**Initial State**:
```python
_todos = [
    Todo(id=1, title="Buy milk", description="From store", completed=False)
]
```

**Method Call**:
```python
result = service.toggle_complete(99)
```

**Return Value**: `False`

**Final State**:
```python
_todos = [
    Todo(id=1, title="Buy milk", description="From store", completed=False)
]
# No changes
```

### Example 4: Empty List

**Initial State**:
```python
_todos = []
```

**Method Call**:
```python
result = service.toggle_complete(1)
```

**Return Value**: `False`

**Final State**:
```python
_todos = []
# No changes
```

### Example 5: Multiple Todos (Only Target Toggles)

**Initial State**:
```python
_todos = [
    Todo(id=1, title="Todo 1", description="Desc 1", completed=False),
    Todo(id=2, title="Todo 2", description="Desc 2", completed=True),
    Todo(id=3, title="Todo 3", description="Desc 3", completed=False)
]
```

**Method Call**:
```python
result = service.toggle_complete(2)
```

**Return Value**: `True`

**Final State**:
```python
_todos = [
    Todo(id=1, title="Todo 1", description="Desc 1", completed=False),  # Unchanged
    Todo(id=2, title="Todo 2", description="Desc 2", completed=False),  # Toggled
    Todo(id=3, title="Todo 3", description="Desc 3", completed=False)   # Unchanged
]
```

## Performance Contract

### Time Complexity

**Worst Case**: O(n) where n = number of todos
- Dominated by `get_by_id()` which iterates through list
- Boolean toggle is O(1)

**Best Case**: O(1) if todo is first in list

**Average Case**: O(n/2) = O(n)

### Space Complexity

**Memory**: O(1)
- No new allocations
- Mutates existing Todo object in-place
- No temporary data structures

### Performance Guarantees

Per specification SC-005: Operations must complete under 10ms for <100 todos
- O(n) iteration acceptable for this scale
- Boolean toggle adds negligible overhead

## Integration Contract

### Dependencies

**Direct Dependencies**:
- `get_by_id(todo_id: int) -> Todo | None`: Used for lookup
  - Must exist in same class
  - Must return None if not found
  - Must return Todo object if found

**Indirect Dependencies**:
- `Todo` dataclass with `completed: bool` field
- `_todos: list[Todo]` instance variable

### Callers

**Expected Callers**:
- `handle_complete()` in `src/cli/complete_handler.py`
- Manual test script `test_complete_feature.py`

**Caller Responsibilities**:
- Provide integer todo_id (validated by argparse or test setup)
- Handle return value (True/False) appropriately
- Display messages and set exit codes based on result

## Testing Contract

### Required Test Cases

**Success Cases**:
1. Toggle incomplete todo to complete
2. Toggle complete todo to incomplete
3. Toggle same todo multiple times (verify alternating state)
4. Toggle todo in list with multiple todos (verify others unchanged)

**Error Cases**:
1. Toggle non-existent ID (verify returns False)
2. Toggle from empty list (verify returns False)
3. Toggle already-deleted todo (verify returns False)

**Edge Cases**:
1. Toggle with non-sequential IDs in list
2. Toggle immediately after add (verify defaults to False first)
3. Toggle todos with same title (verify ID targeting works)

### Test Assertions

```python
# Success assertion
assert service.toggle_complete(valid_id) == True
assert todo.completed == expected_status

# Error assertion
assert service.toggle_complete(invalid_id) == False
assert len(service.list_all()) == original_count  # No side effects

# State assertion
initial_state = todo.completed
service.toggle_complete(todo.id)
assert todo.completed == (not initial_state)
```

## Versioning

**Version**: 1.0.0
**Status**: Draft
**Breaking Changes**: None (new method, no existing contracts modified)

## Compliance

**Constitutional Requirements**:
- ✅ Complete type hints: `def toggle_complete(self, todo_id: int) -> bool`
- ✅ Function length: 8 lines (under 20-line limit)
- ✅ Docstring: Complete with Args and Returns
- ✅ DRY: Reuses existing `get_by_id()` method
- ✅ SOLID: Single Responsibility (only toggles completion)

**Specification Requirements**:
- ✅ FR-002: Locate todo by unique ID (via get_by_id)
- ✅ FR-003: Toggle completion status (incomplete ↔ complete)
- ✅ Returns success indicator for caller to determine messaging
