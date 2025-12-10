# Quickstart: Update Task Feature

**Feature**: 003-update-task
**Date**: 2025-12-07

## Prerequisites

- Python 3.x installed
- Project dependencies: None (standard library only)
- Features 001 (Add Task) and 002 (View Tasks) implemented

## Quick Test

### 1. Start the Application

```bash
python src/cli/main.py
```

### 2. Add a Test Task

```
> add "Buy groceries" "Milk, eggs"
Task added: [1] Title: Buy groceries
```

### 3. View Current Tasks

```
> view
[1] Title: Buy groceries | Description: Milk, eggs | Status: Incomplete
```

### 4. Update the Task (Both Fields)

```
> update 1 "Buy groceries and fruits" "Milk, eggs, apples"
Task [1] updated successfully.
```

### 5. Verify Update

```
> view
[1] Title: Buy groceries and fruits | Description: Milk, eggs, apples | Status: Incomplete
```

### 6. Update Title Only

```
> update 1 "Weekly shopping" ""
Task [1] updated successfully.

> view
[1] Title: Weekly shopping | Description: Milk, eggs, apples | Status: Incomplete
```

### 7. Update Description Only

```
> update 1 "" "Complete shopping list for the week"
Task [1] updated successfully.

> view
[1] Title: Weekly shopping | Description: Complete shopping list for the week | Status: Incomplete
```

### 8. Test Error Handling

```
> update 99 "Title" "Desc"
Error: Task ID not found

> update 1 "" ""
Error: Nothing to update
```

### 9. Exit

```
> exit
Goodbye!
```

## Expected Behavior Summary

| Action | Expected Result |
|--------|-----------------|
| Update both fields | Task updated, confirmation shown |
| Update title only | Only title changes, description unchanged |
| Update description only | Only description changes, title unchanged |
| Invalid ID | Error message shown |
| Empty update | Error message shown |
| View after update | Updated values visible |

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run only update-related tests
pytest tests/ -v -k "update"
```
