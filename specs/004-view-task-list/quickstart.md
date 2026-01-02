# Quickstart: View Task List Implementation

**Feature**: 004-view-task-list
**Estimated Complexity**: Low (read-only, reuses existing infrastructure)

## Prerequisites

- [x] Task model exists (`src/models/task.py`)
- [x] `get_all_tasks()` exists (`src/services/task_service.py:49-51`)
- [x] CLI structure exists (`src/cli/main.py`)
- [x] Tests framework ready (`tests/`)

## Implementation Checklist

### 1. CLI Formatters (src/cli/main.py)

Add two formatting functions:

```python
def format_task(task: Task) -> str:
    """Format a single task for display."""
    return (
        f"[{task.id}] {task.title}\n"
        f"    Description: {task.description}\n"
        f"    Status: {task.status}"
    )

def format_task_list(tasks: list[Task]) -> str:
    """Format task list or empty state message."""
    if not tasks:
        return (
            "No tasks found.\n\n"
            "Use 'todo add --title \"...\" --description \"...\"' to create a task."
        )

    sorted_tasks = sorted(tasks, key=lambda t: t.id)
    header = f"Tasks ({len(sorted_tasks)} total):\n"
    task_blocks = "\n\n".join(format_task(t) for t in sorted_tasks)
    return header + "\n" + task_blocks
```

### 2. Command Handler (src/cli/main.py)

Add handler function:

```python
def handle_list() -> None:
    """Handle the list command."""
    tasks = get_all_tasks()
    print(format_task_list(tasks))
```

### 3. CLI Subparser (src/cli/main.py)

In `create_parser()`, add after other subparsers:

```python
# List command (no arguments needed)
subparsers.add_parser("list", help="List all tasks")
```

### 4. Main Function Update (src/cli/main.py)

In `main()`, add to the if/elif chain:

```python
elif args.command == "list":
    handle_list()
```

### 5. Import Update (src/cli/main.py)

Update imports to include `get_all_tasks`:

```python
from src.services.task_service import add_task, delete_task, update_task, get_all_tasks
```

## Testing Checklist

### Integration Tests (tests/integration/test_list_tasks.py)

Create new file with tests for:

- [ ] `test_list_empty_shows_message` - Empty state displays helpful message
- [ ] `test_list_single_task` - Single task displays correctly
- [ ] `test_list_multiple_tasks_sorted_by_id` - Multiple tasks sorted by ID
- [ ] `test_list_shows_all_fields` - All task fields visible
- [ ] `test_list_shows_correct_count` - Header shows correct count

## Verification Commands

```bash
# Run all tests
uv run pytest

# Run only list-related tests
uv run pytest tests/integration/test_list_tasks.py -v

# Manual testing
uv run python -m src.cli.main list
uv run python -m src.cli.main add --title "Test" --description "Test desc"
uv run python -m src.cli.main list
```

## Files to Modify

| File | Change |
|------|--------|
| `src/cli/main.py` | Add formatters, handler, subparser, import |
| `tests/integration/test_list_tasks.py` | New file with integration tests |

## Files Unchanged

| File | Reason |
|------|--------|
| `src/models/task.py` | Existing model sufficient |
| `src/services/task_service.py` | `get_all_tasks()` already exists |
| `tests/unit/test_task_service.py` | Service layer unchanged |

## Success Criteria

1. `todo list` shows all tasks when tasks exist
2. `todo list` shows helpful empty message when no tasks
3. Tasks sorted by ID ascending
4. All fields (id, title, description, status) displayed
5. All existing tests continue to pass
6. New integration tests pass
