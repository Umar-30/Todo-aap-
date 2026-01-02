---
id: 003
title: Mark Complete Implementation Tasks
stage: tasks
date: 2026-01-02
surface: agent
model: claude-opus-4-5-20251101
feature: 005-mark-complete
branch: 005-mark-complete
user: developer
command: /sp.tasks
labels: [tasks, toggle-status, service-layer, cli, tests]
links:
  spec: specs/005-mark-complete/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/005-mark-complete/tasks.md
tests:
  - null
---

## Prompt

/sp.tasks

## Response snapshot

Generated tasks.md with 23 tasks organized by user story for the Mark Complete feature.

**Task Breakdown by Phase:**

| Phase | Description | Tasks | Count |
|-------|-------------|-------|-------|
| Phase 1 | Setup | T001-T002 | 2 |
| Phase 2 | Foundational | T003 | 1 |
| Phase 3 | US1 - Mark Complete (P1) | T004-T010 | 7 |
| Phase 4 | US2 - Toggle Back (P2) | T011-T014 | 4 |
| Phase 5 | US3 - Error Handling (P2) | T015-T020 | 6 |
| Phase 6 | Polish | T021-T023 | 3 |

**User Story Mapping:**
- US1 (P1): Mark task complete - core functionality
- US2 (P2): Toggle back to incomplete
- US3 (P2): Error handling for invalid IDs

**Key Implementation Notes:**
- Add toggle_task_status() to service layer
- Add CLI handler, formatter, and subparser
- Unit tests + integration tests for each user story

**Parallel Opportunities:**
- T008-T009 can run in parallel (unit + integration tests)
- T012-T013 can run in parallel
- T017-T019 can run in parallel

**MVP Scope:** Tasks T001-T010 (10 tasks) deliver complete US1

## Outcome

- Impact: Generated executable task list for mark-complete feature
- Tests: N/A (task generation phase)
- Files: 1 file created (tasks.md)
- Next prompts: `/sp.implement` to execute the tasks
- Reflection: Feature builds on existing patterns, straightforward task organization

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
