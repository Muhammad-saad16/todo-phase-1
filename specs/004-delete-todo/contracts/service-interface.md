# Service Interface Contract: TodoService Extension

## New Method

### delete(self, todo_id: int) -> bool

Delete a todo by its ID.

**Signature**:
```python
def delete(self, todo_id: int) -> bool:
    """Delete a todo by ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        True if todo was found and deleted, False otherwise
    """
```

**Preconditions**:
- todo_id is a valid integer (enforced by type hints and argparse)

**Behavior**:
- Searches for todo with matching ID
- If found: removes from list, returns True
- If not found: returns False, list unchanged

**Returns**:
- `True` if todo was found and successfully deleted
- `False` if todo with given ID does not exist

**Side Effects**:
- Mutates `self._todos` list by removing the todo
- Preserves IDs of all remaining todos

**Performance**:
- O(n) time complexity where n = number of todos
- Acceptable for lists with <100 items

**Dependencies**:
- Uses `get_by_id()` method for ID lookup
