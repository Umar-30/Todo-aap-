"""Integration tests for the list tasks feature."""

import sys
from io import StringIO

from src.cli.main import main
from src.services.task_service import add_task, clear_tasks


class TestListSingleTask:
    """Test listing a single task."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def teardown_method(self):
        """Clear tasks after each test."""
        clear_tasks()

    def test_list_single_task(self, monkeypatch, capsys):
        """Test listing when one task exists."""
        # Given: One task exists
        add_task("Buy groceries", "Get milk and bread")

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: Task is displayed with correct details
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "Buy groceries" in captured.out
        assert "Get milk and bread" in captured.out
        assert "incomplete" in captured.out


class TestListMultipleTasks:
    """Test listing multiple tasks with sorting."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def teardown_method(self):
        """Clear tasks after each test."""
        clear_tasks()

    def test_list_multiple_tasks_sorted_by_id(self, monkeypatch, capsys):
        """Test that multiple tasks are displayed sorted by ID ascending."""
        # Given: Multiple tasks exist
        add_task("Task One", "First task")
        add_task("Task Two", "Second task")
        add_task("Task Three", "Third task")

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: Tasks are displayed in ID order
        captured = capsys.readouterr()
        assert exit_code == 0

        # Verify all tasks appear
        assert "Task One" in captured.out
        assert "Task Two" in captured.out
        assert "Task Three" in captured.out

        # Verify order (Task One should appear before Task Two, etc.)
        pos_one = captured.out.find("Task One")
        pos_two = captured.out.find("Task Two")
        pos_three = captured.out.find("Task Three")
        assert pos_one < pos_two < pos_three


class TestListShowsAllFields:
    """Test that all task fields are displayed."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def teardown_method(self):
        """Clear tasks after each test."""
        clear_tasks()

    def test_list_shows_all_fields(self, monkeypatch, capsys):
        """Test that ID, title, description, and status are all displayed."""
        # Given: A task exists
        task, _ = add_task("Complete report", "Finish the Q4 analysis")

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: All fields are visible
        captured = capsys.readouterr()
        assert exit_code == 0
        assert f"[{task.id}]" in captured.out  # ID in brackets
        assert "Complete report" in captured.out  # Title
        assert "Finish the Q4 analysis" in captured.out  # Description
        assert "incomplete" in captured.out  # Status


class TestListShowsCorrectCount:
    """Test that the task count is displayed correctly."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def teardown_method(self):
        """Clear tasks after each test."""
        clear_tasks()

    def test_list_shows_correct_count(self, monkeypatch, capsys):
        """Test that the header shows the correct total count."""
        # Given: Three tasks exist
        add_task("Task 1", "Description 1")
        add_task("Task 2", "Description 2")
        add_task("Task 3", "Description 3")

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: Header shows correct count
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "Tasks (3 total):" in captured.out


class TestListEmptyState:
    """Test empty task list handling."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def teardown_method(self):
        """Clear tasks after each test."""
        clear_tasks()

    def test_list_empty_shows_message(self, monkeypatch, capsys):
        """Test that empty state shows a user-friendly message."""
        # Given: No tasks exist
        # (tasks already cleared in setup)

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: Empty state message is displayed
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "No tasks found." in captured.out

    def test_list_empty_shows_add_hint(self, monkeypatch, capsys):
        """Test that empty state shows hint about how to add tasks."""
        # Given: No tasks exist
        # (tasks already cleared in setup)

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: Hint about adding tasks is displayed
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "todo add" in captured.out
        assert "--title" in captured.out
        assert "--description" in captured.out


class TestListStatusVisibility:
    """Test status visibility in task list."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def teardown_method(self):
        """Clear tasks after each test."""
        clear_tasks()

    def test_list_shows_incomplete_status(self, monkeypatch, capsys):
        """Test that incomplete tasks show 'incomplete' status."""
        # Given: A task with incomplete status exists
        add_task("Pending task", "This is not done yet")

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: Status shows as incomplete
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "Status: incomplete" in captured.out

    def test_list_shows_complete_status(self, monkeypatch, capsys):
        """Test that complete tasks show 'complete' status."""
        # Given: A task exists and is marked as complete
        from src.services.task_service import _tasks
        task, _ = add_task("Finished task", "This is done")
        task.status = "complete"

        # When: User runs the list command
        monkeypatch.setattr(sys, "argv", ["todo", "list"])
        exit_code = main()

        # Then: Status shows as complete
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "Status: complete" in captured.out
