# Tasks: Mark Task as Complete

**Input**: Design documents from `/specs/005-mark-complete/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Integration tests included as this is a user-facing feature requiring verification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Verify existing infrastructure and prepare for implementation

- [x] T001 Verify validate_task_id() function exists in src/services/task_service.py
- [x] T002 Verify Task model has status field in src/models/task.py

**Checkpoint**: Prerequisites confirmed - no new setup needed

---

## Phase 2: Foundational (Service Layer)

**Purpose**: Add service layer function that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T003 Add toggle_task_status() function to src/services/task_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Mark Task Complete (Priority: P1) 🎯 MVP

**Goal**: Allow users to mark incomplete tasks as complete

**Independent Test**: Create task, run complete command, verify status changes to "complete"

### Implementation for User Story 1

- [x] T004 [US1] Add format_complete_success_message() helper to src/cli/main.py
- [x] T005 [US1] Add handle_complete() command handler to src/cli/main.py
- [x] T006 [US1] Add toggle_task_status import to src/cli/main.py
- [x] T007 [US1] Add complete subparser with --id argument to create_parser() in src/cli/main.py

### Tests for User Story 1

- [ ] T008 [P] [US1] Add test_toggle_incomplete_to_complete to tests/unit/test_task_service.py
- [ ] T009 [P] [US1] Create tests/integration/test_complete_task.py with test_cli_complete_success
- [ ] T010 [US1] Add test_complete_shows_correct_message to tests/integration/test_complete_task.py

**Checkpoint**: At this point, User Story 1 should be fully functional - users can mark tasks complete

---

## Phase 4: User Story 2 - Toggle Back to Incomplete (Priority: P2)

**Goal**: Allow users to unmark completed tasks (toggle back to incomplete)

**Independent Test**: Create task, mark complete, run complete again, verify status returns to "incomplete"

### Implementation for User Story 2

- [ ] T011 [US2] Verify toggle logic handles complete → incomplete (already in toggle_task_status)

### Tests for User Story 2

- [ ] T012 [P] [US2] Add test_toggle_complete_to_incomplete to tests/unit/test_task_service.py
- [ ] T013 [P] [US2] Add test_cli_complete_toggle_back to tests/integration/test_complete_task.py
- [ ] T014 [US2] Add test_toggle_multiple_times to tests/integration/test_complete_task.py

**Checkpoint**: At this point, User Stories 1 AND 2 both work independently

---

## Phase 5: User Story 3 - Error Handling (Priority: P2)

**Goal**: Display clear error messages for invalid operations

**Independent Test**: Attempt to complete non-existent task, verify error message displayed

### Implementation for User Story 3

- [ ] T015 [US3] Verify error handling in handle_complete() for invalid ID in src/cli/main.py
- [ ] T016 [US3] Verify error handling in handle_complete() for not found in src/cli/main.py

### Tests for User Story 3

- [ ] T017 [P] [US3] Add test_toggle_not_found to tests/unit/test_task_service.py
- [ ] T018 [P] [US3] Add test_toggle_invalid_id to tests/unit/test_task_service.py
- [ ] T019 [P] [US3] Add test_cli_complete_not_found to tests/integration/test_complete_task.py
- [ ] T020 [US3] Add test_cli_complete_invalid_id to tests/integration/test_complete_task.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and validation

- [ ] T021 Run all tests with `uv run pytest` and verify 100% pass rate
- [ ] T022 Manual verification: run quickstart.md test scenarios
- [ ] T023 Verify complete command works with existing list command

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - verify existing infrastructure
- **Foundational (Phase 2)**: Depends on Setup - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - US1 must complete first (provides CLI handler)
  - US2 and US3 verify existing toggle logic
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - Core toggle to complete
- **User Story 2 (P2)**: Depends on US1 (reuses same CLI handler)
- **User Story 3 (P2)**: Depends on US1 (tests error paths of same handler)

### Within Each User Story

- Implementation tasks before test tasks (tests verify implementation)
- CLI handler before subparser

### Parallel Opportunities

- T008, T009 can run in parallel (different test files)
- T012, T013 can run in parallel (different test files)
- T017, T018, T019 can run in parallel (different test functions/files)

---

## Parallel Example: User Story 1 Tests

```bash
# Launch unit and integration tests for User Story 1 together:
Task: "Add test_toggle_incomplete_to_complete to tests/unit/test_task_service.py"
Task: "Create tests/integration/test_complete_task.py with test_cli_complete_success"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (verify prerequisites)
2. Complete Phase 2: Foundational (add toggle_task_status function)
3. Complete Phase 3: User Story 1 (core complete functionality)
4. **STOP and VALIDATE**: Test `todo complete --id 1` with a task
5. Users can now mark tasks complete!

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → MVP ready (mark complete)
3. Add User Story 2 → Test independently → Toggle back works
4. Add User Story 3 → Verify → Error handling complete
5. Each story adds value without breaking previous stories

---

## Summary

| Phase | Tasks | Parallel Opportunities |
|-------|-------|------------------------|
| Setup | T001-T002 | None (verification) |
| Foundational | T003 | None (single function) |
| US1 (P1) | T004-T010 | T008-T009 (test creation) |
| US2 (P2) | T011-T014 | T012-T013 (test creation) |
| US3 (P2) | T015-T020 | T017-T019 (test creation) |
| Polish | T021-T023 | None |

**Total Tasks**: 23
**MVP Scope**: T001-T010 (User Story 1 complete)
**Suggested First Increment**: Setup + Foundational + US1 = 10 tasks

---

## Notes

- [P] tasks = different files or independent functions
- [Story] label maps task to specific user story for traceability
- This feature adds new service function and CLI command
- Reuses existing validate_task_id() and _tasks dictionary
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
