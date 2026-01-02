# CLI Interface Contract: Update Task

**Feature**: 003-update-task
**Date**: 2026-01-02
**Status**: Draft

## Command: update

### Synopsis

```
update
```

Launches interactive prompts to update an existing task's title and description.

### Interactive Flow

```
1. User enters "update" at command prompt
2. System prompts: "Enter Task ID: "
3. User enters task ID (integer)
4. System prompts: "Enter new title: "
5. User enters new title (string)
6. System prompts: "Enter new description: "
7. User enters new description (string)
8. System displays result
```

### Input Specification

| Prompt | Input | Type | Validation |
|--------|-------|------|------------|
| "Enter Task ID: " | Task ID | int | Positive integer, must exist |
| "Enter new title: " | Title | str | Non-empty, non-whitespace |
| "Enter new description: " | Description | str | Non-empty, non-whitespace |

### Output Specification

#### Success Response

```
Task updated successfully!
ID: {id}
Title: {new_title}
Description: {new_description}
```

#### Error Responses

| Condition | Message |
|-----------|---------|
| Invalid ID format | "Error: Task ID must be a positive integer" |
| Task not found | "Error: Task with ID {id} not found" |
| Empty title | "Error: Title is required and cannot be empty" |
| Empty description | "Error: Description is required and cannot be empty" |

### Examples

#### Successful Update

```
> update
Enter Task ID: 1
Enter new title: Buy organic groceries
Enter new description: Weekly organic shopping at farmer's market

Task updated successfully!
ID: 1
Title: Buy organic groceries
Description: Weekly organic shopping at farmer's market
```

#### Task Not Found

```
> update
Enter Task ID: 999

Error: Task with ID 999 not found
```

#### Invalid ID

```
> update
Enter Task ID: abc

Error: Task ID must be a positive integer
```

#### Empty Title

```
> update
Enter Task ID: 1
Enter new title:

Error: Title is required and cannot be empty
```

#### Empty Description

```
> update
Enter Task ID: 1
Enter new title: Buy groceries
Enter new description:

Error: Description is required and cannot be empty
```

### Integration with Existing Commands

The update command joins the existing command menu:

```
Available commands:
  add     - Add a new task
  update  - Update an existing task
  delete  - Delete a task
  list    - List all tasks
  exit    - Exit the application
```

### Service Layer Contract

```python
def update_task(task_id: int, title: str, description: str) -> tuple[Task | None, str | None]:
    """Update an existing task's title and description.

    Args:
        task_id: The ID of the task to update (must exist).
        title: The new title (non-empty).
        description: The new description (non-empty).

    Returns:
        Tuple of (updated Task, None) on success.
        Tuple of (None, error_message) on failure.

    Errors:
        - "Task ID must be a positive integer" if task_id < 1
        - "Task with ID {id} not found" if task doesn't exist
        - "Title is required and cannot be empty" if title invalid
        - "Description is required and cannot be empty" if description invalid
    """
```

### Acceptance Criteria Mapping

| Spec Requirement | CLI Behavior |
|------------------|--------------|
| FR-001: Accept task ID, title, description | Interactive prompts collect all three |
| FR-002: Validate task ID exists | Check before prompting for new values |
| FR-003: Validate title not empty | Error immediately if empty/whitespace |
| FR-004: Validate description not empty | Error immediately if empty/whitespace |
| FR-005: Modify only title and description | Other fields unchanged |
| FR-006: Display confirmation | Show updated task details |
| FR-007: Error for non-existent task | "Task with ID {id} not found" |
| FR-008: Error for invalid title | "Title is required..." |
| FR-009: Error for invalid description | "Description is required..." |
