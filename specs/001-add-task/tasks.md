# Tasks: Add Task

**Input**: Design documents from `/specs/001-add-task/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Included per constitution Principle IV (Test-Driven Verification).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure: src/, src/models/, src/services/, src/cli/, src/lib/, tests/, tests/unit/, tests/integration/
- [x] T002 Initialize Python project with UV and create pyproject.toml
- [x] T003 [P] Create package __init__.py files in src/, src/models/, src/services/, src/cli/, src/lib/
- [x] T004 [P] Create package __init__.py files in tests/, tests/unit/, tests/integration/
- [x] T005 [P] Install pytest as development dependency via UV

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Task dataclass in src/models/task.py with id, title, description, status fields and type hints
- [x] T007 Create ID generator module in src/lib/id_generator.py with generate_id() function and _next_id counter
- [x] T008 [P] Create validation functions in src/services/task_service.py: validate_title() and validate_description()

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task with Valid Input (Priority: P1)

**Goal**: Allow users to add new tasks with title and description, receive confirmation with task ID

**Independent Test**: Run `python -m src.cli.main add -t "Test" -d "Description"` and verify task is created with ID 1

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T009 [P] [US1] Write unit test test_add_task_success in tests/unit/test_task_service.py
- [x] T010 [P] [US1] Write unit test test_add_task_sequential_ids in tests/unit/test_task_service.py
- [x] T011 [P] [US1] Write integration test test_cli_add_success in tests/integration/test_add_task.py

### Implementation for User Story 1

- [x] T012 [US1] Implement add_task(title, description) function in src/services/task_service.py with task storage dict
- [x] T013 [US1] Implement CLI add command with argparse in src/cli/main.py
- [x] T014 [US1] Implement success message formatting in src/cli/main.py matching contract format
- [x] T015 [US1] Verify all US1 tests pass by running pytest tests/unit/test_task_service.py tests/integration/test_add_task.py

**Checkpoint**: User Story 1 complete - can add tasks with valid input and see confirmation

---

## Phase 4: User Story 2 - Validation Error for Missing Title (Priority: P1)

**Goal**: Display clear error message when title is empty or whitespace-only

**Independent Test**: Run `python -m src.cli.main add -t "" -d "Desc"` and verify error message "Title is required and cannot be empty"

### Tests for User Story 2

- [x] T016 [P] [US2] Write unit test test_add_task_empty_title in tests/unit/test_task_service.py
- [x] T017 [P] [US2] Write unit test test_add_task_whitespace_title in tests/unit/test_task_service.py
- [x] T018 [P] [US2] Write integration test test_cli_add_invalid_title in tests/integration/test_add_task.py

### Implementation for User Story 2

- [x] T019 [US2] Integrate title validation into add_task flow in src/services/task_service.py
- [x] T020 [US2] Handle validation errors in CLI with proper stderr output and exit code 1 in src/cli/main.py
- [x] T021 [US2] Verify all US2 tests pass by running pytest -k "title"

**Checkpoint**: User Story 2 complete - invalid titles show appropriate error messages

---

## Phase 5: User Story 3 - Validation Error for Missing Description (Priority: P1)

**Goal**: Display clear error message when description is empty or whitespace-only

**Independent Test**: Run `python -m src.cli.main add -t "Task" -d ""` and verify error message "Description is required and cannot be empty"

### Tests for User Story 3

- [x] T022 [P] [US3] Write unit test test_add_task_empty_description in tests/unit/test_task_service.py
- [x] T023 [P] [US3] Write integration test test_cli_add_invalid_description in tests/integration/test_add_task.py

### Implementation for User Story 3

- [x] T024 [US3] Integrate description validation into add_task flow in src/services/task_service.py
- [x] T025 [US3] Verify all US3 tests pass by running pytest -k "description"

**Checkpoint**: User Story 3 complete - invalid descriptions show appropriate error messages

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T026 Run full test suite with pytest and verify all tests pass
- [x] T027 [P] Add docstrings to all public functions in src/
- [x] T028 Run quickstart.md validation checklist manually
- [x] T029 Verify CLI help text with python -m src.cli.main --help and python -m src.cli.main add --help

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - US2 and US3 extend US1's validation infrastructure
  - Can be done sequentially or in parallel
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Shares validation infrastructure with US1
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - Shares validation infrastructure with US1

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Foundation components (model, id_generator) before service
- Service before CLI
- Core implementation before error handling
- Story complete before moving to next

### Parallel Opportunities

- T003, T004, T005 can run in parallel (different files)
- T009, T010, T011 can run in parallel (test files)
- T016, T017, T018 can run in parallel (test files)
- T022, T023 can run in parallel (test files)
- T027 can run in parallel with T028, T029

---

## Parallel Example: Phase 1 Setup

```bash
# Launch all init tasks together:
Task T003: "Create package __init__.py files in src/"
Task T004: "Create package __init__.py files in tests/"
Task T005: "Install pytest as development dependency"
```

## Parallel Example: User Story 1 Tests

```bash
# Launch all US1 tests together:
Task T009: "Write unit test test_add_task_success"
Task T010: "Write unit test test_add_task_sequential_ids"
Task T011: "Write integration test test_cli_add_success"
```

---

## Implementation Strategy

### MVP First (All User Stories - All P1)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (core add functionality)
4. **VALIDATE**: Test US1 independently with manual CLI test
5. Complete Phase 4: User Story 2 (title validation)
6. Complete Phase 5: User Story 3 (description validation)
7. Complete Phase 6: Polish
8. **FINAL VALIDATION**: Run full test suite and quickstart checklist

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo basic add
3. Add User Story 2 → Test independently → Demo title validation
4. Add User Story 3 → Test independently → Demo description validation
5. Polish → Full feature complete

---

## Task Summary

| Phase | Task Count | Stories Covered |
|-------|------------|-----------------|
| Setup | 5 | - |
| Foundational | 3 | - |
| User Story 1 | 7 | US1 (Add Task) |
| User Story 2 | 6 | US2 (Title Validation) |
| User Story 3 | 4 | US3 (Description Validation) |
| Polish | 4 | - |
| **Total** | **29** | **3 stories** |

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- All user stories are P1 priority - all part of MVP
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
