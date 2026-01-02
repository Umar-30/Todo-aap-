# CLI Interface Contract: View Task List

**Feature**: 004-view-task-list
**Date**: 2026-01-02
**Version**: 1.0.0

## Command Specification

### `todo list`

Display all tasks in the system.

#### Synopsis

```
todo list
```

#### Arguments

None.

#### Options

None.

#### Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success (tasks displayed or empty state shown) |

## Output Specification

### Success Output: Tasks Exist

When tasks exist in the system:

```
Tasks ({count} total):

[{id}] {title}
    Description: {description}
    Status: {status}

[{id}] {title}
    Description: {description}
    Status: {status}
...
```

**Format Rules**:
- Header: `Tasks ({count} total):` where count is number of tasks
- Blank line after header
- Each task block:
  - Line 1: `[{id}] {title}` - ID in brackets, space, title
  - Line 2: `    Description: {description}` - 4 spaces indent
  - Line 3: `    Status: {status}` - 4 spaces indent
- Blank line between task blocks
- Tasks sorted by ID ascending

**Example**:
```
Tasks (3 total):

[1] Buy groceries
    Description: Get milk, bread, and eggs
    Status: incomplete

[2] Call mom
    Description: Wish her happy birthday
    Status: complete

[3] Finish report
    Description: Q4 sales analysis
    Status: incomplete
```

### Success Output: Empty State

When no tasks exist:

```
No tasks found.

Use 'todo add --title "..." --description "..."' to create a task.
```

**Format Rules**:
- First line: `No tasks found.`
- Blank line
- Hint line with add command example

## Integration Points

### Service Layer

| Function | Location | Purpose |
|----------|----------|---------|
| `get_all_tasks()` | `src/services/task_service.py:49-51` | Returns all tasks |

### CLI Layer (To Be Implemented)

| Component | Location | Purpose |
|-----------|----------|---------|
| `format_task()` | `src/cli/main.py` | Format single task |
| `format_task_list()` | `src/cli/main.py` | Format task list or empty state |
| `handle_list()` | `src/cli/main.py` | Command handler |
| list subparser | `src/cli/main.py` | Command registration |

## Behavior Guarantees

1. **Idempotent**: Running `list` multiple times produces same output (given same data)
2. **Non-destructive**: Command never modifies task data
3. **Deterministic Order**: Tasks always appear in ID-ascending order
4. **Complete Display**: All task fields shown for every task
5. **Graceful Empty**: Empty state shows helpful guidance, not error

## Error Cases

This command has no error cases:
- Empty list is valid output (not an error)
- No user input to validate
- No external dependencies that could fail

## Compatibility

- **Python**: 3.13+
- **Platform**: Cross-platform (Windows, Linux, macOS)
- **Encoding**: UTF-8
