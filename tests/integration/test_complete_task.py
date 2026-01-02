"""Integration tests for the complete task CLI command."""

import sys
import io
from contextlib import redirect_stdout, redirect_stderr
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


def test_cli_complete_success():
    """Test that the complete CLI command successfully toggles task status."""
    # Import here to avoid issues with argument parsing during test collection
    from src.cli.main import handle_complete
    import argparse

    # First, add a task to toggle
    task, _ = add_task("Test task", "Test description")

    # Create mock args for the complete command
    args = argparse.Namespace()
    args.id = task.id

    # Capture stdout
    stdout_buffer = io.StringIO()

    with redirect_stdout(stdout_buffer):
        result = handle_complete(args)

    output = stdout_buffer.getvalue()

    # Verify the command executed successfully
    assert result == 0
    assert f"Task marked as complete!" in output
    assert f"ID: {task.id}" in output
    assert f"Title: {task.title}" in output
    assert f"Status: complete" in output


def test_complete_shows_correct_message():
    """Test that the complete command shows the correct success message."""
    # Import here to avoid issues with argument parsing during test collection
    from src.cli.main import handle_complete
    import argparse

    # First, add a task to toggle
    task, _ = add_task("Test task", "Test description")

    # Create mock args for the complete command
    args = argparse.Namespace()
    args.id = task.id

    # Capture stdout
    stdout_buffer = io.StringIO()

    with redirect_stdout(stdout_buffer):
        result = handle_complete(args)

    output = stdout_buffer.getvalue()

    # Verify the exact format of the success message
    expected_lines = [
        f"Task marked as complete!",
        f"  ID: {task.id}",
        f"  Title: {task.title}",
        f"  Status: complete"
    ]

    for line in expected_lines:
        assert line in output

    # Verify the command executed successfully
    assert result == 0


def test_cli_complete_toggle_back():
    """Test that the complete CLI command can toggle a task back to incomplete."""
    # Import here to avoid issues with argument parsing during test collection
    from src.cli.main import handle_complete
    import argparse

    # First, add a task to toggle
    task, _ = add_task("Test task", "Test description")

    # First toggle: incomplete -> complete
    args = argparse.Namespace()
    args.id = task.id

    stdout_buffer = io.StringIO()
    with redirect_stdout(stdout_buffer):
        result1 = handle_complete(args)
    output1 = stdout_buffer.getvalue()

    assert result1 == 0
    assert f"Task marked as complete!" in output1

    # Second toggle: complete -> incomplete
    stdout_buffer = io.StringIO()
    with redirect_stdout(stdout_buffer):
        result2 = handle_complete(args)
    output2 = stdout_buffer.getvalue()

    assert result2 == 0
    assert f"Task marked as incomplete!" in output2
    assert f"Status: incomplete" in output2


def test_toggle_multiple_times():
    """Test that a task can be toggled multiple times."""
    # Import here to avoid issues with argument parsing during test collection
    from src.cli.main import handle_complete
    import argparse

    # First, add a task to toggle
    task, _ = add_task("Test task", "Test description")

    # Track the expected status after each toggle
    expected_statuses = ["complete", "incomplete", "complete", "incomplete", "complete"]

    args = argparse.Namespace()
    args.id = task.id

    for i, expected_status in enumerate(expected_statuses):
        stdout_buffer = io.StringIO()
        with redirect_stdout(stdout_buffer):
            result = handle_complete(args)
        output = stdout_buffer.getvalue()

        assert result == 0
        assert f"Task marked as {expected_status}!" in output
        assert f"Status: {expected_status}" in output


def test_cli_complete_not_found():
    """Test that the complete CLI command shows error for non-existent task."""
    # Import here to avoid issues with argument parsing during test collection
    from src.cli.main import handle_complete
    import argparse

    # Try to toggle a non-existent task
    args = argparse.Namespace()
    args.id = 999

    stdout_buffer = io.StringIO()
    stderr_buffer = io.StringIO()

    with redirect_stdout(stdout_buffer), redirect_stderr(stderr_buffer):
        result = handle_complete(args)

    stdout_output = stdout_buffer.getvalue()
    stderr_output = stderr_buffer.getvalue()

    # Should return error code
    assert result == 1
    # Should print error to stderr
    assert "Error: Task with ID 999 not found" in stderr_output
    # Should not print success message to stdout
    assert stdout_output.strip() == ""


def test_cli_complete_invalid_id():
    """Test that the complete CLI command shows error for invalid task ID."""
    # Import here to avoid issues with argument parsing during test collection
    from src.cli.main import handle_complete
    import argparse

    # Try to toggle with an invalid ID (zero)
    args = argparse.Namespace()
    args.id = 0

    stdout_buffer = io.StringIO()
    stderr_buffer = io.StringIO()

    with redirect_stdout(stdout_buffer), redirect_stderr(stderr_buffer):
        result = handle_complete(args)

    stdout_output = stdout_buffer.getvalue()
    stderr_output = stderr_buffer.getvalue()

    # Should return error code
    assert result == 1
    # Should print error to stderr
    assert "Error: Task ID must be a positive integer" in stderr_output
    # Should not print success message to stdout
    assert stdout_output.strip() == ""