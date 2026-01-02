"""CLI entry point for Todo application."""

import argparse
import sys
from src.services.task_service import add_task, delete_task, update_task, get_all_tasks, toggle_task_status


def format_success_message(task) -> str:
    """Format success message for task creation."""
    return (
        f"Task created successfully!\n"
        f"  ID: {task.id}\n"
        f"  Title: {task.title}\n"
        f"  Description: {task.description}\n"
        f"  Status: {task.status}"
    )


def handle_add(args: argparse.Namespace) -> int:
    """Handle the add command."""
    task, error = add_task(args.title, args.description)

    if error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(format_success_message(task))
    return 0


def format_delete_success_message(task) -> str:
    """Format success message for task deletion."""
    return (
        f"Task deleted successfully!\n"
        f"  ID: {task.id}\n"
        f"  Title: {task.title}"
    )


def handle_delete(args: argparse.Namespace) -> int:
    """Handle the delete command."""
    task, error = delete_task(args.id)

    if error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(format_delete_success_message(task))
    return 0


def format_update_success_message(task) -> str:
    """Format success message for task update."""
    return (
        f"Task updated successfully!\n"
        f"  ID: {task.id}\n"
        f"  Title: {task.title}\n"
        f"  Description: {task.description}"
    )


def format_task(task) -> str:
    """Format a single task for display in list view."""
    return (
        f"[{task.id}] {task.title}\n"
        f"    Description: {task.description}\n"
        f"    Status: {task.status}"
    )


def format_task_list(tasks: list) -> str:
    """Format task list or empty state message."""
    if not tasks:
        return (
            "No tasks found.\n\n"
            "Use 'todo add --title \"...\" --description \"...\"' to create a task."
        )

    sorted_tasks = sorted(tasks, key=lambda t: t.id)
    header = f"Tasks ({len(sorted_tasks)} total):\n"
    task_blocks = "\n\n".join(format_task(t) for t in sorted_tasks)
    return header + "\n" + task_blocks


def handle_update(args: argparse.Namespace) -> int:
    """Handle the update command."""
    task, error = update_task(args.id, args.title, args.description)

    if error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(format_update_success_message(task))
    return 0


def handle_list() -> int:
    """Handle the list command."""
    tasks = get_all_tasks()
    print(format_task_list(tasks))
    return 0


def format_complete_success_message(task) -> str:
    """Format success message for task status toggle."""
    return (
        f"Task marked as {task.status}!\n"
        f"  ID: {task.id}\n"
        f"  Title: {task.title}\n"
        f"  Status: {task.status}"
    )


def handle_complete(args: argparse.Namespace) -> int:
    """Handle the complete command."""
    task, error = toggle_task_status(args.id)

    if error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(format_complete_success_message(task))
    return 0


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        prog="todo",
        description="Todo Application - Phase I In-Memory Console App",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument(
        "--title", "-t",
        required=True,
        help="Task title (required)",
    )
    add_parser.add_argument(
        "--description", "-d",
        required=True,
        help="Task description (required)",
    )
    add_parser.set_defaults(func=handle_add)

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task by ID")
    delete_parser.add_argument(
        "--id", "-i",
        type=int,
        required=True,
        help="Task ID to delete (positive integer)",
    )
    delete_parser.set_defaults(func=handle_delete)

    # Update command
    update_parser = subparsers.add_parser("update", help="Update an existing task")
    update_parser.add_argument(
        "--id", "-i",
        type=int,
        required=True,
        help="Task ID to update (positive integer)",
    )
    update_parser.add_argument(
        "--title", "-t",
        required=True,
        help="New task title (required)",
    )
    update_parser.add_argument(
        "--description", "-d",
        required=True,
        help="New task description (required)",
    )
    update_parser.set_defaults(func=handle_update)

    # List command (no arguments needed)
    subparsers.add_parser("list", help="List all tasks")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Toggle task completion status")
    complete_parser.add_argument(
        "--id", "-i",
        type=int,
        required=True,
        help="Task ID to toggle (positive integer)",
    )
    complete_parser.set_defaults(func=handle_complete)

    return parser


def main() -> int:
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return 0

    if args.command == "list":
        return handle_list()

    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
