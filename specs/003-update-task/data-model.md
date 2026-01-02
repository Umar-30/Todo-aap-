# Data Model: Update Task Feature

**Feature**: 003-update-task
**Date**: 2026-01-02
**Status**: Complete

## Entities

### Task (Existing - No Changes)

The primary entity representing a todo item. This feature does not modify the Task model.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| id | int | Yes | auto-generated | Unique sequential identifier (immutable) |
| title | str | Yes | - | Short name/summary of the task (mutable) |
| description | str | Yes | - | Detailed information about the task (mutable) |
| status | str | Yes | "incomplete" | Current state (not modified by update feature) |

**Validation Rules** (applied during update):
- `id`: Must be positive integer, must exist in storage
- `title`: Non-empty string, whitespace-only rejected
- `description`: Non-empty string, whitespace-only rejected
- `status`: Not modified by this feature

**Mutability for Update**:
- `id`: Immutable - preserved during update
- `title`: Mutable - can be updated
- `description`: Mutable - can be updated
- `status`: Mutable - but not by this feature

### TaskStore (Existing - No Changes)

In-memory storage mechanism.

| Field | Type | Description |
|-------|------|-------------|
| _tasks | dict[int, Task] | Dictionary mapping task ID to Task object |

## Data Flow

### Update Task Flow

```
User Input          Validation          Service             Storage
    │                   │                  │                   │
    │ id, title, desc   │                  │                   │
    ├──────────────────►│                  │                   │
    │                   │ validate_task_id │                   │
    │                   ├─────────────────►│                   │
    │                   │                  │ check existence   │
    │                   │                  ├──────────────────►│
    │                   │                  │◄──────────────────┤
    │                   │ validate_title   │                   │
    │                   ├─────────────────►│                   │
    │                   │ validate_desc    │                   │
    │                   ├─────────────────►│                   │
    │                   │                  │ update task       │
    │                   │                  │ title = new_title │
    │                   │                  │ desc = new_desc   │
    │◄─────────────────────────────────────┤ return Task       │
    │ confirmation                         │                   │
```

### Error Flow

```
User Input          Validation          Response
    │                   │                   │
    │ invalid id        │                   │
    ├──────────────────►│                   │
    │                   │ validate fails    │
    │◄──────────────────┤                   │
    │ "Task ID must..." │                   │
    │                   │                   │
    │ id=999 (missing)  │                   │
    ├──────────────────►│                   │
    │                   │ task not found    │
    │◄──────────────────┤                   │
    │ "Task with ID..." │                   │
    │                   │                   │
    │ empty title       │                   │
    ├──────────────────►│                   │
    │                   │ validate fails    │
    │◄──────────────────┤                   │
    │ "Title is req..." │                   │
```

## Example Data

### Before Update

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Weekly shopping",
  "status": "incomplete"
}
```

### After Update (title and description changed)

```json
{
  "id": 1,
  "title": "Buy organic groceries",
  "description": "Weekly organic shopping at farmer's market",
  "status": "incomplete"
}
```

Note: `id` and `status` remain unchanged.

## State Transitions

The update operation does not change task status. It only modifies title and description.

```
Task State: incomplete
    │
    ├──[update title/desc]──► incomplete (same state, new values)
    │
Task State: complete
    │
    ├──[update title/desc]──► complete (same state, new values)
```

## Integration with Existing Operations

| Operation | Pre-condition | Effect on Task |
|-----------|---------------|----------------|
| add_task | N/A | Creates new task |
| **update_task** | Task must exist | Modifies title and description |
| delete_task | Task must exist | Removes task from storage |
| get_all_tasks | N/A | Returns all tasks (including updated ones) |
