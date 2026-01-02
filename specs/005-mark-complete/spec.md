# Feature Specification: Mark Task as Complete

**Feature Branch**: `005-mark-complete`
**Created**: 2026-01-02
**Status**: Draft
**Input**: User description: "Toggle a task's completion status between complete and incomplete"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Mark Task Complete (Priority: P1)

As a user, I want to mark an incomplete task as complete so that I can track my progress and know which tasks are done.

**Why this priority**: This is the primary use case - users need to mark tasks done when they finish them. Without this, the todo app cannot track completion status effectively.

**Independent Test**: Can be fully tested by creating a task, marking it complete, and verifying the status changes from "incomplete" to "complete". Delivers immediate value by enabling task completion tracking.

**Acceptance Scenarios**:

1. **Given** a task exists with status "incomplete", **When** the user marks it as complete using the task ID, **Then** the task status changes to "complete" and a confirmation message is displayed
2. **Given** a task with ID 1 exists and is incomplete, **When** the user runs the complete command with ID 1, **Then** the system displays "Task marked as complete" with the task details

---

### User Story 2 - Unmark Task (Toggle Back to Incomplete) (Priority: P2)

As a user, I want to unmark a completed task (toggle it back to incomplete) so that I can correct mistakes or re-open tasks that need more work.

**Why this priority**: Secondary to the primary completion flow but essential for usability. Users make mistakes or tasks may need to be re-done.

**Independent Test**: Can be tested by creating a task, marking it complete, then toggling it back to incomplete and verifying the status returns to "incomplete".

**Acceptance Scenarios**:

1. **Given** a task exists with status "complete", **When** the user toggles its status using the task ID, **Then** the task status changes to "incomplete" and a confirmation message is displayed
2. **Given** a completed task exists, **When** the user runs the toggle command, **Then** the system displays "Task marked as incomplete" with the task details

---

### User Story 3 - Error Handling for Invalid Task ID (Priority: P2)

As a user, I want to see a clear error message when I try to mark a non-existent task so that I know the operation failed and why.

**Why this priority**: Important for user experience but depends on the core functionality working first.

**Independent Test**: Can be tested by attempting to mark a non-existent task ID and verifying an appropriate error message is displayed.

**Acceptance Scenarios**:

1. **Given** no task exists with ID 999, **When** the user tries to mark task 999 as complete, **Then** the system displays "Task with ID 999 not found"
2. **Given** the user provides an invalid ID format (zero or negative), **When** the command is executed, **Then** the system displays "Task ID must be a positive integer"

---

### Edge Cases

- What happens when the task ID is zero or negative? Display validation error.
- What happens when the task ID doesn't exist? Display "not found" error.
- What happens when toggling the same task multiple times? Status toggles correctly each time.
- How does the system handle very large task IDs? Validation passes if positive integer, then checks existence.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST accept a task ID as input for the toggle command
- **FR-002**: System MUST validate that the task ID is a positive integer
- **FR-003**: System MUST validate that the task exists in memory before toggling
- **FR-004**: System MUST toggle task status from "incomplete" to "complete" when current status is "incomplete"
- **FR-005**: System MUST toggle task status from "complete" to "incomplete" when current status is "complete"
- **FR-006**: System MUST display a confirmation message showing the new status after successful toggle
- **FR-007**: System MUST display an error message if task ID is invalid (non-positive integer)
- **FR-008**: System MUST display an error message if task ID does not exist

### Key Entities

- **Task**: Existing entity with id, title, description, and status fields. Status toggles between "incomplete" and "complete".

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can toggle task completion status in under 2 seconds
- **SC-002**: 100% of valid toggle operations result in correct status change
- **SC-003**: All error cases display clear, actionable error messages
- **SC-004**: Toggle operation is idempotent - repeated toggles produce predictable alternating results

## Assumptions

- Tasks are stored in memory and retrieved via existing task service functions
- The toggle command takes a single required argument: task ID
- Existing validation functions (validate_task_id) can be reused
- Status values are exactly "incomplete" or "complete" (string values)
- The existing Task entity already has a status field that can be modified
- Console output is sufficient (no GUI required for Phase I)
- The command will be named "complete" or "toggle" following existing CLI patterns
