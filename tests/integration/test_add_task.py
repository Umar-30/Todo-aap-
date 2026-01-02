"""Integration tests for add task CLI command."""

import subprocess
import sys
import pytest


class TestCLIAddSuccess:
    """Integration tests for successful task addition (US1)."""

    def test_cli_add_success(self):
        """CLI add command with valid args prints success message."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli.main", "add", "-t", "Buy groceries", "-d", "Get milk and bread"],
            capture_output=True,
            text=True,
            cwd=".",
        )

        assert result.returncode == 0
        assert "Task created successfully!" in result.stdout
        assert "ID: 1" in result.stdout
        assert "Buy groceries" in result.stdout
        assert "Get milk and bread" in result.stdout
        assert "incomplete" in result.stdout


class TestCLIAddInvalidTitle:
    """Integration tests for title validation errors (US2)."""

    def test_cli_add_invalid_title(self):
        """CLI add command with empty title prints error to stderr."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli.main", "add", "-t", "", "-d", "Some description"],
            capture_output=True,
            text=True,
            cwd=".",
        )

        assert result.returncode == 1
        assert "Error:" in result.stderr
        assert "Title is required" in result.stderr


class TestCLIAddInvalidDescription:
    """Integration tests for description validation errors (US3)."""

    def test_cli_add_invalid_description(self):
        """CLI add command with empty description prints error to stderr."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli.main", "add", "-t", "My Task", "-d", ""],
            capture_output=True,
            text=True,
            cwd=".",
        )

        assert result.returncode == 1
        assert "Error:" in result.stderr
        assert "Description is required" in result.stderr
