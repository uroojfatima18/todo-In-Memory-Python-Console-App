# tests/unit/test_ui/test_menu.py
"""Tests for menu rendering utilities."""

import pytest


class TestRenderStatusBar:
    """Test status bar rendering."""

    def test_render_status_bar_empty(self):
        """Status bar should show zero counts when no tasks."""
        from src.cli.ui.menu import render_status_bar
        result = render_status_bar(0, 0, 0)
        assert "0 total" in result
        assert "0 done" in result
        assert "0 pending" in result

    def test_render_status_bar_with_counts(self):
        """Status bar should show correct counts."""
        from src.cli.ui.menu import render_status_bar
        result = render_status_bar(5, 2, 3)
        assert "5 total" in result
        assert "2 done" in result
        assert "3 pending" in result


class TestRenderMenuTable:
    """Test menu table rendering."""

    def test_render_menu_table_has_header(self):
        """Menu table should have title header."""
        from src.cli.ui.menu import render_menu_table
        result = render_menu_table()
        assert "Todo Task Manager" in result

    def test_render_menu_table_has_all_options(self):
        """Menu table should include all 7 options."""
        from src.cli.ui.menu import render_menu_table
        result = render_menu_table()
        assert "Add Task" in result
        assert "View Tasks" in result
        assert "Mark Complete" in result
        assert "Update Task" in result
        assert "Delete Task" in result
        assert "Help" in result
        assert "Exit" in result

    def test_render_menu_table_has_numbers(self):
        """Menu table should have option numbers 1-7."""
        from src.cli.ui.menu import render_menu_table
        result = render_menu_table()
        for i in range(1, 8):
            assert str(i) in result

    def test_render_menu_table_has_box_chars(self):
        """Menu table should use Unicode box characters."""
        from src.cli.ui.menu import render_menu_table
        result = render_menu_table()
        assert "┌" in result
        assert "┐" in result
        assert "└" in result
        assert "┘" in result
        assert "│" in result
        assert "─" in result


class TestRenderMenu:
    """Test full menu rendering."""

    def test_render_menu_includes_status_bar(self):
        """Full menu should include status bar."""
        from src.cli.ui.menu import render_menu
        result = render_menu(5, 2, 3)
        assert "5 total" in result
        assert "2 done" in result
        assert "3 pending" in result

    def test_render_menu_includes_all_options(self):
        """Full menu should include all options."""
        from src.cli.ui.menu import render_menu
        result = render_menu(0, 0, 0)
        assert "Add Task" in result
        assert "Exit" in result


class TestRenderHelp:
    """Test help rendering."""

    def test_render_help_has_box_frame(self):
        """Help should be rendered in a box."""
        from src.cli.ui.menu import render_help
        result = render_help()
        assert "┌" in result
        assert "┘" in result

    def test_render_help_has_title(self):
        """Help should have a title."""
        from src.cli.ui.menu import render_help
        result = render_help()
        assert "Help" in result

    def test_render_help_describes_options(self):
        """Help should describe what each option does."""
        from src.cli.ui.menu import render_help
        result = render_help()
        # Should mention key operations
        assert "Add" in result or "add" in result
        assert "View" in result or "view" in result
