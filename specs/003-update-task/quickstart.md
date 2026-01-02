# Quickstart: Update Task Feature

**Feature**: 003-update-task
**Date**: 2026-01-02

## Overview

This guide helps you implement the Update Task feature in the Todo application. The feature allows users to modify an existing task's title and description.

## Prerequisites

- Python 3.13+ installed
- UV package manager installed
- Existing codebase with add-task and delete-task features implemented
- Understanding of the existing project structure

## Implementation Steps

### Step 1: Add update_task Function to Task Service

**File**: `src/services/task_service.py`

Add the following function after the existing `delete_task` function:

```python
def update_task(task_id: int, title: str, description: str) -> tuple[Task | None, str | None]:
    """Update an existing task's title and description.

    Returns:
        Tuple of (Task, None) on success, or (None, error_message) on failure.
    """
    # Validate task ID format
    is_valid, error = validate_task_id(task_id)
    if not is_valid:
        return None, error

    # Check task exists
    if task_id not in _tasks:
        return None, f"Task with ID {task_id} not found"

    # Validate new title
    is_valid, error = validate_title(title)
    if not is_valid:
        return None, error

    # Validate new description
    is_valid, error = validate_description(description)
    if not is_valid:
        return None, error

    # Update the task
    task = _tasks[task_id]
    task.title = title
    task.description = description

    return task, None
```

### Step 2: Add Update Command to CLI

**File**: `src/cli/main.py`

Add handler function:

```python
def handle_update() -> None:
    """Handle update task command."""
    try:
        task_id = int(input("Enter Task ID: "))
    except ValueError:
        print("Error: Task ID must be a positive integer")
        return

    title = input("Enter new title: ")
    description = input("Enter new description: ")

    task, error = update_task(task_id, title, description)

    if error:
        print(f"Error: {error}")
    else:
        print("\nTask updated successfully!")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description}")
```

Update command dispatcher:

```python
# In main loop, add "update" case
elif command == "update":
    handle_update()
```

Update help/menu text to include "update" command.

### Step 3: Add Unit Tests

**File**: `tests/unit/test_task_service.py`

```python
def test_update_task_success():
    """Test successful task update."""
    clear_tasks()
    task, _ = add_task("Original", "Original description")
    updated, error = update_task(task.id, "Updated", "Updated description")

    assert error is None
    assert updated.id == task.id
    assert updated.title == "Updated"
    assert updated.description == "Updated description"


def test_update_task_not_found():
    """Test updating non-existent task."""
    clear_tasks()
    task, error = update_task(999, "Title", "Description")

    assert task is None
    assert "not found" in error


def test_update_task_empty_title():
    """Test updating with empty title."""
    clear_tasks()
    task, _ = add_task("Original", "Description")
    updated, error = update_task(task.id, "", "New description")

    assert updated is None
    assert "Title" in error


def test_update_task_empty_description():
    """Test updating with empty description."""
    clear_tasks()
    task, _ = add_task("Original", "Description")
    updated, error = update_task(task.id, "New title", "")

    assert updated is None
    assert "Description" in error
```

### Step 4: Add Integration Tests

**File**: `tests/integration/test_update_task.py`

```python
"""Integration tests for update task feature."""

import pytest
from src.services.task_service import add_task, update_task, get_all_tasks, clear_tasks


class TestUpdateTaskIntegration:
    """Integration tests for the update task workflow."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_update_preserves_task_id(self):
        """Updating task should preserve its ID."""
        task, _ = add_task("Original", "Original desc")
        original_id = task.id

        updated, _ = update_task(original_id, "New", "New desc")

        assert updated.id == original_id

    def test_update_does_not_affect_other_tasks(self):
        """Updating one task should not affect others."""
        task1, _ = add_task("Task 1", "Desc 1")
        task2, _ = add_task("Task 2", "Desc 2")

        update_task(task1.id, "Updated 1", "Updated desc 1")

        tasks = get_all_tasks()
        task2_updated = next(t for t in tasks if t.id == task2.id)

        assert task2_updated.title == "Task 2"
        assert task2_updated.description == "Desc 2"
```

## Running Tests

```bash
# Run all tests
uv run pytest

# Run only update task tests
uv run pytest tests/ -k update

# Run with verbose output
uv run pytest tests/ -v
```

## Verification Checklist

- [ ] `update_task` function added to task_service.py
- [ ] Import statement added to CLI main.py
- [ ] Update command handler implemented
- [ ] Menu/help text updated to show "update" command
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Common Issues

### Issue: Task not found after adding

**Cause**: Tasks cleared between operations (in-memory storage resets)
**Solution**: This is expected Phase I behavior. Tasks persist only during session.

### Issue: ValueError on task ID input

**Cause**: Non-numeric input provided
**Solution**: CLI catches this and shows appropriate error message.

## Next Steps

After implementing this feature:
1. Run full test suite to verify no regressions
2. Update main README if needed
3. Consider implementing "view single task" feature (optional)
