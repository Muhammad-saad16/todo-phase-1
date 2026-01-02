# Quickstart Guide: Update Todo Feature

## Implementation Steps

### Step 1: Extend TodoService (src/services/todo_service.py)
Add get_by_id() method (8 lines)  
Add update() method (12 lines)

### Step 2: Create Update Handler (src/cli/update_handler.py)
Create handle_update() function (~25 lines - may need refactoring)  
Validate title and description (copy from add_handler)  
Call service.update()  
Print success or error message

### Step 3: Update Main (src/main.py)
Add update subparser with 3 args (id: int, title: str, description: str)  
Add routing: elif args.command == "update"

## Test Scenarios
1. Update existing todo
2. Empty title error
3. Empty description error
4. Todo not found error
5. Special characters
6. Long text
7. Update completed todo (preserve status)

## Total New Code: ~55 lines
