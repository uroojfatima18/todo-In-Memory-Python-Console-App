# Unit tests for Task Service
import pytest
from src.services.task_service import (
    tasks,
    clear_tasks,
    get_all_tasks,
)


class TestAddTask:
    """Tests for add_task function (User Story 1)."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_add_task_returns_task_with_auto_incremented_id(self):
        """T015: Test add_task returns task with auto-incremented ID."""
        from src.services.task_service import add_task

        task = add_task("Buy groceries", "Milk, eggs")

        assert task["id"] == 1
        assert task["title"] == "Buy groceries"
        assert task["description"] == "Milk, eggs"

    def test_add_task_appends_task_to_storage_list(self):
        """T016: Test add_task appends task to storage list."""
        from src.services.task_service import add_task

        add_task("First task", "Description 1")

        all_tasks = get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0]["title"] == "First task"

    def test_sequential_id_generation(self):
        """T017: Test sequential ID generation (1, 2, 3...)."""
        from src.services.task_service import add_task

        task1 = add_task("Task 1", "")
        task2 = add_task("Task 2", "")
        task3 = add_task("Task 3", "")

        assert task1["id"] == 1
        assert task2["id"] == 2
        assert task3["id"] == 3

    def test_add_task_with_empty_description(self):
        """Test add_task with empty description."""
        from src.services.task_service import add_task

        task = add_task("Task with no description", "")

        assert task["description"] == ""


class TestValidateTitle:
    """Tests for validate_title function (User Story 2)."""

    def test_validate_title_returns_false_for_empty_string(self):
        """T024: Test validate_title returns False for empty string."""
        from src.services.task_service import validate_title

        assert validate_title("") is False

    def test_validate_title_returns_false_for_whitespace_only(self):
        """T025: Test validate_title returns False for whitespace-only string."""
        from src.services.task_service import validate_title

        assert validate_title("   ") is False
        assert validate_title("\t\n") is False

    def test_validate_title_returns_true_for_valid_title(self):
        """T026: Test validate_title returns True for valid title."""
        from src.services.task_service import validate_title

        assert validate_title("Buy groceries") is True
        assert validate_title("a") is True

    def test_add_task_raises_error_for_empty_title(self):
        """T027: Test add_task raises/returns error for empty title."""
        from src.services.task_service import add_task

        result = add_task("", "Some description")

        assert result is None or (isinstance(result, dict) and "error" in result)


class TestFormatTask:
    """Tests for format_task function (View Tasks Feature)."""

    def test_format_task_complete(self):
        """Test format_task with a complete task (all fields populated)."""
        from src.services.task_service import format_task

        task = {"id": 1, "title": "Buy groceries", "description": "Milk, eggs", "status": False}
        result = format_task(task)
        assert result == "[1] Title: Buy groceries | Description: Milk, eggs | Status: Incomplete"

    def test_format_task_empty_description(self):
        """Test format_task with empty description."""
        from src.services.task_service import format_task

        task = {"id": 2, "title": "Quick task", "description": "", "status": False}
        result = format_task(task)
        assert result == "[2] Title: Quick task | Description:  | Status: Incomplete"

    def test_format_task_complete_status(self):
        """Test format_task with status=True."""
        from src.services.task_service import format_task

        task = {"id": 3, "title": "Done task", "description": "Finished", "status": True}
        result = format_task(task)
        assert result == "[3] Title: Done task | Description: Finished | Status: Complete"


class TestFormatAllTasks:
    """Tests for format_all_tasks function (View Tasks Feature)."""

    def test_format_all_tasks_empty(self):
        """Test format_all_tasks with empty list."""
        from src.services.task_service import format_all_tasks

        result = format_all_tasks([])
        assert result == "No tasks found."

    def test_format_all_tasks_multiple(self):
        """Test format_all_tasks with multiple tasks."""
        from src.services.task_service import format_all_tasks

        tasks = [
            {"id": 1, "title": "Task 1", "description": "First", "status": False},
            {"id": 2, "title": "Task 2", "description": "Second", "status": True}
        ]
        result = format_all_tasks(tasks)
        expected = "[1] Title: Task 1 | Description: First | Status: Incomplete\n[2] Title: Task 2 | Description: Second | Status: Complete"
        assert result == expected


class TestGetAllTasks:
    """Tests for get_all_tasks function (View Tasks Feature)."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_get_all_tasks_returns_list(self):
        """Test get_all_tasks returns the tasks list."""
        from src.services.task_service import add_task

        add_task("Test", "Description")
        result = get_all_tasks()
        assert len(result) == 1
        assert result[0]["title"] == "Test"


