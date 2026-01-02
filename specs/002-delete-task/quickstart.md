# Quickstart: Delete Task Feature

**Feature**: 002-delete-task
**Date**: 2025-12-31

## Prerequisites

- Python 3.13+ installed
- UV package manager installed
- Add Task feature implemented (001-add-task)
- Virtual environment activated

## Usage

### Delete a Task

First, add some tasks to have something to delete:

```bash
# Add tasks
python -m src.cli.main add -t "Buy groceries" -d "Get milk and bread"
python -m src.cli.main add -t "Call mom" -d "Wish her happy birthday"
python -m src.cli.main add -t "Finish report" -d "Q4 sales analysis"
```

Then delete a task by ID:

```bash
# Delete task with ID 2
python -m src.cli.main delete --id 2

# Or using short form
python -m src.cli.main delete -i 2
```

### Expected Output (Success)

```
Task deleted successfully!
  ID: 2
  Title: Call mom
```

### Expected Output (Not Found)

```bash
python -m src.cli.main delete -i 99
# Output: Error: Task with ID 99 not found
```

### Expected Output (Invalid ID)

```bash
# ID of 0
python -m src.cli.main delete -i 0
# Output: Error: Task ID must be a positive integer

# Negative ID
python -m src.cli.main delete -i -5
# Output: Error: Task ID must be a positive integer

# Non-numeric ID
python -m src.cli.main delete -i abc
# Output: error: argument --id/-i: invalid int value: 'abc'
```

## Running Tests

```bash
# Run all delete task tests
pytest tests/unit/test_task_service.py -k "delete" -v
pytest tests/integration/test_delete_task.py -v

# Run full test suite
pytest -v
```

## Verification Checklist

After implementation, verify:

- [ ] `python -m src.cli.main delete -i 1` deletes task 1 (after adding it first)
- [ ] Deleting again with same ID shows "not found" error
- [ ] `python -m src.cli.main delete -i 0` shows invalid ID error
- [ ] `python -m src.cli.main delete -i -5` shows invalid ID error
- [ ] `python -m src.cli.main delete -i abc` shows argparse error
- [ ] Other tasks are unaffected after deletion
- [ ] `pytest` runs all tests successfully

## Troubleshooting

### "Task with ID X not found"

The task doesn't exist. Either:
- It was already deleted
- The ID was never created
- You're using the wrong ID number

### "Task ID must be a positive integer"

You provided an invalid ID format:
- 0 is not valid (IDs start from 1)
- Negative numbers are not valid
- Make sure you're using a positive integer

### "invalid int value"

argparse couldn't convert your input to an integer. Make sure you're providing a number, not text.
