# Quickstart Guide: Box-Style CLI Menu UI

**Feature**: 006-box-menu-ui
**Date**: 2025-12-09

## Overview

This guide provides instructions for implementing and testing the box-style CLI menu UI feature.

## Prerequisites

- Python 3.11+
- pytest (for running tests)
- Terminal with UTF-8 and ANSI support (standard on modern systems)

## Project Structure

After implementation, the following new files will exist:

```
src/cli/ui/
├── __init__.py
├── colors.py      # ANSI color utilities
├── box.py         # Box drawing utilities
├── menu.py        # Main menu rendering
├── table.py       # Task table rendering
└── prompts.py     # Input prompt utilities

tests/unit/test_ui/
├── __init__.py
├── test_colors.py
├── test_box.py
├── test_menu.py
├── test_table.py
└── test_prompts.py
```

## Implementation Order

Follow this order to implement the feature (TDD approach):

### Phase 1: Foundation (colors.py, box.py)

1. **Test**: Write tests for color initialization and colorize function
2. **Implement**: Create colors.py with ANSI constants
3. **Test**: Write tests for box drawing functions
4. **Implement**: Create box.py with Unicode box characters

### Phase 2: Components (table.py, prompts.py)

1. **Test**: Write tests for task table rendering
2. **Implement**: Create table.py with format functions
3. **Test**: Write tests for input prompts
4. **Implement**: Create prompts.py with boxed input

### Phase 3: Menu (menu.py)

1. **Test**: Write tests for menu rendering
2. **Implement**: Create menu.py with status bar and options

### Phase 4: Integration (main.py)

1. **Update**: Modify main.py to use new UI components
2. **Test**: Update integration tests

## Running the Application

```bash
# From project root
python -m src.cli.main
```

## Running Tests

```bash
# Run all tests
pytest

# Run UI tests only
pytest tests/unit/test_ui/

# Run with coverage
pytest --cov=src.cli.ui
```

## Expected UI Output

### Main Menu

```
┌─────────────────────────────────────────────────────┐
│              Todo Task Manager                       │
├─────────────────────────────────────────────────────┤
│  Status: 0 total | 0 done | 0 pending               │
├─────────────────────────────────────────────────────┤
│  No │ Option        │ Description                   │
├─────────────────────────────────────────────────────┤
│  1  │ Add Task      │ Create a new task             │
│  2  │ View Tasks    │ Display all tasks             │
│  3  │ Mark Complete │ Toggle task completion        │
│  4  │ Update Task   │ Modify task details           │
│  5  │ Delete Task   │ Remove a task                 │
│  6  │ Help          │ Show help information         │
│  7  │ Exit          │ Close the application         │
└─────────────────────────────────────────────────────┘
Select option (1-7) >
```

### Task List

```
┌─────────────────────────────────────────────────────┐
│                    Task List                         │
├─────┬───────────────┬───────────────────────────────┤
│ ID  │ Title         │ Description                   │
├─────┼───────────────┼───────────────────────────────┤
│ 01  │ Buy groceries │ Milk, eggs, bread             │
└─────┴───────────────┴───────────────────────────────┘
```

### Success Message

```
✓ Task added successfully: [01] Buy groceries
```

### Error Message

```
✗ Error: Title cannot be empty
```

## Validation Checklist

- [ ] Menu displays with cyan borders
- [ ] Headers display in yellow
- [ ] Status bar shows correct counts
- [ ] All 7 menu options display correctly
- [ ] Task IDs display as 2-digit format
- [ ] Success messages display in green
- [ ] Error messages display in red
- [ ] Works on Windows terminal
- [ ] Works on Linux terminal
- [ ] Works on macOS terminal
- [ ] Empty input shows error and re-prompts
- [ ] Invalid menu option shows error
- [ ] Max 99 tasks enforced

## Troubleshooting

### Colors not showing on Windows

Ensure you're using Windows Terminal, PowerShell, or CMD with ANSI support enabled. The application calls `os.system("")` to enable ANSI on Windows, but some legacy terminals may not support it.

### Box characters showing as question marks

Ensure your terminal supports UTF-8 encoding. Most modern terminals do by default.

### Tests failing on import

Ensure you're running tests from the project root with the correct Python path:

```bash
PYTHONPATH=. pytest
```
