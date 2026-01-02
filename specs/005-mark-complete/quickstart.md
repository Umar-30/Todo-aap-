# Quickstart: Mark Task as Complete Implementation

**Feature**: 005-mark-complete
**Estimated Complexity**: Low (toggle logic reuses existing patterns)

## Prerequisites

- [x] Task model exists with status field (`src/models/task.py`)
- [x] validate_task_id() exists (`src/services/task_service.py:59-67`)
- [x] _tasks dictionary exists (`src/services/task_service.py:8`)
- [x] CLI structure exists (`src/cli/main.py`)
- [x] Tests framework ready (`tests/`)

## Implementation Checklist

### 1. Service Layer (src/services/task_service.py)

Add toggle function after existing functions:

```python
def toggle_task_status(task_id: int) -> tuple[Task | None, str | None]:
    """Toggle a task's status between incomplete and complete.

    Args:
        task_id: The ID of the task to toggle.

    Returns:
        Tuple of (updated Task, None) on success.
        Tuple of (None, error_message) on failure.
    """
    # Validate task ID
    is_valid, error = validate_task_id(task_id)
    if not is_valid:
        return None, error

    # Check task exists
    if task_id not in _tasks:
        return None, f"Task with ID {task_id} not found"

    # Toggle status
    task = _tasks[task_id]
    task.status = "complete" if task.status == "incomplete" else "incomplete"

    return task, None
```

### 2. CLI Formatter (src/cli/main.py)

Add formatter function:

```python
def format_complete_success_message(task) -> str:
    """Format success message for task status toggle."""
    return (
        f"Task marked as {task.status}!\n"
        f"  ID: {task.id}\n"
        f"  Title: {task.title}\n"
        f"  Status: {task.status}"
    )
```

### 3. CLI Handler (src/cli/main.py)

Add command handler:

```python
def handle_complete(args: argparse.Namespace) -> int:
    """Handle the complete command."""
    task, error = toggle_task_status(args.id)

    if error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(format_complete_success_message(task))
    return 0
```

### 4. CLI Subparser (src/cli/main.py)

In `create_parser()`, add after list subparser:

```python
# Complete command
complete_parser = subparsers.add_parser("complete", help="Toggle task completion status")
complete_parser.add_argument(
    "--id", "-i",
    type=int,
    required=True,
    help="Task ID to toggle (positive integer)",
)
complete_parser.set_defaults(func=handle_complete)
```

### 5. Import Update (src/cli/main.py)

Update imports to include `toggle_task_status`:

```python
from src.services.task_service import add_task, delete_task, update_task, get_all_tasks, toggle_task_status
```

## Testing Checklist

### Unit Tests (tests/unit/test_task_service.py)

Add tests for toggle function:

- [ ] `test_toggle_incomplete_to_complete` - Toggle incomplete → complete
- [ ] `test_toggle_complete_to_incomplete` - Toggle complete → incomplete
- [ ] `test_toggle_preserves_other_fields` - ID, title, description unchanged
- [ ] `test_toggle_not_found` - Task doesn't exist
- [ ] `test_toggle_invalid_id` - Negative or zero ID

### Integration Tests (tests/integration/test_complete_task.py)

Create new file with tests for:

- [ ] `test_cli_complete_success` - Mark task complete via CLI
- [ ] `test_cli_complete_toggle_back` - Toggle back to incomplete
- [ ] `test_cli_complete_not_found` - Error on non-existent task
- [ ] `test_cli_complete_invalid_id` - Error on invalid ID

## Verification Commands

```bash
# Run all tests
uv run pytest

# Run only complete-related tests
uv run pytest tests/unit/test_task_service.py -k toggle -v
uv run pytest tests/integration/test_complete_task.py -v

# Manual testing
uv run python -m src.cli.main add --title "Test" --description "Test desc"
uv run python -m src.cli.main complete --id 1
uv run python -m src.cli.main list
uv run python -m src.cli.main complete --id 1
uv run python -m src.cli.main list
```

## Files to Modify

| File | Change |
|------|--------|
| `src/services/task_service.py` | Add toggle_task_status() |
| `src/cli/main.py` | Add formatter, handler, subparser, import |
| `tests/unit/test_task_service.py` | Add toggle unit tests |
| `tests/integration/test_complete_task.py` | New file with integration tests |

## Files Unchanged

| File | Reason |
|------|--------|
| `src/models/task.py` | Existing model sufficient |
| `src/lib/id_generator.py` | Not needed for toggle |

## Success Criteria

1. `todo complete --id 1` toggles task status
2. Repeated toggles alternate between complete/incomplete
3. Error messages match existing patterns
4. All existing tests continue to pass
5. New unit and integration tests pass
