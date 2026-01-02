# Research: Add Task Feature

**Feature**: 001-add-task
**Date**: 2025-12-31
**Status**: Complete

## Research Questions

### 1. Python Data Structure for In-Memory Task Storage

**Decision**: Use a dictionary with integer keys for task storage.

**Rationale**:
- O(1) lookup by ID for future features (view, update, delete)
- Dictionary preserves insertion order in Python 3.7+
- Simple to iterate for listing all tasks
- Easy to extend for Phase II persistence (serialize to JSON/database)

**Alternatives Considered**:
- List with index as ID: Rejected - deletion would break ID stability
- Named tuple collection: Rejected - less flexible for future fields
- SQLite in-memory: Rejected - adds dependency, violates Principle V

**Implementation**:
```python
_tasks: dict[int, Task] = {}
```

### 2. Unique ID Generation Strategy

**Decision**: Sequential integer starting from 1, using a module-level counter.

**Rationale**:
- Simple and predictable for users
- Guaranteed uniqueness within session
- Easy to implement without external dependencies
- Matches spec assumption: "Unique IDs will be sequential integers starting from 1"

**Alternatives Considered**:
- UUID: Rejected - overkill for Phase I, harder for users to reference
- Timestamp-based: Rejected - less intuitive, potential collisions
- Database auto-increment: N/A - no database in Phase I

**Implementation**:
```python
_next_id: int = 1

def generate_id() -> int:
    global _next_id
    current = _next_id
    _next_id += 1
    return current
```

### 3. Input Validation Approach

**Decision**: Custom validation functions with clear error messages.

**Rationale**:
- No external dependencies per constitution Principle V
- Simple validation rules (non-empty, non-whitespace)
- Clear separation of validation from business logic
- Easily testable

**Alternatives Considered**:
- Pydantic: Rejected - external dependency
- attrs/dataclasses with validators: More complex than needed
- Regex validation: Overkill for whitespace checking

**Implementation**:
```python
def validate_title(title: str) -> tuple[bool, str | None]:
    if not title or not title.strip():
        return False, "Title is required and cannot be empty"
    return True, None
```

### 4. Task Model Design

**Decision**: Use Python dataclass with frozen=False for mutability.

**Rationale**:
- Built-in to Python 3.7+ (no dependencies)
- Automatic `__init__`, `__repr__`, `__eq__`
- Type hints enforced
- Mutable for future status updates (mark complete feature)

**Alternatives Considered**:
- Named tuple: Rejected - immutable, harder to update status
- Plain class: More boilerplate code
- Pydantic BaseModel: External dependency

**Implementation**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str = "incomplete"
```

### 5. CLI Interface Design

**Decision**: Simple interactive menu with argparse for command-line arguments.

**Rationale**:
- argparse is standard library (no dependencies)
- Supports both interactive and scripted usage
- Easy to extend for additional commands

**Alternatives Considered**:
- Click: Rejected - external dependency
- Typer: Rejected - external dependency
- Pure input(): Less flexible for automation

**Implementation**:
```python
import argparse

def main():
    parser = argparse.ArgumentParser(description="Todo Application")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("--title", "-t", required=True)
    add_parser.add_argument("--description", "-d", required=True)
```

## Resolved Clarifications

All technical decisions have been made based on:
1. Constitution constraints (Phase I, minimal dependencies)
2. Spec requirements (unique IDs, validation, error messages)
3. Python best practices (dataclasses, type hints)

No outstanding clarifications remain.

## References

- Python dataclasses: https://docs.python.org/3/library/dataclasses.html
- Python argparse: https://docs.python.org/3/library/argparse.html
- PEP 8 Style Guide: https://peps.python.org/pep-0008/
