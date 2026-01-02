# Implementation Plan: Update Task

**Branch**: `003-update-task` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/003-update-task/spec.md`

## Summary

Implement the Update Task feature for the Phase I in-memory Todo console application. This feature allows users to modify an existing task's title and description by providing the task ID. It validates input (task existence, non-empty values), updates the task in memory, and provides confirmation or error feedback. This builds upon the existing add-task and delete-task implementations, reusing validation patterns already established.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only per constitution Principle V)
**Storage**: In-memory (dictionary per Phase I constitution)
**Testing**: pytest
**Target Platform**: Cross-platform console (Windows/Linux/macOS)
**Project Type**: Single project
**Performance Goals**: Task update under 30 seconds (per SC-001)
**Constraints**: No external dependencies, no persistence, console-only interface
**Scale/Scope**: Consistent with existing task management (100+ tasks supported)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| I. Spec-Driven Development | PASS | spec.md created with user stories and acceptance scenarios |
| II. Phased Evolution | PASS | Implementing Phase I Basic Level feature (CRUD operation) |
| III. Clean Code First | PENDING | Will follow existing patterns (PEP 8, type hints, single responsibility) |
| IV. Test-Driven Verification | PENDING | Will create tests for all user stories |
| V. Minimal Viable Implementation | PASS | Reusing existing validation functions, no new dependencies |
| VI. In-Memory First | PASS | Using existing in-memory storage, no persistence changes |

**Gate Result**: PASS - All applicable gates satisfied or will be enforced during implementation.

## Project Structure

### Documentation (this feature)

```text
specs/003-update-task/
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
│   └── task_service.py  # Add update_task function
├── cli/
│   ├── __init__.py      # (exists)
│   └── main.py          # Add update command handler
└── lib/
    ├── __init__.py      # (exists)
    └── id_generator.py  # (exists - no changes needed)

tests/
├── __init__.py          # (exists)
├── unit/
│   ├── __init__.py
│   └── test_task_service.py  # Add update_task tests
└── integration/
    ├── __init__.py
    └── test_update_task.py   # New integration tests
```

**Structure Decision**: Extending existing single project structure. The update feature fits naturally into the established patterns from add-task and delete-task implementations.

## Complexity Tracking

> No violations - implementation follows minimal viable approach and reuses existing patterns.

| Aspect | Decision | Justification |
|--------|----------|---------------|
| Reuse validation | Use existing validate_title/validate_description | Functions already tested and proven |
| Reuse validate_task_id | Use existing function from delete-task | Consistent validation behavior |
| No new dependencies | Standard library only | Constitution Principle V |
| Simple return pattern | (Task, None) or (None, error) | Consistent with add_task/delete_task |

## Implementation Approach

### Key Insights from Research

1. **Existing Infrastructure**: The codebase already has all validation functions needed (validate_title, validate_description, validate_task_id)
2. **Storage Pattern**: Tasks stored in `_tasks: dict[int, Task]` - update is a simple dict lookup and attribute modification
3. **Return Pattern**: All service functions return `tuple[Task | None, str | None]` for consistent error handling
4. **Dataclass Mutability**: Task dataclass fields are mutable, allowing direct attribute updates

### Implementation Strategy

1. Add `update_task(task_id: int, title: str, description: str)` to task_service.py
2. Add `get_task(task_id: int)` helper for retrieving single task (useful for update confirmation)
3. Add CLI command handler for update in main.py
4. Create unit tests for update_task function
5. Create integration tests for end-to-end update flow

### Error Handling Matrix

| Scenario | Validation | Error Message |
|----------|------------|---------------|
| Task ID not found | Check _tasks dict | "Task with ID {id} not found" |
| Empty title | validate_title() | "Title is required and cannot be empty" |
| Empty description | validate_description() | "Description is required and cannot be empty" |
| Invalid ID format | validate_task_id() | "Task ID must be a positive integer" |
