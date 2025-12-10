# Quickstart: Mark Complete/Incomplete

**Feature**: 005-mark-complete
**Date**: 2025-12-07

## Overview

The `complete` command toggles a task's status between Complete and Incomplete.

## Usage

```bash
# Start the app
python -m src.cli.main

# Add a task (starts as Incomplete)
> add "Buy groceries" "Milk, eggs, bread"
Task added: [1] Title: Buy groceries

# View task (status: Incomplete)
> view
[1] Title: Buy groceries | Description: Milk, eggs, bread | Status: Incomplete

# Mark as complete
> complete 1
Task [1] marked as Complete.

# View task (status: Complete)
> view
[1] Title: Buy groceries | Description: Milk, eggs, bread | Status: Complete

# Toggle back to incomplete
> complete 1
Task [1] marked as Incomplete.
```

## Command Reference

| Command | Description | Example |
|---------|-------------|---------|
| `complete <id>` | Toggle task status | `complete 1` |

## Expected Output

### Success (Toggle to Complete)
```
Task [1] marked as Complete.
```

### Success (Toggle to Incomplete)
```
Task [1] marked as Incomplete.
```

### Error: Task Not Found
```
> complete 99
Error: Task ID not found
```

### Error: Invalid ID
```
> complete abc
Error: Invalid task ID
```

### Error: Missing ID
```
> complete
Error: Invalid task ID
```

## Manual Test Checklist

- [ ] Add a new task (default status: Incomplete)
- [ ] Run `complete 1` - should show "marked as Complete"
- [ ] Run `view` - status should be "Complete"
- [ ] Run `complete 1` again - should show "marked as Incomplete"
- [ ] Run `view` - status should be "Incomplete"
- [ ] Run `complete 99` - should show "Task ID not found"
- [ ] Run `complete abc` - should show "Invalid task ID"
- [ ] Run `complete` - should show "Invalid task ID"

## Integration with Other Commands

The `complete` command integrates with existing commands:

1. **add** → Creates task with `status=False` (Incomplete)
2. **view** → Displays current status as "Complete" or "Incomplete"
3. **update** → Does not affect status (only title/description)
4. **delete** → Removes task regardless of status
5. **complete** → Toggles status between Complete/Incomplete
