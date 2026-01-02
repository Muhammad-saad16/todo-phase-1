# Data Model: Delete Todo Feature

**Feature**: Delete Todo
**Date**: 2025-12-27

## Entities

### Todo (Existing - Unchanged)
- No changes to Todo dataclass
- Delete operation removes entire Todo instance from storage

## Service Layer Extensions

### delete(todo_id: int) -> bool
Remove todo by ID (linear search, O(n))

**Implementation**:
```python
def delete(self, todo_id: int) -> bool:
    """Delete a todo by ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        True if todo was found and deleted, False otherwise
    """
    todo = self.get_by_id(todo_id)
    if todo is None:
        return False
    self._todos = [t for t in self._todos if t.id != todo_id]
    return True
```

**Behavior**:
- Uses existing get_by_id() to verify todo exists
- Creates new list excluding the deleted todo (preserves other IDs)
- Returns True on successful deletion
- Returns False if todo not found
- O(n) complexity for both verification and deletion (acceptable for <100 items)

**Side Effects**:
- Mutates self._todos list
- Deleted todo ID is permanently retired (not reused)
- Remaining todos keep original IDs unchanged
- List order preserved

**Dependencies**:
- Requires get_by_id() method (implemented in Update feature)
