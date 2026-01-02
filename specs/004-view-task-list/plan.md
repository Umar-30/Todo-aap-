# Implementation Plan: View Task List

**Branch**: `004-view-task-list` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/004-view-task-list/spec.md`

## Summary

Implement the View Task List feature for the Phase I in-memory Todo console application. This read-only feature allows users to view all their tasks in a formatted list, displaying ID, title, description, and status for each task. It handles the empty state gracefully and sorts tasks by ID for consistency. This builds upon the existing `get_all_tasks()` function in the task service.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only per constitution Principle V)
**Storage**: In-memory (dictionary per Phase I constitution)
**Testing**: pytest
**Target Platform**: Cross-platform console (Windows/Linux/macOS)
**Project Type**: Single project
**Performance Goals**: List display under 5 seconds (per SC-001)
**Constraints**: No external dependencies, no persistence, console-only interface
**Scale/Scope**: Display up to 100+ tasks without pagination (Phase I simplicity)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| I. Spec-Driven Development | PASS | spec.md created with user stories and acceptance scenarios |
| II. Phased Evolution | PASS | Implementing Phase I Basic Level feature (read operation) |
| III. Clean Code First | PENDING | Will follow existing patterns (PEP 8, type hints, single responsibility) |
| IV. Test-Driven Verification | PENDING | Will create tests for all user stories |
| V. Minimal Viable Implementation | PASS | Reusing existing get_all_tasks(), simple formatting |
| VI. In-Memory First | PASS | Using existing in-memory storage, read-only access |

**Gate Result**: PASS - All applicable gates satisfied or will be enforced during implementation.

## Project Structure

### Documentation (this feature)

```text
specs/004-view-task-list/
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
│   └── task_service.py  # get_all_tasks() exists - no changes needed
├── cli/
│   ├── __init__.py      # (exists)
│   └── main.py          # Add list command handler
└── lib/
    ├── __init__.py      # (exists)
    └── id_generator.py  # (exists - no changes needed)

tests/
├── __init__.py          # (exists)
├── unit/
│   ├── __init__.py
│   └── test_task_service.py  # Tests exist - no changes needed
└── integration/
    ├── __init__.py
    └── test_list_tasks.py    # New integration tests
```

**Structure Decision**: Extending existing single project structure. The list feature only requires CLI additions since the service layer already supports task retrieval.

## Complexity Tracking

> No violations - implementation follows minimal viable approach and reuses existing patterns.

| Aspect | Decision | Justification |
|--------|----------|---------------|
| Reuse get_all_tasks() | Use existing function | Already tested and working |
| Simple formatting | Console print with clear sections | Phase I simplicity |
| Sort by ID | Sort list before display | Consistent, predictable order |
| No pagination | Display all tasks | Phase I scope, in-memory data |

## Implementation Approach

### Key Insights from Research

1. **Existing Infrastructure**: `get_all_tasks()` already returns `list[Task]` - no service changes needed
2. **Task Entity**: Task dataclass has id, title, description, status fields
3. **CLI Pattern**: Existing commands use handle_* pattern with format_* helpers
4. **No Input Required**: List command takes no parameters (simplest CLI case)

### Implementation Strategy

1. Add `format_task_list()` helper to format multiple tasks
2. Add `format_task()` helper to format single task
3. Add `handle_list()` command handler
4. Add list subparser to create_parser (simplest - no arguments)
5. Add get_all_tasks import to CLI
6. Create integration tests for list functionality

### Output Format Design

**With Tasks**:
```
Tasks (3 total):

[1] Buy groceries
    Description: Get milk, bread, and eggs
    Status: incomplete

[2] Call mom
    Description: Wish her happy birthday
    Status: complete

[3] Finish report
    Description: Q4 sales analysis
    Status: incomplete
```

**Empty State**:
```
No tasks found.

Use 'todo add --title "..." --description "..."' to create a task.
```
