# CLI Interface Contract: Mark Task as Complete

**Feature**: 005-mark-complete
**Date**: 2026-01-02
**Version**: 1.0.0

## Command Specification

### `todo complete`

Toggle a task's completion status between "incomplete" and "complete".

#### Synopsis

```
todo complete --id <task_id>
todo complete -i <task_id>
```

#### Arguments

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| --id, -i | int | Yes | Task ID to toggle (positive integer) |

#### Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success - task status toggled |
| 1 | Error - invalid ID or task not found |

## Output Specification

### Success Output: Task Marked Complete

When an incomplete task is marked as complete:

```
Task marked as complete!
  ID: {id}
  Title: {title}
  Status: complete
```

**Example**:
```
Task marked as complete!
  ID: 1
  Title: Buy groceries
  Status: complete
```

### Success Output: Task Marked Incomplete

When a complete task is toggled back to incomplete:

```
Task marked as incomplete!
  ID: {id}
  Title: {title}
  Status: incomplete
```

**Example**:
```
Task marked as incomplete!
  ID: 1
  Title: Buy groceries
  Status: incomplete
```

### Error Output: Task Not Found

When the specified task ID does not exist:

```
Error: Task with ID {id} not found
```

**Example**:
```
Error: Task with ID 999 not found
```

### Error Output: Invalid Task ID

When the task ID is not a positive integer:

```
Error: Task ID must be a positive integer
```

## Integration Points

### Service Layer

| Function | Location | Purpose |
|----------|----------|---------|
| `toggle_task_status()` | `src/services/task_service.py` | Toggle status (to be implemented) |
| `validate_task_id()` | `src/services/task_service.py:59-67` | Validate ID format |

### CLI Layer (To Be Implemented)

| Component | Location | Purpose |
|-----------|----------|---------|
| `format_complete_success_message()` | `src/cli/main.py` | Format success output |
| `handle_complete()` | `src/cli/main.py` | Command handler |
| complete subparser | `src/cli/main.py` | Command registration |

## Behavior Guarantees

1. **Idempotent Toggle**: Multiple toggles alternate between complete/incomplete
2. **Atomic Operation**: Status changes immediately upon command execution
3. **Non-destructive**: Only status field changes, all other task data preserved
4. **Consistent Error Messages**: Same error format as delete/update commands

## Error Cases

| Condition | Error Message | Exit Code |
|-----------|---------------|-----------|
| ID is 0 | "Task ID must be a positive integer" | 1 |
| ID is negative | "Task ID must be a positive integer" | 1 |
| ID not found | "Task with ID {id} not found" | 1 |

## Compatibility

- **Python**: 3.13+
- **Platform**: Cross-platform (Windows, Linux, macOS)
- **Encoding**: UTF-8
