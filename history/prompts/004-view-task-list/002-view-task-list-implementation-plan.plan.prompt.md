---
id: 002
title: View Task List Implementation Plan
stage: plan
date: 2026-01-02
surface: agent
model: claude-opus-4-5-20251101
feature: 004-view-task-list
branch: 004-view-task-list
user: developer
command: /sp.plan
labels: [planning, cli, read-only, list-feature]
links:
  spec: specs/004-view-task-list/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/004-view-task-list/plan.md
  - specs/004-view-task-list/research.md
  - specs/004-view-task-list/data-model.md
  - specs/004-view-task-list/contracts/cli-interface.md
  - specs/004-view-task-list/quickstart.md
tests:
  - null
---

## Prompt

/sp.plan

## Response snapshot

Generated complete implementation plan for the View Task List feature:

**Research Phase (Phase 0)**:
- Analyzed existing codebase: `get_all_tasks()` already exists and is reusable
- Decided on card format for task display (readable, matches existing patterns)
- Chose ID ascending sort order for consistency
- Designed helpful empty state message with add command hint

**Design Phase (Phase 1)**:
- Created data-model.md documenting Task entity usage (no changes needed)
- Created CLI interface contract specifying exact output format
- Created quickstart.md with implementation checklist

**Key Decisions**:
1. Reuse existing `get_all_tasks()` function - no service layer changes
2. Card format output: `[id] title` followed by indented description and status
3. Sort by ID ascending for predictable, stable ordering
4. Empty state shows guidance: "Use 'todo add...' to create a task"

**Implementation Strategy**:
- Add `format_task()` and `format_task_list()` helpers
- Add `handle_list()` command handler
- Add list subparser (no arguments needed)
- Create integration tests

## Outcome

- Impact: Completed planning artifacts for view-task-list feature
- Tests: N/A (planning phase)
- Files: 5 planning documents created
- Next prompts: `/sp.tasks` to generate implementation tasks
- Reflection: Simple read-only feature benefits from existing infrastructure

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
