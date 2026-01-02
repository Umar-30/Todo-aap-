# Research: Mark Task as Complete Feature

**Feature**: 005-mark-complete
**Date**: 2026-01-02
**Status**: Complete

## Research Tasks

### 1. Existing Codebase Analysis

**Task**: Analyze existing task management implementation to identify reusable components.

**Findings**:

| Component | Location | Reusable for Toggle |
|-----------|----------|---------------------|
| Task model | `src/models/task.py` | Yes - status field exists |
| validate_task_id() | `src/services/task_service.py:59-67` | Yes - directly reusable |
| _tasks dictionary | `src/services/task_service.py:8` | Yes - for task lookup |
| CLI patterns | `src/cli/main.py` | Yes - handle_*, format_* patterns |
| Error messages | task_service.py | Yes - "not found" pattern |

**Decision**: Reuse existing `validate_task_id()` and `_tasks` dictionary access patterns.
**Rationale**: These are already tested and follow established patterns.
**Alternatives Considered**: Creating separate getter function - rejected as unnecessary indirection.

---

### 2. Toggle Logic Design

**Task**: Determine the best approach for toggling task status.

**Options Evaluated**:

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| A. Inline ternary | `task.status = "complete" if task.status == "incomplete" else "incomplete"` | Simple, one-liner | Less readable for some |
| B. Dictionary mapping | `status_map = {"incomplete": "complete", "complete": "incomplete"}` | Extensible | Over-engineered for 2 states |
| C. If/else block | Explicit if/else statements | Clear logic | More verbose |

**Decision**: Option A - Inline ternary
**Rationale**:
- Simplest solution for binary toggle
- Matches existing code style
- No additional data structures needed
- Easy to read once understood
**Alternatives Rejected**: Dictionary mapping adds unnecessary complexity for just two states.

---

### 3. CLI Command Design

**Task**: Design the CLI command interface for status toggle.

**Existing CLI Patterns** (from main.py):
- Commands: add, delete, update, list
- Each has subparser with arguments
- Handlers follow `handle_*()` pattern
- Success messages follow `format_*_success_message()` pattern

**Decision**: Add "complete" command with --id argument:
```
todo complete --id 1
```

**Rationale**:
- "complete" is action-oriented and clear
- Consistent with existing --id pattern from delete/update
- Toggle behavior documented in help text

---

### 4. Output Message Format

**Task**: Design user-facing messages for toggle operation.

**Decision**:
- Dynamic message based on new status
- Format: "Task marked as {status}!"
- Include ID, title, and new status in confirmation

**Success Message Pattern**:
```
Task marked as complete!
  ID: {id}
  Title: {title}
  Status: {status}
```

**Rationale**:
- Clear indication of what happened
- Matches existing success message format
- Shows new status so user knows result

---

### 5. Error Handling Strategy

**Task**: Define error handling for invalid operations.

**Error Cases**:

| Case | Error Message | Exit Code |
|------|---------------|-----------|
| Non-positive ID | "Task ID must be a positive integer" | 1 |
| Task not found | "Task with ID {id} not found" | 1 |

**Decision**: Reuse existing error patterns from delete/update commands
**Rationale**: Consistent user experience across all commands

---

## Summary

All research items resolved. The implementation approach is:

1. **Reuse existing patterns** - validate_task_id(), _tasks access, return tuples
2. **Simple toggle logic** - Ternary expression for binary state
3. **CLI "complete" command** - With --id argument
4. **Dynamic success message** - Shows new status
5. **Consistent error handling** - Same patterns as other commands

No architectural decisions requiring ADR documentation. This is a straightforward feature using existing infrastructure.
