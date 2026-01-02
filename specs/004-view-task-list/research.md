# Research: View Task List Feature

**Feature**: 004-view-task-list
**Date**: 2026-01-02
**Status**: Complete

## Research Tasks

### 1. Existing Codebase Analysis

**Task**: Analyze existing task management implementation to identify reusable components.

**Findings**:

| Component | Location | Reusable for List |
|-----------|----------|-------------------|
| Task model | `src/models/task.py` | Yes - no changes needed |
| get_all_tasks() | `src/services/task_service.py:49-51` | Yes - directly reusable |
| CLI patterns | `src/cli/main.py` | Yes - handle_*, format_* patterns |
| Task attributes | Task dataclass | id, title, description, status available |

**Decision**: Reuse existing `get_all_tasks()` function directly.
**Rationale**: Function already returns `list[Task]` which is exactly what we need.
**Alternatives Considered**: Creating a separate service function - rejected as unnecessary.

---

### 2. Output Format Design

**Task**: Determine the best format for displaying task list in console.

**Options Evaluated**:

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| A. Table format | Columns for ID, Title, Desc, Status | Compact | Hard to read long descriptions |
| B. Card format | Each task in its own block | Readable | More vertical space |
| C. Minimal | ID: Title only | Very compact | Missing details |

**Decision**: Option B - Card format with clear sections
**Rationale**:
- Matches existing add/delete success message formatting
- Full description visibility without truncation
- Easy to scan status per task
- Consistent with Phase I "show everything" philosophy
**Alternatives Rejected**: Table format hard to read; minimal loses required details.

---

### 3. Sorting Strategy

**Task**: Determine how tasks should be ordered in the list.

**Options Evaluated**:

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| A. By ID ascending | Order by creation | Predictable, stable | Older tasks always first |
| B. By ID descending | Newest first | Recent work visible | Counter-intuitive IDs |
| C. By status | Incomplete first | Focus on pending | May change unexpectedly |

**Decision**: Option A - By ID ascending
**Rationale**:
- Consistent with user mental model (task 1, 2, 3...)
- Stable ordering that doesn't change
- Matches spec assumption: "Task order is by ID (ascending)"
**Alternatives Rejected**: Other orders add complexity without clear benefit.

---

### 4. Empty State Messaging

**Task**: Design user-friendly message when no tasks exist.

**Decision**:
```
No tasks found.

Use 'todo add --title "..." --description "..."' to create a task.
```

**Rationale**:
- Clear indication of empty state
- Actionable guidance for next step
- Matches spec FR-006: "user-friendly message"
- Helps new users understand how to proceed

---

### 5. CLI Command Design

**Task**: Design the list command interface.

**Existing CLI Patterns** (from main.py):
- Commands: add, delete, update
- Each has subparser with arguments
- Handlers follow `handle_*()` pattern

**Decision**: Add "list" command with no arguments:
- Simplest possible command (no parameters needed)
- User enters "list" to see all tasks
- No filtering in Phase I (future enhancement)

**Rationale**: Matches spec assumption "The list command takes no input parameters"

---

## Summary

All research items resolved. The implementation approach is:

1. **No service changes** - `get_all_tasks()` already exists
2. **Card format** - Each task in readable block format
3. **Sort by ID** - Ascending order for consistency
4. **Helpful empty state** - Clear message with add hint
5. **Simple CLI** - No arguments needed

No architectural decisions requiring ADR documentation. This is a straightforward read-only feature using existing infrastructure.
