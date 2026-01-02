# Tasks: View Task List

**Input**: Design documents from `/specs/004-view-task-list/`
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

- [x] T001 Verify get_all_tasks() function exists in src/services/task_service.py
- [x] T002 Verify Task model has id, title, description, status fields in src/models/task.py

**Checkpoint**: Prerequisites confirmed - no new setup needed

---

## Phase 2: Foundational (CLI Infrastructure)

**Purpose**: Add CLI infrastructure that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T003 Add get_all_tasks import to src/cli/main.py
- [x] T004 Add list subparser (no arguments) to create_parser() in src/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Display all tasks with ID, title, description, and status in a formatted list

**Independent Test**: Add several tasks, run `todo list`, verify all tasks appear with correct details sorted by ID

### Implementation for User Story 1

- [x] T005 [US1] Create format_task() helper function in src/cli/main.py to format single task as card
- [x] T006 [US1] Create format_task_list() function (non-empty case) in src/cli/main.py with sorting by ID
- [x] T007 [US1] Implement handle_list() command handler in src/cli/main.py
- [x] T008 [US1] Add list command routing to main() function in src/cli/main.py

### Tests for User Story 1

- [x] T009 [P] [US1] Create tests/integration/test_list_tasks.py with test_list_single_task
- [x] T010 [P] [US1] Add test_list_multiple_tasks_sorted_by_id to tests/integration/test_list_tasks.py
- [x] T011 [P] [US1] Add test_list_shows_all_fields to tests/integration/test_list_tasks.py
- [x] T012 [US1] Add test_list_shows_correct_count to tests/integration/test_list_tasks.py

**Checkpoint**: At this point, User Story 1 should be fully functional - users can see their tasks

---

## Phase 4: User Story 2 - Empty Task List (Priority: P2)

**Goal**: Show helpful message when no tasks exist, guiding users to add tasks

**Independent Test**: Clear all tasks, run `todo list`, verify empty message with add hint appears

### Implementation for User Story 2

- [x] T013 [US2] Extend format_task_list() to handle empty state in src/cli/main.py

### Tests for User Story 2

- [x] T014 [US2] Add test_list_empty_shows_message to tests/integration/test_list_tasks.py
- [x] T015 [US2] Add test_list_empty_shows_add_hint to tests/integration/test_list_tasks.py

**Checkpoint**: At this point, User Stories 1 AND 2 both work independently

---

## Phase 5: User Story 3 - Status Visibility (Priority: P2)

**Goal**: Clearly distinguish between completed and incomplete tasks in the display

**Independent Test**: Create tasks with different statuses, verify each task's status is clearly visible

### Implementation for User Story 3

- [x] T016 [US3] Verify format_task() displays status field clearly (already implemented in T005)

### Tests for User Story 3

- [x] T017 [US3] Add test_list_shows_incomplete_status to tests/integration/test_list_tasks.py
- [x] T018 [US3] Add test_list_shows_complete_status to tests/integration/test_list_tasks.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and validation

- [x] T019 Run all tests with `uv run pytest` and verify 100% pass rate
- [x] T020 Manual verification: run quickstart.md test scenarios
- [x] T021 Verify list command works with existing add/delete/update commands

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - verify existing infrastructure
- **Foundational (Phase 2)**: Depends on Setup - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - US1 must complete first (provides format_task and format_task_list)
  - US2 and US3 extend US1's implementation
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - Core formatting logic
- **User Story 2 (P2)**: Depends on US1 (extends format_task_list for empty case)
- **User Story 3 (P2)**: Depends on US1 (verifies status is displayed - already in format_task)

### Within Each User Story

- Implementation tasks before test tasks (tests verify implementation)
- Core formatting before routing

### Parallel Opportunities

- T009, T010, T011 can run in parallel (different test functions, same file)
- T017, T018 can run in parallel (different test functions)
- After US1 complete: US2 and US3 implementation can proceed in parallel

---

## Parallel Example: User Story 1 Tests

```bash
# Launch all integration tests for User Story 1 together:
Task: "Create tests/integration/test_list_tasks.py with test_list_single_task"
Task: "Add test_list_multiple_tasks_sorted_by_id to tests/integration/test_list_tasks.py"
Task: "Add test_list_shows_all_fields to tests/integration/test_list_tasks.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (verify prerequisites)
2. Complete Phase 2: Foundational (add import and subparser)
3. Complete Phase 3: User Story 1 (core list display)
4. **STOP and VALIDATE**: Test `todo list` with tasks
5. Users can now see their tasks!

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → MVP ready (users can list tasks)
3. Add User Story 2 → Test independently → Empty state handled
4. Add User Story 3 → Verify → Status clearly visible
5. Each story adds value without breaking previous stories

---

## Summary

| Phase | Tasks | Parallel Opportunities |
|-------|-------|------------------------|
| Setup | T001-T002 | None (verification) |
| Foundational | T003-T004 | None (sequential edits to same file) |
| US1 (P1) | T005-T012 | T009-T011 (test creation) |
| US2 (P2) | T013-T015 | None |
| US3 (P2) | T016-T018 | T017-T018 (test creation) |
| Polish | T019-T021 | None |

**Total Tasks**: 21
**MVP Scope**: T001-T012 (User Story 1 complete)
**Suggested First Increment**: Setup + Foundational + US1 = 12 tasks

---

## Notes

- [P] tasks = different files or independent functions
- [Story] label maps task to specific user story for traceability
- This feature is read-only and reuses existing get_all_tasks() service
- No new models or services required - CLI additions only
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
