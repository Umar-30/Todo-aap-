"""Integration tests for delete task CLI command."""

import subprocess
import sys

import pytest
from src.services.task_service import add_task, clear_tasks
from src.lib.id_generator import reset_id_generator


@pytest.fixture(autouse=True)
def reset_state():
    """Reset task storage and ID generator before each test."""
    clear_tasks()
    reset_id_generator()
    yield
    clear_tasks()
    reset_id_generator()


class TestCLIDeleteSuccess:
    """Integration tests for successful CLI delete command (US1)."""

    def test_cli_delete_success(self):
        """CLI delete command with valid ID prints success message."""
        # Add and delete in same subprocess to maintain state
        # Using a Python script to chain add then delete
        script = """
import sys
sys.path.insert(0, '.')
from src.services.task_service import add_task
from src.cli.main import main

# Add a task directly (bypassing CLI for setup)
add_task("Test Task", "Test Description")

# Now run CLI delete
sys.argv = ['todo', 'delete', '-i', '1']
exit_code = main()
sys.exit(exit_code)
"""
        result = subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            cwd="D:\\Hackathon Q4\\Todo  app",
        )

        assert result.returncode == 0, f"stderr: {result.stderr}"
        assert "Task deleted successfully!" in result.stdout
        assert "ID: 1" in result.stdout
        assert "Test Task" in result.stdout


class TestCLIDeleteNotFound:
    """Integration tests for CLI delete not found error (US2)."""

    def test_cli_delete_not_found(self):
        """CLI delete command with non-existent ID prints error to stderr."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli.main", "delete", "-i", "99"],
            capture_output=True,
            text=True,
        )

        assert result.returncode == 1
        assert "Error: Task with ID 99 not found" in result.stderr


class TestCLIDeleteInvalidId:
    """Integration tests for CLI delete invalid ID error (US3)."""

    def test_cli_delete_invalid_id_zero(self):
        """CLI delete command with ID of 0 prints validation error."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli.main", "delete", "-i", "0"],
            capture_output=True,
            text=True,
        )

        assert result.returncode == 1
        assert "Error: Task ID must be a positive integer" in result.stderr

    def test_cli_delete_invalid_id_negative(self):
        """CLI delete command with negative ID prints validation error."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli.main", "delete", "-i", "-5"],
            capture_output=True,
            text=True,
        )

        assert result.returncode == 1
        assert "Error: Task ID must be a positive integer" in result.stderr
