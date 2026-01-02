# Data Model: View Task List

**Feature**: 004-view-task-list
**Date**: 2026-01-02
**Status**: Complete

## Overview

The View Task List feature is **read-only** and uses existing data models without modification.

## Entities

### Task (Existing - No Changes)

The Task entity is defined in `src/models/task.py` and remains unchanged.

```python
@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str = "incomplete"
```

| Field | Type | Description | Display in List |
|-------|------|-------------|-----------------|
| id | int | Unique task identifier | Yes - shown as `[{id}]` |
| title | str | Task title | Yes - main heading |
| description | str | Task details | Yes - indented below title |
| status | str | "incomplete" or "complete" | Yes - shown as `Status: {status}` |

## Storage

### In-Memory Store (Existing - No Changes)

Location: `src/services/task_service.py:8`

```python
_tasks: dict[int, Task] = {}
```

The list feature reads from this dictionary via `get_all_tasks()`.

## Data Access Pattern

### Read Operation

```
CLI (handle_list)
    │
    ▼
Service (get_all_tasks)
    │
    ▼
Storage (_tasks.values())
    │
    ▼
list[Task]
```

**Flow**:
1. User invokes `todo list` command
2. `handle_list()` calls `get_all_tasks()`
3. `get_all_tasks()` returns `list(_tasks.values())`
4. Handler sorts by ID and formats output

## Data Transformations

### Sort Transformation

Input: Unsorted `list[Task]` from storage
Output: Sorted `list[Task]` by `task.id` ascending

```python
sorted_tasks = sorted(tasks, key=lambda t: t.id)
```

### Display Transformation

Each Task is formatted to display string:

```
[{id}] {title}
    Description: {description}
    Status: {status}
```

## No Schema Changes

This feature requires **zero changes** to:
- Task dataclass
- Storage structure
- Existing service functions

All data model requirements are satisfied by existing implementation.
