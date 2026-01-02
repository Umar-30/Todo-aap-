# Quickstart: Add Task Feature

**Feature**: 001-add-task
**Date**: 2025-12-31

## Prerequisites

- Python 3.13+ installed
- UV package manager installed
- Repository cloned locally

## Setup

### 1. Initialize Project (First Time Only)

```bash
# Navigate to project root
cd "Todo  app"

# Initialize UV project (if not already done)
uv init

# Create virtual environment
uv venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
# Install development dependencies
uv pip install pytest
```

## Usage

### Add a Task

```bash
# Using long arguments
python -m src.cli.main add --title "Buy groceries" --description "Get milk, bread, and eggs"

# Using short arguments
python -m src.cli.main add -t "Call mom" -d "Wish her happy birthday"
```

### Expected Output (Success)

```
Task created successfully!
  ID: 1
  Title: Buy groceries
  Description: Get milk, bread, and eggs
  Status: incomplete
```

### Expected Output (Validation Error)

```bash
# Empty title
python -m src.cli.main add -t "" -d "Some description"
# Output: Error: Title is required and cannot be empty

# Empty description
python -m src.cli.main add -t "My Task" -d ""
# Output: Error: Description is required and cannot be empty
```

## Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_task_service.py

# Run with verbose output
pytest -v

# Run with coverage (if coverage installed)
pytest --cov=src
```

## Project Structure

```
Todo  app/
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py           # Task dataclass
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py   # add_task(), validate functions
│   ├── cli/
│   │   ├── __init__.py
│   │   └── main.py           # CLI entry point
│   └── lib/
│       ├── __init__.py
│       └── id_generator.py   # Sequential ID generator
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   └── test_task_service.py
│   └── integration/
│       └── test_add_task.py
└── specs/
    └── 001-add-task/
        ├── spec.md
        ├── plan.md
        ├── research.md
        ├── data-model.md
        ├── quickstart.md (this file)
        └── contracts/
            └── cli-interface.md
```

## Verification Checklist

After implementation, verify:

- [ ] `python -m src.cli.main add -t "Test" -d "Description"` creates task with ID 1
- [ ] Running add again creates task with ID 2
- [ ] Empty title shows error message
- [ ] Empty description shows error message
- [ ] Whitespace-only title shows error message
- [ ] `pytest` runs all tests successfully

## Troubleshooting

### "No module named 'src'"

Ensure you're running from the project root directory and the virtual environment is activated.

### "Python version error"

Verify Python 3.13+ is installed:
```bash
python --version
```

### Tests not found

Ensure test files have `test_` prefix and are in the `tests/` directory.
