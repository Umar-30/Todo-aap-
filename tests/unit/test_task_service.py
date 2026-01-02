"""Unit tests for task service."""

import pytest
from src.services.task_service import (
    add_task,
    delete_task,
    update_task,
    toggle_task_status,
    validate_title,
    validate_description,
    validate_task_id,
    clear_tasks,
    get_all_tasks,
)
from src.lib.id_generator import reset_id_generator


@pytest.fixture(autouse=True)
def reset_state():
    """Reset task storage and ID generator before each test."""
    clear_tasks()
    reset_id_generator()
    yield
    clear_tasks()
    reset_id_generator()


class TestAddTaskSuccess:
    """Tests for successful task addition (US1)."""

    def test_add_task_success(self):
        """Valid title and description creates task with unique ID."""
        task, error = add_task("Buy groceries", "Get milk, bread, and eggs")

        assert error is None
        assert task is not None
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Get milk, bread, and eggs"
        assert task.status == "incomplete"

    def test_add_task_sequential_ids(self):
        """Multiple adds generate sequential IDs."""
        task1, _ = add_task("Task 1", "Description 1")
        task2, _ = add_task("Task 2", "Description 2")
        task3, _ = add_task("Task 3", "Description 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3


class TestTitleValidation:
    """Tests for title validation (US2)."""

    def test_add_task_empty_title(self):
        """Empty title returns validation error."""
        task, error = add_task("", "Some description")

        assert task is None
        assert error == "Title is required and cannot be empty"

    def test_add_task_whitespace_title(self):
        """Whitespace-only title returns validation error."""
        task, error = add_task("   ", "Some description")

        assert task is None
        assert error == "Title is required and cannot be empty"

    def test_validate_title_empty(self):
        """validate_title returns False for empty string."""
        is_valid, error = validate_title("")

        assert is_valid is False
        assert error == "Title is required and cannot be empty"

    def test_validate_title_valid(self):
        """validate_title returns True for valid title."""
        is_valid, error = validate_title("My Task")

        assert is_valid is True
        assert error is None


class TestDescriptionValidation:
    """Tests for description validation (US3)."""

    def test_add_task_empty_description(self):
        """Empty description returns validation error."""
        task, error = add_task("My Task", "")

        assert task is None
        assert error == "Description is required and cannot be empty"

    def test_validate_description_empty(self):
        """validate_description returns False for empty string."""
        is_valid, error = validate_description("")

        assert is_valid is False
        assert error == "Description is required and cannot be empty"

    def test_validate_description_valid(self):
        """validate_description returns True for valid description."""
        is_valid, error = validate_description("Task details")

        assert is_valid is True
        assert error is None


class TestDeleteTaskSuccess:
    """Tests for successful task deletion (US1)."""

    def test_delete_task_success(self):
        """Deleting an existing task removes it from storage."""
        task, _ = add_task("Buy groceries", "Get milk and bread")

        deleted_task, error = delete_task(task.id)

        assert error is None
        assert deleted_task is not None
        assert deleted_task.id == task.id
        assert len(get_all_tasks()) == 0

    def test_delete_task_returns_deleted_task(self):
        """delete_task returns the deleted task for confirmation."""
        task, _ = add_task("Call mom", "Wish her happy birthday")

        deleted_task, error = delete_task(task.id)

        assert error is None
        assert deleted_task.title == "Call mom"
        assert deleted_task.description == "Wish her happy birthday"

    def test_delete_task_preserves_others(self):
        """Deleting one task preserves other tasks."""
        task1, _ = add_task("Task 1", "Description 1")
        task2, _ = add_task("Task 2", "Description 2")
        task3, _ = add_task("Task 3", "Description 3")

        delete_task(task2.id)

        remaining = get_all_tasks()
        assert len(remaining) == 2
        remaining_ids = [t.id for t in remaining]
        assert task1.id in remaining_ids
        assert task3.id in remaining_ids
        assert task2.id not in remaining_ids


class TestDeleteTaskNotFound:
    """Tests for delete task not found error (US2)."""

    def test_delete_task_not_found(self):
        """Deleting non-existent task returns not found error."""
        add_task("Existing Task", "Description")

        deleted_task, error = delete_task(99)

        assert deleted_task is None
        assert error == "Task with ID 99 not found"

    def test_delete_task_not_found_empty_store(self):
        """Deleting from empty store returns not found error."""
        deleted_task, error = delete_task(1)

        assert deleted_task is None
        assert error == "Task with ID 1 not found"


class TestValidateTaskId:
    """Tests for task ID validation (US3)."""

    def test_validate_task_id_zero(self):
        """validate_task_id returns False for ID of 0."""
        is_valid, error = validate_task_id(0)

        assert is_valid is False
        assert error == "Task ID must be a positive integer"

    def test_validate_task_id_negative(self):
        """validate_task_id returns False for negative ID."""
        is_valid, error = validate_task_id(-5)

        assert is_valid is False
        assert error == "Task ID must be a positive integer"

    def test_validate_task_id_valid(self):
        """validate_task_id returns True for valid positive integer."""
        is_valid, error = validate_task_id(1)

        assert is_valid is True
        assert error is None


class TestUpdateTaskSuccess:
    """Tests for successful task update (US1)."""

    def test_update_task_success(self):
        """Updating an existing task modifies title and description."""
        task, _ = add_task("Buy groceries", "Weekly shopping")

        updated_task, error = update_task(task.id, "Buy organic groceries", "Weekly organic shopping")

        assert error is None
        assert updated_task is not None
        assert updated_task.title == "Buy organic groceries"
        assert updated_task.description == "Weekly organic shopping"

    def test_update_task_preserves_id(self):
        """Updating task preserves the original ID."""
        task, _ = add_task("Original title", "Original description")
        original_id = task.id

        updated_task, error = update_task(original_id, "New title", "New description")

        assert error is None
        assert updated_task.id == original_id

    def test_update_task_preserves_status(self):
        """Updating task preserves the status field."""
        task, _ = add_task("Task", "Description")
        original_status = task.status

        updated_task, _ = update_task(task.id, "New title", "New description")

        assert updated_task.status == original_status


class TestUpdateTaskValidation:
    """Tests for update task validation errors (US2)."""

    def test_update_task_empty_title(self):
        """Updating with empty title returns validation error."""
        task, _ = add_task("Original", "Description")

        updated_task, error = update_task(task.id, "", "New description")

        assert updated_task is None
        assert error == "Title is required and cannot be empty"

    def test_update_task_empty_description(self):
        """Updating with empty description returns validation error."""
        task, _ = add_task("Original", "Description")

        updated_task, error = update_task(task.id, "New title", "")

        assert updated_task is None
        assert error == "Description is required and cannot be empty"

    def test_update_task_whitespace_title(self):
        """Updating with whitespace-only title returns validation error."""
        task, _ = add_task("Original", "Description")

        updated_task, error = update_task(task.id, "   ", "New description")

        assert updated_task is None
        assert error == "Title is required and cannot be empty"

    def test_update_task_whitespace_description(self):
        """Updating with whitespace-only description returns validation error."""
        task, _ = add_task("Original", "Description")

        updated_task, error = update_task(task.id, "New title", "   ")

        assert updated_task is None
        assert error == "Description is required and cannot be empty"


class TestUpdateTaskNotFound:
    """Tests for update task not found error (US3)."""

    def test_update_task_not_found(self):
        """Updating non-existent task returns not found error."""
        add_task("Existing Task", "Description")

        updated_task, error = update_task(999, "New title", "New description")

        assert updated_task is None
        assert error == "Task with ID 999 not found"

    def test_update_task_invalid_id_format(self):
        """Updating with invalid ID format returns validation error."""
        add_task("Existing Task", "Description")

        updated_task, error = update_task(0, "New title", "New description")

        assert updated_task is None
        assert error == "Task ID must be a positive integer"

    def test_update_task_negative_id(self):
        """Updating with negative ID returns validation error."""
        updated_task, error = update_task(-5, "New title", "New description")

        assert updated_task is None
        assert error == "Task ID must be a positive integer"


class TestToggleTaskStatusSuccess:
    """Tests for successful task status toggle (US1)."""

    def test_toggle_incomplete_to_complete(self):
        """Toggling an incomplete task changes status to complete."""
        task, _ = add_task("Test task", "Test description")

        # Verify initial status is incomplete
        assert task.status == "incomplete"

        # Toggle the status
        toggled_task, error = toggle_task_status(task.id)

        assert error is None
        assert toggled_task is not None
        assert toggled_task.id == task.id
        assert toggled_task.status == "complete"
        assert toggled_task.title == task.title
        assert toggled_task.description == task.description

    def test_toggle_complete_to_incomplete(self):
        """Toggling a complete task changes status back to incomplete."""
        task, _ = add_task("Test task", "Test description")

        # Verify initial status is incomplete
        assert task.status == "incomplete"

        # First toggle should make it complete
        completed_task, error = toggle_task_status(task.id)
        assert error is None
        assert completed_task.status == "complete"

        # Second toggle should make it incomplete again
        incomplete_task, error = toggle_task_status(task.id)
        assert error is None
        assert incomplete_task is not None
        assert incomplete_task.id == task.id
        assert incomplete_task.status == "incomplete"
        assert incomplete_task.title == task.title
        assert incomplete_task.description == task.description


class TestToggleTaskStatusErrors:
    """Tests for task status toggle error handling (US3)."""

    def test_toggle_not_found(self):
        """Toggling a non-existent task returns not found error."""
        task, error = toggle_task_status(999)

        assert task is None
        assert error == "Task with ID 999 not found"

    def test_toggle_invalid_id(self):
        """Toggling with invalid ID format returns validation error."""
        # Test with zero ID
        task, error = toggle_task_status(0)

        assert task is None
        assert error == "Task ID must be a positive integer"

        # Test with negative ID
        task, error = toggle_task_status(-5)

        assert task is None
        assert error == "Task ID must be a positive integer"
