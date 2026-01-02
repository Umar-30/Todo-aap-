# Implementation Plan: Mark Task as Complete

**Branch**: `005-mark-complete` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/005-mark-complete/spec.md`

## Summary

Implement a toggle function that changes a task's status between "incomplete" and "complete". This is a simple state mutation operation that reuses existing validation patterns and follows the established CLI command structure. The feature adds a new `toggle_task_status()` service function and a corresponding CLI command.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only per constitution Principle V)
**Storage**: In-memory (dictionary per Phase I constitution)
**Testing**: pytest
**Target Platform**: Cross-platform console (Windows/Linux/macOS)
**Project Type**: Single project
**Performance Goals**: Toggle operation under 2 seconds (per SC-001)
**Constraints**: No external dependencies, no persistence, console-only interface
**Scale/Scope**: Single task toggle at a time

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| I. Spec-Driven Development | PASS | spec.md created with user stories and acceptance scenarios |
| II. Phased Evolution | PASS | Implementing Phase I Basic Level feature (status toggle) |
| III. Clean Code First | PENDING | Will follow existing patterns (PEP 8, type hints, single responsibility) |
| IV. Test-Driven Verification | PENDING | Will create tests for all user stories |
| V. Minimal Viable Implementation | PASS | Reusing existing validate_task_id, simple toggle logic |
| VI. In-Memory First | PASS | Using existing in-memory storage, modifying task in place |

**Gate Result**: PASS - All applicable gates satisfied or will be enforced during implementation.

## Project Structure

### Documentation (this feature)

```text
specs/005-mark-complete/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI interface contract)
│   └── cli-interface.md
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker (exists)
├── models/
│   ├── __init__.py      # (exists)
│   └── task.py          # Task dataclass (exists - no changes needed)
├── services/
│   ├── __init__.py      # (exists)
│   └── task_service.py  # Add toggle_task_status() function
├── cli/
│   ├── __init__.py      # (exists)
│   └── main.py          # Add complete command handler
└── lib/
    ├── __init__.py      # (exists)
    └── id_generator.py  # (exists - no changes needed)

tests/
├── __init__.py          # (exists)
├── unit/
│   ├── __init__.py
│   └── test_task_service.py  # Add toggle tests
└── integration/
    ├── __init__.py
    └── test_complete_task.py # New integration tests
```

**Structure Decision**: Extending existing single project structure. The toggle feature requires both service layer changes (new function) and CLI additions.

## Complexity Tracking

> No violations - implementation follows minimal viable approach and reuses existing patterns.

| Aspect | Decision | Justification |
|--------|----------|---------------|
| Reuse validate_task_id() | Use existing function | Already tested and working |
| Simple toggle logic | Inline if/else | No complex state machine needed |
| Same return pattern | tuple[Task, error] | Consistent with existing functions |

## Implementation Approach

### Key Insights from Existing Code

1. **Existing Validation**: `validate_task_id()` already validates positive integers
2. **Task Access Pattern**: `_tasks[task_id]` for direct access after validation
3. **Return Pattern**: `tuple[Task | None, str | None]` for success/error
4. **CLI Pattern**: `handle_*()` functions with `format_*_success_message()` helpers

### Implementation Strategy

1. Add `toggle_task_status()` function to task_service.py
2. Add `format_complete_success_message()` helper to CLI
3. Add `handle_complete()` command handler
4. Add complete subparser with --id argument
5. Create unit tests for toggle function
6. Create integration tests for CLI command

### Toggle Logic

```python
def toggle_task_status(task_id: int) -> tuple[Task | None, str | None]:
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
```

### Output Format Design

**Success (marking complete)**:
```
Task marked as complete!
  ID: 1
  Title: Buy groceries
  Status: complete
```

**Success (marking incomplete)**:
```
Task marked as incomplete!
  ID: 1
  Title: Buy groceries
  Status: incomplete
```

**Error (not found)**:
```
Error: Task with ID 999 not found
```

**Error (invalid ID)**:
```
Error: Task ID must be a positive integer
```
