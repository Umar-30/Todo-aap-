"""Integration tests for update task feature."""

import pytest
from src.services.task_service import add_task, update_task, get_all_tasks, clear_tasks
from src.lib.id_generator import reset_id_generator


@pytest.fixture(autouse=True)
def reset_state():
    """Reset task storage and ID generator before each test."""
    clear_tasks()
    reset_id_generator()
    yield
    clear_tasks()
    reset_id_generator()


class TestUpdateTaskIntegration:
    """Integration tests for the update task workflow."""

    def test_update_complete_workflow(self):
        """Test complete update workflow: create, update, verify."""
        # Create a task
        task, _ = add_task("Buy groceries", "Weekly shopping")
        original_id = task.id

        # Update the task
        updated_task, error = update_task(
            original_id,
            "Buy organic groceries",
            "Weekly organic shopping at farmer's market"
        )

        # Verify update succeeded
        assert error is None
        assert updated_task.id == original_id
        assert updated_task.title == "Buy organic groceries"
        assert updated_task.description == "Weekly organic shopping at farmer's market"

        # Verify task is in storage with new values
        all_tasks = get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].title == "Buy organic groceries"

    def test_update_preserves_task_id(self):
        """Updating task should preserve its ID."""
        task, _ = add_task("Original", "Original desc")
        original_id = task.id

        updated_task, _ = update_task(original_id, "New", "New desc")

        assert updated_task.id == original_id

    def test_update_does_not_affect_other_tasks(self):
        """Updating one task should not affect others."""
        task1, _ = add_task("Task 1", "Desc 1")
        task2, _ = add_task("Task 2", "Desc 2")
        task3, _ = add_task("Task 3", "Desc 3")

        # Update task 2
        update_task(task2.id, "Updated Task 2", "Updated Desc 2")

        # Verify other tasks are unchanged
        tasks = get_all_tasks()
        task1_updated = next(t for t in tasks if t.id == task1.id)
        task3_updated = next(t for t in tasks if t.id == task3.id)

        assert task1_updated.title == "Task 1"
        assert task1_updated.description == "Desc 1"
        assert task3_updated.title == "Task 3"
        assert task3_updated.description == "Desc 3"

    def test_update_after_delete_different_task(self):
        """Updating a task after deleting a different task works correctly."""
        from src.services.task_service import delete_task

        task1, _ = add_task("Task 1", "Desc 1")
        task2, _ = add_task("Task 2", "Desc 2")

        # Delete task 1
        delete_task(task1.id)

        # Update task 2 should still work
        updated_task, error = update_task(task2.id, "Updated Task 2", "Updated Desc 2")

        assert error is None
        assert updated_task.id == task2.id
        assert updated_task.title == "Updated Task 2"

    def test_multiple_updates_same_task(self):
        """A task can be updated multiple times."""
        task, _ = add_task("Original", "Original desc")

        # First update
        update_task(task.id, "First update", "First update desc")

        # Second update
        updated_task, error = update_task(task.id, "Second update", "Second update desc")

        assert error is None
        assert updated_task.title == "Second update"
        assert updated_task.description == "Second update desc"

    def test_update_with_same_values(self):
        """Updating with same values is allowed (no-change update)."""
        task, _ = add_task("Same title", "Same description")

        updated_task, error = update_task(task.id, "Same title", "Same description")

        assert error is None
        assert updated_task.title == "Same title"
        assert updated_task.description == "Same description"
