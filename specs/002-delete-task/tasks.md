# Tasks: Delete Task

**Input**: Design documents from `/specs/002-delete-task/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: TDD approach - tests written first, must fail before implementation (per Constitution Principle IV)

**Organization**: Tasks grouped by user story for independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md)

---

## Phase 1: Setup

**Purpose**: Verify existing infrastructure and prepare for delete feature

- [x] T001 Verify existing project structure and dependencies are intact
- [x] T002 Verify existing Add Task tests pass with `pytest tests/ -v`
- [x] T003 Create integration test file `tests/integration/test_delete_task.py` with empty test class

---

## Phase 2: Foundational

**Purpose**: Core service layer extension that all user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Add `validate_task_id()` function signature to `src/services/task_service.py`
- [x] T005 Add `delete_task()` function signature to `src/services/task_service.py`

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Delete Existing Task (Priority: P1) 🎯 MVP

**Goal**: Users can delete a task by its ID with confirmation message

**Independent Test**: Add a task, delete it by ID, verify removal and confirmation displayed

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T006 [P] [US1] Unit test `test_delete_task_success` in `tests/unit/test_task_service.py`
- [x] T007 [P] [US1] Unit test `test_delete_task_returns_deleted_task` in `tests/unit/test_task_service.py`
- [x] T008 [P] [US1] Unit test `test_delete_task_preserves_others` in `tests/unit/test_task_service.py`
- [x] T009 [P] [US1] Integration test `test_cli_delete_success` in `tests/integration/test_delete_task.py`

### Implementation for User Story 1

- [x] T010 [US1] Implement `delete_task()` logic in `src/services/task_service.py` using `_tasks.pop(task_id)`
- [x] T011 [US1] Add `handle_delete()` function in `src/cli/main.py`
- [x] T012 [US1] Add `delete` subparser to `create_parser()` in `src/cli/main.py` with `--id/-i` argument
- [x] T013 [US1] Add `format_delete_success_message()` function in `src/cli/main.py`
- [x] T014 [US1] Verify US1 tests pass with `pytest tests/ -k "delete" -v`

**Checkpoint**: User Story 1 complete - users can delete existing tasks

---

## Phase 4: User Story 2 - Error for Non-Existent Task ID (Priority: P1)

**Goal**: Clear error feedback when deleting a task that doesn't exist

**Independent Test**: Attempt to delete non-existent task ID, verify error message displayed

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T015 [P] [US2] Unit test `test_delete_task_not_found` in `tests/unit/test_task_service.py`
- [x] T016 [P] [US2] Unit test `test_delete_task_not_found_empty_store` in `tests/unit/test_task_service.py`
- [x] T017 [P] [US2] Integration test `test_cli_delete_not_found` in `tests/integration/test_delete_task.py`

### Implementation for User Story 2

- [x] T018 [US2] Add not-found error handling in `delete_task()` in `src/services/task_service.py`
- [x] T019 [US2] Add not-found error output in `handle_delete()` in `src/cli/main.py`
- [x] T020 [US2] Verify US2 tests pass with `pytest tests/ -k "not_found" -v`

**Checkpoint**: User Story 2 complete - users get clear feedback for non-existent IDs

---

## Phase 5: User Story 3 - Error for Invalid Task ID Format (Priority: P1)

**Goal**: Clear error feedback when providing invalid ID format (0, negative, non-integer)

**Independent Test**: Provide invalid IDs (0, -5, "abc"), verify appropriate error messages

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T021 [P] [US3] Unit test `test_validate_task_id_zero` in `tests/unit/test_task_service.py`
- [x] T022 [P] [US3] Unit test `test_validate_task_id_negative` in `tests/unit/test_task_service.py`
- [x] T023 [P] [US3] Unit test `test_validate_task_id_valid` in `tests/unit/test_task_service.py`
- [x] T024 [P] [US3] Integration test `test_cli_delete_invalid_id_zero` in `tests/integration/test_delete_task.py`
- [x] T025 [P] [US3] Integration test `test_cli_delete_invalid_id_negative` in `tests/integration/test_delete_task.py`

### Implementation for User Story 3

- [x] T026 [US3] Implement `validate_task_id()` logic in `src/services/task_service.py`
- [x] T027 [US3] Add ID validation call in `delete_task()` before lookup in `src/services/task_service.py`
- [x] T028 [US3] Add invalid ID error output in `handle_delete()` in `src/cli/main.py`
- [x] T029 [US3] Verify US3 tests pass with `pytest tests/ -k "invalid" -v`

**Checkpoint**: User Story 3 complete - users get clear feedback for invalid ID formats

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and cleanup

- [x] T030 Run full test suite with `pytest tests/ -v` and verify all tests pass
- [x] T031 Run quickstart.md validation scenarios manually
- [x] T032 Verify CLI help shows delete command with `python -m src.cli.main --help`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - US1 → US2 → US3 (sequential, building on each other)
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - Core delete functionality
- **User Story 2 (P1)**: Depends on US1 delete_task() existing - Adds not-found handling
- **User Story 3 (P1)**: Can be parallel with US2 - Adds ID validation

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Service layer before CLI layer
- Core implementation before error handling
- Story complete before moving to next

### Parallel Opportunities

- All Setup tasks (T001-T003) can run sequentially (verification tasks)
- Within Phase 3 (US1): T006, T007, T008, T009 can run in parallel (different test functions)
- Within Phase 4 (US2): T015, T016, T017 can run in parallel (different test functions)
- Within Phase 5 (US3): T021-T025 can run in parallel (different test functions)

---

## Parallel Example: User Story 1 Tests

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test test_delete_task_success in tests/unit/test_task_service.py"
Task: "Unit test test_delete_task_returns_deleted_task in tests/unit/test_task_service.py"
Task: "Unit test test_delete_task_preserves_others in tests/unit/test_task_service.py"
Task: "Integration test test_cli_delete_success in tests/integration/test_delete_task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (verify existing infrastructure)
2. Complete Phase 2: Foundational (add function signatures)
3. Complete Phase 3: User Story 1 (core delete functionality)
4. **STOP and VALIDATE**: Test `python -m src.cli.main delete -i 1` independently
5. Continue to US2 and US3 for complete error handling

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Core delete works (MVP!)
3. Add User Story 2 → Test independently → Not-found errors work
4. Add User Story 3 → Test independently → Invalid ID errors work
5. Each story adds value without breaking previous stories

---

## Summary

| Phase | Tasks | Parallel Opportunities |
|-------|-------|------------------------|
| Setup | 3 | Sequential (verification) |
| Foundational | 2 | Sequential (same file) |
| US1 - Delete Existing | 9 | 4 tests parallel |
| US2 - Not Found Error | 6 | 3 tests parallel |
| US3 - Invalid ID Error | 9 | 5 tests parallel |
| Polish | 3 | Sequential (verification) |
| **Total** | **32** | **12 parallel opportunities** |

---

## Notes

- [P] tasks = different files/functions, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story is independently testable after completion
- Verify tests fail (RED) before implementing (GREEN)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
