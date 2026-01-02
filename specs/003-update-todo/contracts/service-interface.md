# Service Interface Contract: TodoService Extension

## New Methods

### get_by_id(self, todo_id: int) -> Todo | None
Find todo by ID (linear search)

### update(self, todo_id: int, title: str, description: str) -> bool
Update todo's title and description  
Preconditions: title and description are pre-validated (non-empty)  
Returns: True if updated, False if not found  
Side Effects: Mutates todo in-place  
Preserves: id and completed status
