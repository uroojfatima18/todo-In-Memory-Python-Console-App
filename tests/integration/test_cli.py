# Integration tests for CLI with box-style menu UI
import pytest
from io import StringIO
from unittest.mock import patch
import sys
from src.services.task_service import clear_tasks, get_all_tasks, add_task


class TestCliAddCommand:
    """Integration tests for CLI add command with boxed UI."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_add_command_with_title_and_description(self, capsys):
        """Test add command creates task with title and description."""
        from src.cli.main import handle_add_command_interactive

        # Simulate user inputs: title, then description
        with patch('builtins.input', side_effect=['Buy groceries', 'Milk, eggs, bread']):
            handle_add_command_interactive()

        captured = capsys.readouterr()
        assert "Task added" in captured.out
        assert "Buy groceries" in captured.out

        # Verify task was created
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]['title'] == 'Buy groceries'
        assert tasks[0]['description'] == 'Milk, eggs, bread'

    def test_add_command_with_title_only(self, capsys):
        """Test add command creates task with title and empty description."""
        from src.cli.main import handle_add_command_interactive

        with patch('builtins.input', side_effect=['Call mom', '']):
            handle_add_command_interactive()

        captured = capsys.readouterr()
        assert "Task added" in captured.out
        assert "Call mom" in captured.out

        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]['title'] == 'Call mom'
        assert tasks[0]['description'] == ''

    def test_add_command_sequential_ids(self, capsys):
        """Test add command generates sequential IDs."""
        from src.cli.main import handle_add_command_interactive

        with patch('builtins.input', side_effect=['Task 1', '']):
            handle_add_command_interactive()
        with patch('builtins.input', side_effect=['Task 2', '']):
            handle_add_command_interactive()

        tasks = get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0]['id'] == 1
        assert tasks[1]['id'] == 2

    def test_add_command_empty_title_shows_error(self, capsys):
        """Test add command with empty title shows error."""
        from src.cli.main import handle_add_command_interactive

        with patch('builtins.input', side_effect=['', '']):
            handle_add_command_interactive()

        captured = capsys.readouterr()
        assert "cannot be empty" in captured.out.lower() or "error" in captured.out.lower()

        # Verify no task was created
        tasks = get_all_tasks()
        assert len(tasks) == 0

    def test_add_command_whitespace_title_shows_error(self, capsys):
        """Test add command with whitespace title shows error."""
        from src.cli.main import handle_add_command_interactive

        with patch('builtins.input', side_effect=['   ', '']):
            handle_add_command_interactive()

        captured = capsys.readouterr()
        assert "cannot be empty" in captured.out.lower() or "error" in captured.out.lower()

        tasks = get_all_tasks()
        assert len(tasks) == 0


class TestCliViewCommand:
    """Integration tests for CLI view command with boxed table."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_view_command_empty_list(self, capsys):
        """Test view command shows message when no tasks."""
        from src.cli.main import handle_view_command

        handle_view_command()

        captured = capsys.readouterr()
        assert "No tasks" in captured.out

    def test_view_command_with_tasks(self, capsys):
        """Test view command displays tasks in boxed table."""
        from src.cli.main import handle_view_command

        add_task("Task 1", "Description 1")
        add_task("Task 2", "Description 2")

        handle_view_command()

        captured = capsys.readouterr()
        assert "Task 1" in captured.out
        assert "Task 2" in captured.out
        assert "01" in captured.out  # 2-digit ID format
        assert "02" in captured.out


class TestCliCompleteCommand:
    """Integration tests for CLI mark complete command."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_complete_command_toggles_status(self, capsys):
        """Test complete command toggles task status."""
        from src.cli.main import handle_complete_command

        add_task("Task 1", "")

        with patch('builtins.input', side_effect=['1']):
            handle_complete_command()

        captured = capsys.readouterr()
        assert "complete" in captured.out.lower()

        tasks = get_all_tasks()
        assert tasks[0]['status'] == True

    def test_complete_command_invalid_id(self, capsys):
        """Test complete command with invalid ID shows error."""
        from src.cli.main import handle_complete_command

        with patch('builtins.input', side_effect=['999']):
            handle_complete_command()

        captured = capsys.readouterr()
        assert "not found" in captured.out.lower() or "error" in captured.out.lower()


class TestCliUpdateCommand:
    """Integration tests for CLI update command."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_update_command_title_and_description(self, capsys):
        """Test update command modifies task."""
        from src.cli.main import handle_update_command

        add_task("Original Title", "Original Desc")

        with patch('builtins.input', side_effect=['1', 'New Title', 'New Desc']):
            handle_update_command()

        captured = capsys.readouterr()
        assert "updated" in captured.out.lower() or "success" in captured.out.lower()

        tasks = get_all_tasks()
        assert tasks[0]['title'] == 'New Title'
        assert tasks[0]['description'] == 'New Desc'


class TestCliDeleteCommand:
    """Integration tests for CLI delete command."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_delete_command_removes_task(self, capsys):
        """Test delete command removes task."""
        from src.cli.main import handle_delete_command

        add_task("To Delete", "")

        with patch('builtins.input', side_effect=['1']):
            handle_delete_command()

        captured = capsys.readouterr()
        assert "deleted" in captured.out.lower() or "success" in captured.out.lower()

        tasks = get_all_tasks()
        assert len(tasks) == 0

    def test_delete_command_invalid_id(self, capsys):
        """Test delete command with invalid ID shows error."""
        from src.cli.main import handle_delete_command

        with patch('builtins.input', side_effect=['999']):
            handle_delete_command()

        captured = capsys.readouterr()
        assert "not found" in captured.out.lower() or "error" in captured.out.lower()


class TestMenuRendering:
    """Integration tests for menu rendering."""

    def setup_method(self):
        """Clear tasks before each test."""
        clear_tasks()

    def test_menu_displays_with_box_characters(self, capsys):
        """Test menu displays with Unicode box characters."""
        from src.cli.main import display_menu

        display_menu()

        captured = capsys.readouterr()
        assert "┌" in captured.out
        assert "┐" in captured.out
        assert "└" in captured.out
        assert "┘" in captured.out

    def test_menu_shows_status_counts(self, capsys):
        """Test menu shows correct task counts."""
        from src.cli.main import display_menu

        add_task("Task 1", "")
        add_task("Task 2", "")

        display_menu()

        captured = capsys.readouterr()
        assert "2 total" in captured.out
        assert "0 done" in captured.out
        assert "2 pending" in captured.out

    def test_menu_shows_all_options(self, capsys):
        """Test menu displays all 7 options."""
        from src.cli.main import display_menu

        display_menu()

        captured = capsys.readouterr()
        assert "Add Task" in captured.out
        assert "View Tasks" in captured.out
        assert "Mark Complete" in captured.out
        assert "Update Task" in captured.out
        assert "Delete Task" in captured.out
        assert "Help" in captured.out
        assert "Exit" in captured.out
