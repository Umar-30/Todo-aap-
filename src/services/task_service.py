"""Task service for managing todo items."""

from src.models.task import Task
from src.lib.id_generator import generate_id


# In-memory task storage
_tasks: dict[int, Task] = {}


def validate_title(title: str) -> tuple[bool, str | None]:
    """Validate that title is not empty or whitespace-only."""
    if not title or not title.strip():
        return False, "Title is required and cannot be empty"
    return True, None


def validate_description(description: str) -> tuple[bool, str | None]:
    """Validate that description is not empty or whitespace-only."""
    if not description or not description.strip():
        return False, "Description is required and cannot be empty"
    return True, None


def add_task(title: str, description: str) -> tuple[Task | None, str | None]:
    """Add a new task with title and description.

    Returns:
        Tuple of (Task, None) on success, or (None, error_message) on failure.
    """
    # Validate title
    is_valid, error = validate_title(title)
    if not is_valid:
        return None, error

    # Validate description
    is_valid, error = validate_description(description)
    if not is_valid:
        return None, error

    # Create and store task
    task_id = generate_id()
    task = Task(id=task_id, title=title, description=description)
    _tasks[task_id] = task

    return task, None


def get_all_tasks() -> list[Task]:
    """Return all tasks as a list."""
    return list(_tasks.values())


def clear_tasks() -> None:
    """Clear all tasks. Used for testing."""
    _tasks.clear()


def validate_task_id(task_id: int) -> tuple[bool, str | None]:
    """Validate that task ID is a positive integer.

    Returns:
        Tuple of (True, None) if valid, or (False, error_message) if invalid.
    """
    if not isinstance(task_id, int) or task_id < 1:
        return False, "Task ID must be a positive integer"
    return True, None


def delete_task(task_id: int) -> tuple[Task | None, str | None]:
    """Delete a task by its ID.

    Returns:
        Tuple of (Task, None) on success, or (None, error_message) on failure.
    """
    # Validate task ID first
    is_valid, error = validate_task_id(task_id)
    if not is_valid:
        return None, error

    if task_id in _tasks:
        task = _tasks.pop(task_id)
        return task, None
    return None, f"Task with ID {task_id} not found"


def update_task(task_id: int, title: str, description: str) -> tuple[Task | None, str | None]:
    """Update an existing task's title and description.

    Args:
        task_id: The ID of the task to update (must exist).
        title: The new title (non-empty).
        description: The new description (non-empty).

    Returns:
        Tuple of (updated Task, None) on success.
        Tuple of (None, error_message) on failure.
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


def toggle_task_status(task_id: int) -> tuple[Task | None, str | None]:
    """Toggle a task's status between incomplete and complete.

    Args:
        task_id: The ID of the task to toggle.

    Returns:
        Tuple of (updated Task, None) on success.
        Tuple of (None, error_message) on failure.
    """
    # Validate task ID
    is_valid, error = validate_task_id(task_id)
    if not is_valid:
        return None, error

    # Check task exists
    if task_id not in _tasks:
        return None, f"Task with ID {task_id} not found"

    # Toggle status
    task = _tasks[task_id]
    task.status = "complete" if task.status == "incomplete" else "incomplete"

    return task, None
