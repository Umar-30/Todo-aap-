# CLI Interface Contract: Delete Task

**Feature**: 002-delete-task
**Date**: 2025-12-31
**Version**: 1.0.0

## Command Specification

### Delete Task Command

**Command**: `delete`

**Synopsis**:
```
python -m src.cli.main delete --id <task_id>
python -m src.cli.main delete -i <task_id>
```

**Arguments**:

| Argument | Short | Required | Type | Description |
|----------|-------|----------|------|-------------|
| --id | -i | Yes | int | Task ID to delete (positive integer) |

## Response Contracts

### Success Response

**Exit Code**: 0

**stdout Format**:
```
Task deleted successfully!
  ID: {id}
  Title: {title}
```

**Example**:
```
$ python -m src.cli.main delete -i 1
Task deleted successfully!
  ID: 1
  Title: Buy groceries
```

### Not Found Error Response

**Exit Code**: 1

**stderr Format**:
```
Error: Task with ID {id} not found
```

**Example**:
```
$ python -m src.cli.main delete -i 99
Error: Task with ID 99 not found
```

### Invalid ID Format Error Response

**Exit Code**: 1

**stderr Format**:
```
Error: Task ID must be a positive integer
```

**Examples**:
```
$ python -m src.cli.main delete -i 0
Error: Task ID must be a positive integer

$ python -m src.cli.main delete -i -5
Error: Task ID must be a positive integer
```

### Non-Integer ID Error (argparse)

**Exit Code**: 2

**stderr Format** (argparse default):
```
usage: main.py delete [-h] --id ID
main.py delete: error: argument --id/-i: invalid int value: 'abc'
```

## Behavior Contract

### Input Processing

1. CLI receives `--id` argument
2. argparse converts to integer (rejects non-numeric)
3. Service validates positive integer (rejects 0, negative)
4. Service checks if task exists
5. If exists, task is deleted and confirmation printed to stdout
6. If not found, error printed to stderr, exit code 1

### Validation Rules

| Input | Condition | Result |
|-------|-----------|--------|
| --id | Non-numeric "abc" | argparse error, exit code 2 |
| --id | Zero "0" | Error: "Task ID must be a positive integer", exit 1 |
| --id | Negative "-5" | Error: "Task ID must be a positive integer", exit 1 |
| --id | Valid but not found "99" | Error: "Task with ID 99 not found", exit 1 |
| --id | Valid and exists "1" | Success: Task deleted, exit 0 |

### Delete Behavior

- Task is permanently removed from in-memory storage
- Deleted task ID is not reused for new tasks
- Other tasks remain unchanged
- Confirmation shows the deleted task's ID and title

## Testing Contract

### Unit Test Cases

```python
def test_delete_task_success():
    """Valid task ID deletes task and returns deleted task"""

def test_delete_task_not_found():
    """Non-existent task ID returns not found error"""

def test_delete_task_invalid_id_zero():
    """ID of 0 returns validation error"""

def test_delete_task_invalid_id_negative():
    """Negative ID returns validation error"""

def test_delete_task_preserves_others():
    """Deleting one task does not affect other tasks"""
```

### Integration Test Cases

```python
def test_cli_delete_success():
    """CLI delete command with valid ID prints success message"""

def test_cli_delete_not_found():
    """CLI delete command with non-existent ID prints error to stderr"""

def test_cli_delete_invalid_id():
    """CLI delete command with invalid ID prints error to stderr"""
```
