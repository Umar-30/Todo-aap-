# Research: Update Task Feature

**Feature**: 003-update-task
**Date**: 2026-01-02
**Status**: Complete

## Research Tasks

### 1. Existing Codebase Analysis

**Task**: Analyze existing task management implementation to identify reusable components.

**Findings**:

| Component | Location | Reusable for Update |
|-----------|----------|---------------------|
| Task model | `src/models/task.py` | Yes - no changes needed |
| validate_title() | `src/services/task_service.py:11-15` | Yes - directly reusable |
| validate_description() | `src/services/task_service.py:18-22` | Yes - directly reusable |
| validate_task_id() | `src/services/task_service.py:59-67` | Yes - directly reusable |
| _tasks dict | `src/services/task_service.py:8` | Yes - storage mechanism |
| Return pattern | All service functions | Yes - (T|None, str|None) |

**Decision**: Reuse all existing validation functions.
**Rationale**: Functions are already tested and follow established patterns. Reduces code duplication and ensures consistent validation behavior.
**Alternatives Considered**: Creating separate update-specific validators - rejected as unnecessary complexity.

---

### 2. Update Strategy Options

**Task**: Determine the best approach for updating task attributes.

**Options Evaluated**:

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| A. Direct mutation | Modify task.title and task.description directly | Simple, fast | Mutates original |
| B. Replace task | Create new Task, replace in dict | Immutable semantics | More memory, ID regeneration risk |
| C. Copy-and-update | Copy task, modify copy, replace | Safe | Unnecessary for in-memory |

**Decision**: Option A - Direct mutation
**Rationale**:
- Task dataclass is mutable (not frozen)
- In-memory storage has no concurrency concerns in Phase I
- Simplest implementation matching YAGNI principle
- Consistent with Python dataclass conventions
**Alternatives Rejected**: Options B and C add complexity without Phase I benefit.

---

### 3. Function Signature Design

**Task**: Design the update_task function signature for consistency.

**Existing Patterns**:
```python
def add_task(title: str, description: str) -> tuple[Task | None, str | None]
def delete_task(task_id: int) -> tuple[Task | None, str | None]
```

**Decision**:
```python
def update_task(task_id: int, title: str, description: str) -> tuple[Task | None, str | None]
```

**Rationale**:
- Follows established return pattern
- All required inputs as parameters
- Type hints consistent with codebase
- Returns updated Task on success for confirmation message

---

### 4. Validation Order

**Task**: Determine the order of validation checks for optimal UX.

**Decision**: Validate in order of detection priority:
1. `validate_task_id()` - Invalid format first
2. Task existence check - Task must exist
3. `validate_title()` - Then check title
4. `validate_description()` - Finally check description

**Rationale**:
- Fail fast on obviously invalid input (bad ID format)
- Check task exists before validating new values
- Consistent with how users think about the operation

---

### 5. CLI Command Design

**Task**: Design the CLI interface for update command.

**Existing CLI Patterns** (from main.py):
- Commands: add, delete, list, exit
- Prompts for input after command selection

**Decision**: Add "update" command following same pattern:
1. User enters "update" or selects from menu
2. Prompt for task ID
3. Prompt for new title
4. Prompt for new description
5. Display result (success with task details or error message)

**Rationale**: Consistent with existing CLI flow, familiar to users.

---

## Summary

All NEEDS CLARIFICATION items from Technical Context have been resolved through codebase analysis. The implementation approach is:

1. **No new code patterns** - Reuse existing validation functions
2. **Direct mutation** - Simple update of Task dataclass attributes
3. **Consistent signatures** - Follow tuple return pattern
4. **Ordered validation** - ID format → existence → title → description
5. **CLI extension** - Add "update" to existing command menu

No architectural decisions requiring ADR documentation were identified. This is a straightforward CRUD extension following established patterns.
