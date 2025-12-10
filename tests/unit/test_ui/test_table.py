# tests/unit/test_ui/test_table.py
"""Tests for task table rendering."""

import pytest


class TestRenderTaskTable:
    """Test task table rendering."""

    def test_render_task_table_with_tasks(self):
        """render_task_table should display tasks in a table."""
        from src.cli.ui.table import render_task_table
        tasks = [
            {"id": 1, "title": "Task 1", "description": "Desc 1", "status": False},
            {"id": 2, "title": "Task 2", "description": "Desc 2", "status": True},
        ]
        result = render_task_table(tasks)
        assert "Task 1" in result
        assert "Task 2" in result
        assert "01" in result  # 2-digit ID format
        assert "02" in result

    def test_render_task_table_two_digit_id_format(self):
        """render_task_table should format IDs as 2 digits."""
        from src.cli.ui.table import render_task_table
        tasks = [
            {"id": 5, "title": "Task", "description": "", "status": False},
        ]
        result = render_task_table(tasks)
        assert "05" in result

    def test_render_task_table_has_header(self):
        """render_task_table should have Task List header."""
        from src.cli.ui.table import render_task_table
        tasks = [
            {"id": 1, "title": "Test", "description": "Desc", "status": False},
        ]
        result = render_task_table(tasks)
        assert "Task List" in result

    def test_render_task_table_has_column_headers(self):
        """render_task_table should have ID, Title, Description columns."""
        from src.cli.ui.table import render_task_table
        tasks = [
            {"id": 1, "title": "Test", "description": "Desc", "status": False},
        ]
        result = render_task_table(tasks)
        assert "ID" in result
        assert "Title" in result
        assert "Description" in result

    def test_render_task_table_has_box_chars(self):
        """render_task_table should use box drawing characters."""
        from src.cli.ui.table import render_task_table
        tasks = [
            {"id": 1, "title": "Test", "description": "Desc", "status": False},
        ]
        result = render_task_table(tasks)
        assert "┌" in result
        assert "┘" in result
        assert "│" in result

    def test_render_task_table_truncates_long_title(self):
        """render_task_table should truncate titles longer than 15 chars."""
        from src.cli.ui.table import render_task_table
        tasks = [
            {"id": 1, "title": "A" * 30, "description": "", "status": False},
        ]
        result = render_task_table(tasks)
        # Should truncate - not show full 30 A's
        assert "A" * 30 not in result


class TestRenderEmptyMessage:
    """Test empty task list message."""

    def test_render_task_table_empty_message(self):
        """render_task_table should show message when no tasks."""
        from src.cli.ui.table import render_task_table
        result = render_task_table([])
        assert "No tasks" in result or "empty" in result.lower()

    def test_render_task_table_empty_has_box(self):
        """Empty message should still be in a box."""
        from src.cli.ui.table import render_task_table
        result = render_task_table([])
        assert "┌" in result
        assert "┘" in result