class TestFindTaskById:
    """Tests for find_task_by_id function (Update Task Feature)."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_find_task_by_id_returns_task(self):
        """T001: Test find_task_by_id returns task when ID exists."""
        from src.services.task_service import add_task, find_task_by_id
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Test", "Description")
        result = find_task_by_id(1)
        assert result is not None
        assert result["id"] == 1
        assert result["title"] == "Test"

    def test_find_task_by_id_returns_none(self):
        """T003: Test find_task_by_id returns None when ID not found."""
        from src.services.task_service import find_task_by_id

        result = find_task_by_id(99)
        assert result is None


class TestUpdateTask:
    """Tests for update_task function (Update Task Feature)."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_update_task_both_fields(self):
        """T005: Test update_task with both title and description."""
        from src.services.task_service import add_task, update_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Original", "Original desc")
        result = update_task(1, "Updated Title", "Updated Description")
        assert isinstance(result, dict)
        assert result["title"] == "Updated Title"
        assert result["description"] == "Updated Description"
        assert result["id"] == 1
        assert result["status"] == False

    def test_update_task_title_only(self):
        """T011: Test update_task with only title."""
        from src.services.task_service import add_task, update_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Original", "Keep this description")
        result = update_task(1, "New Title", "")
        assert result["title"] == "New Title"
        assert result["description"] == "Keep this description"

    def test_update_task_description_only(self):
        """T015: Test update_task with only description."""
        from src.services.task_service import add_task, update_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Keep this title", "Original")
        result = update_task(1, "", "New Description")
        assert result["title"] == "Keep this title"
        assert result["description"] == "New Description"

    def test_update_whitespace_title_keeps_original(self):
        """T013: Test whitespace-only title keeps original."""
        from src.services.task_service import add_task, update_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Original Title", "Desc")
        result = update_task(1, "   ", "New Desc")
        assert result["title"] == "Original Title"
        assert result["description"] == "New Desc"

    def test_update_whitespace_description_keeps_original(self):
        """T017: Test whitespace-only description keeps original."""
        from src.services.task_service import add_task, update_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Title", "Original Desc")
        result = update_task(1, "New Title", "   ")
        assert result["title"] == "New Title"
        assert result["description"] == "Original Desc"

    def test_update_task_not_found(self):
        """T019: Test update_task with non-existent ID."""
        from src.services.task_service import update_task

        result = update_task(99, "Title", "Desc")
        assert result == "Error: Task ID not found"

    def test_update_task_nothing_to_update(self):
        """T021: Test update_task with both fields empty."""
        from src.services.task_service import add_task, update_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Title", "Desc")
        result = update_task(1, "", "")
        assert result == "Error: Nothing to update"

    def test_update_preserves_id_and_status(self):
        """T014/T018: Test update preserves ID and status."""
        from src.services.task_service import add_task, update_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Original", "Desc")
        result = update_task(1, "New Title", "")
        assert result["id"] == 1
        assert result["status"] == False


class TestDeleteTask:
    """Tests for delete_task function (Delete Task Feature)."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_delete_task_returns_deleted_task(self):
        """T001: Test delete_task returns the deleted task."""
        from src.services.task_service import add_task, delete_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Test Task", "Description")
        result = delete_task(1)
        assert isinstance(result, dict)
        assert result["id"] == 1
        assert result["title"] == "Test Task"

    def test_delete_task_removes_from_list(self):
        """T002: Test delete_task removes task from get_all_tasks."""
        from src.services.task_service import add_task, delete_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Task 1", "")
        add_task("Task 2", "")
        delete_task(1)
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["id"] == 2

    def test_delete_preserves_other_tasks(self):
        """T004: Test delete only removes target task, preserves others."""
        from src.services.task_service import add_task, delete_task
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("First", "Desc 1")
        add_task("Second", "Desc 2")
        add_task("Third", "Desc 3")
        delete_task(2)
        tasks = get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0]["title"] == "First"
        assert tasks[1]["title"] == "Third"

    def test_delete_task_not_found(self):
        """T011: Test delete_task with non-existent ID returns error."""
        from src.services.task_service import delete_task

        result = delete_task(99)
        assert result == "Error: Task ID not found"


class TestToggleTaskStatus:
    """Tests for toggle_task_status function (Mark Complete Feature)."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_toggle_task_status_false_to_true(self):
        """T001: Test toggle_task_status toggles status from False to True."""
        from src.services.task_service import add_task, toggle_task_status
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Test Task", "Description")
        result = toggle_task_status(1)
        assert isinstance(result, dict)
        assert result["status"] is True

    def test_toggle_task_status_preserves_other_fields(self):
        """T003: Test toggle_task_status preserves ID, title, description."""
        from src.services.task_service import add_task, toggle_task_status
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Original Title", "Original Description")
        result = toggle_task_status(1)
        assert result["id"] == 1
        assert result["title"] == "Original Title"
        assert result["description"] == "Original Description"

    def test_toggle_task_status_true_to_false(self):
        """T011: Test toggle_task_status toggles status from True to False."""
        from src.services.task_service import add_task, toggle_task_status
        from src.lib.id_generator import reset_id_generator

        reset_id_generator()
        add_task("Test Task", "Description")
        toggle_task_status(1)  # False -> True
        result = toggle_task_status(1)  # True -> False
        assert result["status"] is False

    def test_toggle_task_status_not_found(self):
        """T015: Test toggle_task_status with non-existent ID returns error."""
        from src.services.task_service import toggle_task_status

        result = toggle_task_status(99)
        assert result == "Error: Task ID not found"
