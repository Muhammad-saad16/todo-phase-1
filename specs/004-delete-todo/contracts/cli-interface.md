# CLI Interface Contract: Delete Todo

**Command**: `python src/main.py delete <id>`

## Arguments

- `id` (required): Integer ID of the todo to delete

## Success Response

- Message: "Todo #X deleted successfully" (where X is the todo ID)
- Exit Code: 0

## Error Responses

1. **Not Found**: "Todo #X not found" (exit 1)
2. **Invalid ID**: argparse error for non-integer ID (exit 2)

## Examples

### Successful Deletion
```bash
$ python src/main.py delete 2
Todo #2 deleted successfully
$ echo $?
0
```

### Non-Existent ID
```bash
$ python src/main.py delete 99
Todo #99 not found
$ echo $?
1
```

### Invalid ID (Non-Integer)
```bash
$ python src/main.py delete abc
usage: main.py delete [-h] id
main.py delete: error: argument id: invalid int value: 'abc'
$ echo $?
2
```
