# Quickstart: Add Task Feature

**Feature**: 001-add-task
**Date**: 2025-12-07

## Prerequisites

- Python 3.x installed
- No additional dependencies required

## Running the Application

```bash
# From repository root
python src/cli/main.py
```

## Using the Add Task Feature

### Basic Usage

Add a task with title and description:
```
> add "Buy groceries" "Milk, eggs, bread"
Task added: [1] Title: Buy groceries
```

### Title Only

Add a task without a description:
```
> add "Call mom"
Task added: [2] Title: Call mom
```

### Empty Description

Explicitly provide an empty description:
```
> add "Review code" ""
Task added: [3] Title: Review code
```

## Error Handling

### Empty Title

Attempting to add a task with an empty title:
```
> add "" "Some description"
Error: Task title cannot be empty
```

### Whitespace Title

Attempting to add a task with only whitespace:
```
> add "   "
Error: Task title cannot be empty
```

## Verification Steps

1. **Start the application**:
   ```bash
   python src/cli/main.py
   ```

2. **Add your first task**:
   ```
   > add "Test task" "Testing the add feature"
   Task added: [1] Title: Test task
   ```

3. **Add another task** (verify ID increments):
   ```
   > add "Second task"
   Task added: [2] Title: Second task
   ```

4. **Test error handling**:
   ```
   > add ""
   Error: Task title cannot be empty
   ```

5. **Exit the application**:
   ```
   > exit
   ```

## Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/unit/test_task_service.py

# Run with verbose output
pytest -v tests/
```

## Expected Test Results

All tests should pass:
- Task creation with valid title and description
- Task creation with title only (description defaults to empty)
- ID auto-increment verification
- Empty title validation
- Whitespace-only title validation
