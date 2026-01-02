# Data Model: Mark Task as Complete

**Feature**: 005-mark-complete
**Date**: 2026-01-02
**Status**: Complete

## Overview

The Mark Complete feature modifies the **existing** Task entity's status field. No new entities are introduced.

## Entities

### Task (Existing - Status Field Modified)

The Task entity is defined in `src/models/task.py` and remains unchanged structurally.

```python
@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str = "incomplete"
```

| Field | Type | Description | Modified by Feature |
|-------|------|-------------|---------------------|
| id | int | Unique task identifier | No - read only |
| title | str | Task title | No - read only |
| description | str | Task details | No - read only |
| status | str | "incomplete" or "complete" | **Yes - toggled** |

## State Transitions

### Status Field State Machine

```
                toggle_task_status()
                ─────────────────────►
    ┌─────────────┐                   ┌─────────────┐
    │ incomplete  │                   │  complete   │
    └─────────────┘                   └─────────────┘
                ◄─────────────────────
                toggle_task_status()
```

**Valid States**:
- `"incomplete"` - Task has not been completed (default)
- `"complete"` - Task has been completed

**Transitions**:
- `incomplete` → `complete`: When user marks task as complete
- `complete` → `incomplete`: When user unmarks/toggles task back

## Storage

### In-Memory Store (Existing - No Changes)

Location: `src/services/task_service.py:8`

```python
_tasks: dict[int, Task] = {}
```

The toggle operation modifies the Task object in place within this dictionary.

## Data Access Pattern

### Toggle Operation

```
CLI (handle_complete)
    │
    ▼
Service (toggle_task_status)
    │
    ├── validate_task_id()
    │
    ├── Check task exists in _tasks
    │
    ▼
Toggle task.status in place
    │
    ▼
Return (task, None) or (None, error)
```

**Flow**:
1. User invokes `todo complete --id {task_id}`
2. `handle_complete()` calls `toggle_task_status(task_id)`
3. Function validates ID and checks existence
4. Toggles status field: incomplete ↔ complete
5. Returns updated task or error message

## Validation Rules

### Task ID Validation (Existing)

- Must be a positive integer (> 0)
- Validated by `validate_task_id()` function

### Status Toggle Validation

- No validation needed - status is always one of two valid values
- Toggle is deterministic: incomplete → complete, complete → incomplete

## No Schema Changes

This feature requires **zero changes** to:
- Task dataclass structure
- Storage structure
- Existing service functions (only adds new function)

All data model requirements are satisfied by existing implementation.
