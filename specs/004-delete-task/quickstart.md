# Quickstart: Delete Task Implementation

**Feature**: 004-delete-task
**Date**: 2025-12-07

## Prerequisites

- Python 3.11+
- pytest installed
- Existing codebase with Add/View/Update features

## Implementation Steps

### Step 1: Add Unit Tests (RED)

Add to `tests/unit/test_task_service.py`:

```python
class TestDeleteTask:
    """Tests for delete_task function."""

    def setup_method(self):
        clear_tasks()

    def test_delete_task_returns_deleted_task(self):
        """Test delete_task returns the deleted task."""
        from src.services.task_service import add_task, delete_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Test", "Description")
        result = delete_task(1)
        assert isinstance(result, dict)
        assert result["id"] == 1

    def test_delete_task_not_found(self):
        """Test delete_task with non-existent ID."""
        from src.services.task_service import delete_task

        result = delete_task(99)
        assert result == "Error: Task ID not found"

    def test_delete_task_removes_from_list(self):
        """Test deleted task no longer in get_all_tasks."""
        from src.services.task_service import add_task, delete_task, get_all_tasks
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Task 1", "")
        add_task("Task 2", "")
        delete_task(1)
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["id"] == 2

    def test_delete_preserves_other_tasks(self):
        """Test delete only removes target task."""
        from src.services.task_service import add_task, delete_task, get_all_tasks
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("First", "")
        add_task("Second", "")
        add_task("Third", "")
        delete_task(2)
        tasks = get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0]["title"] == "First"
        assert tasks[1]["title"] == "Third"
```

### Step 2: Implement Service Function (GREEN)

Add to `src/services/task_service.py`:

```python
def delete_task(task_id):
    """
    Delete a task by ID.

    Args:
        task_id: ID of task to delete

    Returns:
        dict: The deleted task on success
        str: Error message on failure
    """
    global tasks

    task = find_task_by_id(task_id)
    if task is None:
        return "Error: Task ID not found"

    tasks.remove(task)
    return task
```

### Step 3: Add CLI Integration Tests

Add to `tests/integration/test_cli.py`:

```python
class TestCliDeleteCommand:
    """Integration tests for CLI delete command."""

    def setup_method(self):
        clear_tasks()

    def test_delete_command_success(self):
        from src.cli.main import handle_command
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Test", "Description")
        result = handle_command("delete 1")
        assert result == "Task [1] deleted successfully."

    def test_delete_command_not_found(self):
        from src.cli.main import handle_command

        result = handle_command("delete 99")
        assert result == "Error: Task ID not found"

    def test_delete_command_invalid_id(self):
        from src.cli.main import handle_command

        result = handle_command("delete abc")
        assert result == "Error: Invalid task ID"

    def test_delete_command_no_args(self):
        from src.cli.main import handle_command

        result = handle_command("delete")
        assert result == "Error: Invalid task ID"

    def test_delete_not_in_view(self):
        from src.cli.main import handle_command
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Test", "Description")
        handle_command("delete 1")
        result = handle_command("view")
        assert result == "No tasks found."
```

### Step 4: Implement CLI Handler

Add to `src/cli/main.py`:

```python
def handle_delete_command(args):
    """
    Handle the 'delete' command.

    Args:
        args: List of arguments [id]

    Returns:
        str: Output message to display to user
    """
    if len(args) < 1:
        return "Error: Invalid task ID"

    try:
        task_id = int(args[0])
    except ValueError:
        return "Error: Invalid task ID"

    result = delete_task(task_id)

    if isinstance(result, str):
        return result

    return f"Task [{result['id']}] deleted successfully."
```

### Step 5: Register Command

In `handle_command()` function, add:

```python
elif command == "delete":
    return handle_delete_command(args)
```

### Step 6: Update Imports and Help

Update imports in `main.py`:
```python
from src.services.task_service import add_task, get_all_tasks, format_all_tasks, update_task, delete_task
```

Update help text in `main()`:
```python
print("Type 'delete <id>' to delete a task")
```

### Step 7: Run Tests

```bash
pytest tests/ -v
```

All tests should pass.

## Verification Checklist

- [ ] Unit tests for delete_task pass
- [ ] Integration tests for delete command pass
- [ ] Delete command appears in help text
- [ ] Deleted tasks don't appear in view
- [ ] Error messages match specification
