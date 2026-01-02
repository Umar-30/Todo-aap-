---
id: 002
title: Mark Complete Implementation Plan
stage: plan
date: 2026-01-02
surface: agent
model: claude-opus-4-5-20251101
feature: 005-mark-complete
branch: 005-mark-complete
user: developer
command: /sp.plan
labels: [planning, toggle-status, service-layer, cli]
links:
  spec: specs/005-mark-complete/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/005-mark-complete/plan.md
  - specs/005-mark-complete/research.md
  - specs/005-mark-complete/data-model.md
  - specs/005-mark-complete/contracts/cli-interface.md
  - specs/005-mark-complete/quickstart.md
tests:
  - null
---

## Prompt

/sp.plan

## Response snapshot

Generated complete implementation plan for the Mark Task as Complete feature:

**Research Phase (Phase 0)**:
- Analyzed existing codebase: validate_task_id() and _tasks dictionary are reusable
- Decided on inline ternary for toggle logic (simple binary state)
- CLI command design: `todo complete --id <task_id>`
- Dynamic success message showing new status

**Design Phase (Phase 1)**:
- Created data-model.md documenting Task status state machine (incomplete ↔ complete)
- Created CLI interface contract specifying command syntax and output formats
- Created quickstart.md with implementation checklist

**Key Decisions**:
1. Reuse existing validate_task_id() function
2. Simple ternary toggle: `"complete" if status == "incomplete" else "incomplete"`
3. Command name: `complete` with `--id` argument
4. Dynamic message: "Task marked as {status}!"

**Implementation Strategy**:
- Add `toggle_task_status()` to task_service.py
- Add `format_complete_success_message()` and `handle_complete()` to CLI
- Add complete subparser with --id argument
- Create unit and integration tests

## Outcome

- Impact: Completed planning artifacts for mark-complete feature
- Tests: N/A (planning phase)
- Files: 5 planning documents created
- Next prompts: `/sp.tasks` to generate implementation tasks
- Reflection: Simple toggle feature benefits from existing infrastructure

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
