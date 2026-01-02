# CLI Interface Contract: Add Task

**Feature**: 001-add-task
**Date**: 2025-12-31
**Version**: 1.0.0

## Command Specification

### Add Task Command

**Command**: `add`

**Synopsis**:
```
python -m src.cli.main add --title <title> --description <description>
python -m src.cli.main add -t <title> -d <description>
```

**Arguments**:

| Argument | Short | Required | Type | Description |
|----------|-------|----------|------|-------------|
| --title | -t | Yes | string | Task title (non-empty) |
| --description | -d | Yes | string | Task description (non-empty) |

## Response Contracts

### Success Response

**Exit Code**: 0

**stdout Format**:
```
Task created successfully!
  ID: {id}
  Title: {title}
  Description: {description}
  Status: incomplete
```

**Example**:
```
$ python -m src.cli.main add -t "Buy groceries" -d "Get milk and bread"
Task created successfully!
  ID: 1
  Title: Buy groceries
  Description: Get milk and bread
  Status: incomplete
```

### Validation Error Response

**Exit Code**: 1

**stderr Format**:
```
Error: {validation_message}
```

**Examples**:
```
$ python -m src.cli.main add -t "" -d "Some description"
Error: Title is required and cannot be empty

$ python -m src.cli.main add -t "My Task" -d "   "
Error: Description is required and cannot be empty
```

### Missing Argument Error

**Exit Code**: 2

**stderr Format** (argparse default):
```
usage: main.py add [-h] --title TITLE --description DESCRIPTION
main.py add: error: the following arguments are required: --title/-t, --description/-d
```

## Behavior Contract

### Input Processing

1. CLI receives `--title` and `--description` arguments
2. Arguments are passed to validation layer
3. Validation checks for empty/whitespace-only values
4. If validation fails, error message printed to stderr, exit code 1
5. If validation passes, task created with unique ID
6. Success message printed to stdout, exit code 0

### Validation Rules

| Input | Condition | Result |
|-------|-----------|--------|
| title | Empty string "" | Error: "Title is required and cannot be empty" |
| title | Whitespace only "   " | Error: "Title is required and cannot be empty" |
| title | Valid "My Task" | Pass |
| description | Empty string "" | Error: "Description is required and cannot be empty" |
| description | Whitespace only "   " | Error: "Description is required and cannot be empty" |
| description | Valid "Task details" | Pass |

### ID Generation

- IDs are sequential integers starting from 1
- Each successful `add` increments the ID counter
- IDs are unique within the application session
- IDs are not reused after task deletion (future feature)

## Testing Contract

### Unit Test Cases

```python
def test_add_task_success():
    """Valid title and description creates task with unique ID"""

def test_add_task_empty_title():
    """Empty title returns validation error"""

def test_add_task_whitespace_title():
    """Whitespace-only title returns validation error"""

def test_add_task_empty_description():
    """Empty description returns validation error"""

def test_add_task_sequential_ids():
    """Multiple adds generate sequential IDs"""
```

### Integration Test Cases

```python
def test_cli_add_success():
    """CLI add command with valid args prints success message"""

def test_cli_add_missing_title():
    """CLI add command without title exits with error"""

def test_cli_add_invalid_title():
    """CLI add command with empty title prints error to stderr"""
```
