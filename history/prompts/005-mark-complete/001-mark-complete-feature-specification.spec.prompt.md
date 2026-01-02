---
id: 001
title: Mark Complete Feature Specification
stage: spec
date: 2026-01-02
surface: agent
model: claude-opus-4-5-20251101
feature: 005-mark-complete
branch: 005-mark-complete
user: developer
command: /sp.specify
labels: [specification, toggle-status, task-completion]
links:
  spec: specs/005-mark-complete/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/005-mark-complete/spec.md
  - specs/005-mark-complete/checklists/requirements.md
tests:
  - null
---

## Prompt

/sp.specify for Mark as Complete Feature

- Function: Toggle a task's completion status.
- Input:
  - Task ID (required)
- Behavior:
  - Validate that the task ID exists in memory.
  - Toggle task status between complete and incomplete.
- Output:
  - Confirmation message showing updated status.
  - Error message if task ID is invalid or not found.
- Constraints:
  - Use spec-driven development with Claude Code and Spec-Kit Plus.
  - Follow clean Python coding and proper project structure.

## Response snapshot

Created feature specification for Mark Task as Complete feature:

**Branch**: `005-mark-complete`

**User Stories**:
1. US1 (P1): Mark Task Complete - Toggle incomplete → complete
2. US2 (P2): Unmark Task - Toggle complete → incomplete
3. US3 (P2): Error Handling - Clear error messages for invalid IDs

**Functional Requirements** (8 total):
- FR-001 to FR-003: Input validation (ID required, positive integer, task exists)
- FR-004 to FR-005: Toggle logic (incomplete ↔ complete)
- FR-006 to FR-008: Output messages (confirmation and errors)

**Success Criteria**:
- Toggle in under 2 seconds
- 100% correct status changes
- Clear error messages
- Predictable toggle behavior

**Checklist**: All 12 validation items passed

## Outcome

- Impact: Complete specification ready for planning phase
- Tests: N/A (specification phase)
- Files: 2 files created (spec.md, requirements.md)
- Next prompts: `/sp.plan` to create implementation plan
- Reflection: Clear toggle feature with existing patterns to reuse

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All checklist items PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
