# Data Model: Add Task Feature

**Feature**: 001-add-task
**Date**: 2025-12-31
**Status**: Complete

## Entities

### Task

The primary entity representing a todo item.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| id | int | Yes | auto-generated | Unique sequential identifier starting from 1 |
| title | str | Yes | - | Short name/summary of the task |
| description | str | Yes | - | Detailed information about the task |
| status | str | Yes | "incomplete" | Current state: "incomplete" or "complete" |

**Validation Rules**:
- `id`: Positive integer, automatically assigned, immutable after creation
- `title`: Non-empty string, whitespace-only rejected
- `description`: Non-empty string, whitespace-only rejected
- `status`: One of ["incomplete", "complete"]

**State Transitions**:
```
[Created] --> incomplete --> complete --> incomplete (toggle)
```

### TaskStore (Internal)

In-memory storage mechanism (not exposed to users).

| Field | Type | Description |
|-------|------|-------------|
| _tasks | dict[int, Task] | Dictionary mapping task ID to Task object |
| _next_id | int | Counter for next available ID |

## Relationships

```
TaskStore 1 ----contains---- * Task
```

- One TaskStore contains zero or more Tasks
- Each Task belongs to exactly one TaskStore
- Tasks are uniquely identified by ID within the store

## Data Flow

### Add Task Flow

```
User Input          Validation          Service             Storage
    │                   │                  │                   │
    │ title, desc       │                  │                   │
    ├──────────────────►│                  │                   │
    │                   │ validate         │                   │
    │                   ├─────────────────►│                   │
    │                   │                  │ generate_id()     │
    │                   │                  ├──────────────────►│
    │                   │                  │◄──────────────────┤
    │                   │                  │ create Task       │
    │                   │                  │ store Task        │
    │                   │                  ├──────────────────►│
    │◄─────────────────────────────────────┤ return Task       │
    │ confirmation                         │                   │
```

## Example Data

### Valid Task

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Get milk, bread, and eggs",
  "status": "incomplete"
}
```

### Storage State (after 3 tasks added)

```json
{
  "1": {"id": 1, "title": "Buy groceries", "description": "Get milk, bread, eggs", "status": "incomplete"},
  "2": {"id": 2, "title": "Call mom", "description": "Wish her happy birthday", "status": "incomplete"},
  "3": {"id": 3, "title": "Finish report", "description": "Q4 sales analysis", "status": "incomplete"}
}
```

## Future Considerations (Phase II+)

These fields are NOT implemented in Phase I but the model is designed to accommodate them:

- `created_at`: datetime - When task was created
- `updated_at`: datetime - When task was last modified
- `priority`: str - high/medium/low
- `tags`: list[str] - Category labels
- `due_date`: date - Deadline for completion

The current dataclass design allows easy extension without breaking existing functionality.
