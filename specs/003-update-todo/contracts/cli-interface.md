# CLI Interface Contract: Update Todo

**Command**: `python src/main.py update <id> "title" "description"`

## Success Response
- Message: "Todo #X updated successfully"
- Exit Code: 0

## Error Responses
1. **Empty Title**: "Title cannot be empty" (exit 1)
2. **Empty Description**: "Description cannot be empty" (exit 1)
3. **Not Found**: "Todo #X not found" (exit 1)
4. **Invalid ID**: argparse error (exit 2)
