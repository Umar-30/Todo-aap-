# Tasks: Update Task

**Input**: Design documents from `/specs/003-update-task/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as constitution principle IV requires test-driven verification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md)

---

## Phase 1: Setup

**Purpose**: No new setup required - extending existing project structure

> **NOTE**: Project structure already exists from 001-add-task. No setup tasks needed.

**Checkpoint**: Setup complete - project structure already in place.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core service function that all user stories depend on

**⚠️ CRITICAL**: The update_task function must be complete before CLI integration

- [x] T001 Implement update_task function in src/services/task_service.py

**Checkpoint**: Foundation ready - update_task function available for CLI and tests.

---

## Phase 3: User Story 1 - Update Task Details (Priority: P1) 🎯 MVP

**Goal**: Allow users to update an existing task's title and description with confirmation feedback

**Independent Test**: Create a task, update its title and description, verify changes persist and confirmation is displayed

### Tests for User Story 1

- [x] T002 [P] [US1] Unit test for successful update in tests/unit/test_task_service.py
- [x] T003 [P] [US1] Unit test for ID preservation after update in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T004 [US1] Add format_update_success_message helper in src/cli/main.py
- [x] T005 [US1] Implement handle_update function in src/cli/main.py
- [x] T006 [US1] Add update subparser to create_parser in src/cli/main.py
- [x] T007 [US1] Add update_task import to src/cli/main.py

**Checkpoint**: User Story 1 complete - users can update tasks with valid input and see confirmation.

---

## Phase 4: User Story 2 - Validation Error Handling (Priority: P2)

**Goal**: Display clear error messages when title or description validation fails

**Independent Test**: Attempt update with empty title or description, verify appropriate error messages

### Tests for User Story 2

- [x] T008 [P] [US2] Unit test for empty title rejection in tests/unit/test_task_service.py
- [x] T009 [P] [US2] Unit test for empty description rejection in tests/unit/test_task_service.py
- [x] T010 [P] [US2] Unit test for whitespace-only title rejection in tests/unit/test_task_service.py
- [x] T011 [P] [US2] Unit test for whitespace-only description rejection in tests/unit/test_task_service.py

### Implementation for User Story 2

> **NOTE**: Validation is already handled by existing validate_title() and validate_description() functions called in T001. CLI error display is handled in T005. This phase validates the existing behavior.

- [x] T012 [US2] Verify error messages match spec in src/cli/main.py handle_update function

**Checkpoint**: User Story 2 complete - validation errors display user-friendly messages.

---

## Phase 5: User Story 3 - Invalid Task ID Handling (Priority: P2)

**Goal**: Display clear error message when task ID doesn't exist

**Independent Test**: Attempt update with non-existent task ID, verify error message

### Tests for User Story 3

- [x] T013 [P] [US3] Unit test for non-existent task ID in tests/unit/test_task_service.py
- [x] T014 [P] [US3] Unit test for invalid task ID format in tests/unit/test_task_service.py

### Implementation for User Story 3

> **NOTE**: Task existence validation is handled by update_task in T001. CLI error display is handled in T005.

- [x] T015 [US3] Verify task not found error message matches spec in src/cli/main.py

**Checkpoint**: User Story 3 complete - invalid task ID errors display clearly.

---

## Phase 6: Integration Tests

**Purpose**: End-to-end validation of update functionality

- [x] T016 [P] Create integration test file tests/integration/test_update_task.py
- [x] T017 [P] Integration test for complete update workflow in tests/integration/test_update_task.py
- [x] T018 [P] Integration test for update not affecting other tasks in tests/integration/test_update_task.py

**Checkpoint**: All integration tests pass.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and cleanup

- [x] T019 Run all tests with pytest to verify no regressions
- [x] T020 Verify CLI help text includes update command
- [x] T021 Run quickstart.md validation checklist

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No tasks needed - structure exists
- **Foundational (Phase 2)**: T001 BLOCKS all other phases
- **User Story 1 (Phase 3)**: Depends on T001 completion
- **User Story 2 (Phase 4)**: Can run in parallel with US1 (tests validate existing behavior)
- **User Story 3 (Phase 5)**: Can run in parallel with US1 (tests validate existing behavior)
- **Integration (Phase 6)**: Depends on all user stories being complete
- **Polish (Phase 7)**: Depends on integration tests passing

### User Story Dependencies

- **User Story 1 (P1)**: Depends on T001 (update_task function)
- **User Story 2 (P2)**: No dependency on US1 - validates existing validation functions
- **User Story 3 (P2)**: No dependency on US1 - validates existing validation functions

### Within Each User Story

- Tests written FIRST (T002-T003, T008-T011, T013-T014)
- Implementation follows (T004-T007, T012, T015)
- Story complete before integration phase

### Parallel Opportunities

- T002, T003 can run in parallel (different test functions)
- T008, T009, T010, T011 can run in parallel (different test functions)
- T013, T014 can run in parallel (different test functions)
- T016, T017, T018 can run in parallel (different test functions)
- US2 and US3 can run in parallel with US1 after T001 completes

---

## Parallel Example: User Story 1 Tests

```bash
# Launch all tests for User Story 1 together:
Task: "T002 [P] [US1] Unit test for successful update in tests/unit/test_task_service.py"
Task: "T003 [P] [US1] Unit test for ID preservation after update in tests/unit/test_task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete T001: Foundational update_task function
2. Complete T002-T003: Write failing tests
3. Complete T004-T007: Implement CLI integration
4. **STOP and VALIDATE**: Run tests, verify task update works
5. Deploy/demo if ready

### Incremental Delivery

1. T001 → Foundation ready
2. T002-T007 → User Story 1 complete (MVP!) → Test independently
3. T008-T012 → User Story 2 complete → Test independently
4. T013-T015 → User Story 3 complete → Test independently
5. T016-T018 → Integration tests pass
6. T019-T021 → Polish complete

### Task Summary

| Phase | Task Count | Parallel Tasks |
|-------|------------|----------------|
| Setup | 0 | - |
| Foundational | 1 | 0 |
| User Story 1 | 6 | 2 |
| User Story 2 | 5 | 4 |
| User Story 3 | 3 | 2 |
| Integration | 3 | 3 |
| Polish | 3 | 0 |
| **Total** | **21** | **11** |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story is independently testable
- Reuses existing validation functions (validate_title, validate_description, validate_task_id)
- Follows established patterns from add-task and delete-task implementations
- Commit after each task or logical group
