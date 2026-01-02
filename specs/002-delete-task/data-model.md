# Data Model: Delete Task Feature

**Feature**: 002-delete-task
**Date**: 2025-12-31
**Status**: Complete

## Entities

### Task (Existing - No Changes)

The Task entity is already defined in the Add Task feature. Delete operation uses the existing entity.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| id | int | Yes | auto-generated | Unique sequential identifier starting from 1 |
| title | str | Yes | - | Short name/summary of the task |
| description | str | Yes | - | Detailed information about the task |
| status | str | Yes | "incomplete" | Current state: "incomplete" or "complete" |

### TaskStore (Existing - Extended)

The existing in-memory storage mechanism is extended with delete operation.

| Field | Type | Description |
|-------|------|-------------|
| _tasks | dict[int, Task] | Dictionary mapping task ID to Task object |
| _next_id | int | Counter for next available ID (unchanged by delete) |

**Delete Behavior**:
- Task is removed from `_tasks` dictionary by ID
- `_next_id` is NOT decremented (deleted IDs are not reused)
- Other tasks remain unaffected

## Operations

### Delete Task Flow

```
User Input          Validation          Service             Storage
    │                   │                  │                   │
    │ task_id           │                  │                   │
    ├──────────────────►│                  │                   │
    │                   │ validate_id      │                   │
    │                   ├─────────────────►│                   │
    │                   │                  │ check exists      │
    │                   │                  ├──────────────────►│
    │                   │                  │◄──────────────────┤
    │                   │                  │ if exists:        │
    │                   │                  │   pop(task_id)    │
    │                   │                  ├──────────────────►│
    │                   │                  │◄──────────────────┤
    │◄─────────────────────────────────────┤ return Task/error │
    │ confirmation/error                   │                   │
```

## Validation Rules

### Task ID Validation

| Input | Condition | Result |
|-------|-----------|--------|
| task_id | Not an integer | Error: "Task ID must be a positive integer" |
| task_id | Less than 1 (0, negative) | Error: "Task ID must be a positive integer" |
| task_id | Does not exist in store | Error: "Task with ID {id} not found" |
| task_id | Valid and exists | Success: Task removed, return deleted task |

## Example Data

### Before Delete (3 tasks)

```json
{
  "1": {"id": 1, "title": "Buy groceries", "description": "Get milk, bread, eggs", "status": "incomplete"},
  "2": {"id": 2, "title": "Call mom", "description": "Wish her happy birthday", "status": "incomplete"},
  "3": {"id": 3, "title": "Finish report", "description": "Q4 sales analysis", "status": "incomplete"}
}
```

### After Delete (task_id=2)

```json
{
  "1": {"id": 1, "title": "Buy groceries", "description": "Get milk, bread, eggs", "status": "incomplete"},
  "3": {"id": 3, "title": "Finish report", "description": "Q4 sales analysis", "status": "incomplete"}
}
```

**Note**: Task ID 2 is permanently removed. If a new task is added, it will receive ID 4 (not 2).

## State Transitions

```
Task exists in _tasks ──[delete(id)]──► Task removed from _tasks
                                        (ID not reused)

Task not in _tasks ────[delete(id)]──► Error: "Task with ID {id} not found"
                                       (No state change)
```

## Future Considerations (Phase II+)

These capabilities are NOT implemented in Phase I:

- **Soft delete**: Mark as deleted instead of removing
- **Undo functionality**: Restore recently deleted tasks
- **Batch delete**: Delete multiple tasks at once
- **Cascade delete**: Delete related entities (tags, reminders)

The current design allows easy extension for these features.
