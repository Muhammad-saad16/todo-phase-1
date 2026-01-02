# Data Model: Update Todo Feature

**Feature**: Update Todo  
**Date**: 2025-12-27  

## Entities

### Todo (Existing - Unchanged)
- No changes to Todo dataclass
- Mutable (not frozen) - title/description can be mutated

## Service Layer Extensions

### get_by_id(todo_id: int) -> Todo | None
Find todo by ID (linear search, O(n))

### update(todo_id, title, desc) -> bool
Update title/description, preserve completed status  
Returns: True if found and updated, False if not found
