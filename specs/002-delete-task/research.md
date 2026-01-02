# Research: Delete Task Feature

**Feature**: 002-delete-task
**Date**: 2025-12-31
**Status**: Complete

## Research Questions

### 1. Delete Operation on Existing Task Store

**Decision**: Use dictionary `del` operation on the existing `_tasks` dict.

**Rationale**:
- O(1) deletion by key (task ID)
- Built-in Python dictionary operation, no external dependencies
- Consistent with existing task storage design from Add Task feature
- Returns removed value if needed for confirmation message

**Alternatives Considered**:
- Mark as deleted (soft delete): Rejected - adds complexity, not in Phase I scope
- Create new dict without item: Rejected - less efficient, unnecessary
- Use `pop()` instead of `del`: Selected - returns the deleted task for confirmation

**Implementation**:
```python
def delete_task(task_id: int) -> tuple[Task | None, str | None]:
    if task_id in _tasks:
        task = _tasks.pop(task_id)
        return task, None
    return None, f"Task with ID {task_id} not found"
```

### 2. ID Validation Strategy

**Decision**: Validate ID is a positive integer before lookup.

**Rationale**:
- Task IDs are defined as positive integers starting from 1 (from Add Task)
- CLI will handle type conversion (argparse int type)
- Service layer validates positive integer constraint
- Separate error messages for invalid format vs not found

**Alternatives Considered**:
- Let Python raise KeyError: Rejected - poor error messages
- Accept any integer: Rejected - negative IDs are invalid by design
- Accept string IDs: Rejected - IDs are integers per Add Task feature

**Implementation**:
```python
def validate_task_id(task_id: int) -> tuple[bool, str | None]:
    if not isinstance(task_id, int) or task_id < 1:
        return False, "Task ID must be a positive integer"
    return True, None
```

### 3. CLI Command Design

**Decision**: Add `delete` subcommand with `--id` argument.

**Rationale**:
- Consistent with `add` command pattern
- argparse handles type conversion to int
- Clear, explicit argument naming

**Alternatives Considered**:
- Positional argument: Could work, but named is more explicit
- Short flag `-i`: Use `-i` as short form of `--id`

**Implementation**:
```python
delete_parser = subparsers.add_parser("delete", help="Delete a task by ID")
delete_parser.add_argument(
    "--id", "-i",
    type=int,
    required=True,
    help="Task ID to delete (positive integer)",
)
```

### 4. Error Handling for Invalid Type from CLI

**Decision**: Let argparse handle non-integer input, validate positive in service.

**Rationale**:
- argparse with `type=int` automatically rejects non-numeric input
- Service validates positive integer constraint
- Two-level validation: CLI (type) + Service (business rules)

**Alternatives Considered**:
- Custom type function in argparse: More complex than needed
- Validate everything in service: argparse already does type conversion

**Implementation**:
- argparse: `type=int` catches "abc", floats, etc.
- Service: `validate_task_id()` catches 0, negative integers

## Resolved Clarifications

All technical decisions have been made based on:
1. Consistency with Add Task feature
2. Constitution constraints (Phase I, minimal dependencies)
3. Spec requirements (validation, error messages)
4. Python best practices

No outstanding clarifications remain.

## References

- Python dict.pop(): https://docs.python.org/3/library/stdtypes.html#dict.pop
- Python argparse type: https://docs.python.org/3/library/argparse.html#type
