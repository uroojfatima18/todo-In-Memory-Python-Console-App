# tests/unit/test_ui/test_prompts.py
"""Tests for input prompt utilities."""

import pytest
from unittest.mock import patch


class TestGetMenuChoice:
    """Test menu choice input validation."""

    def test_get_menu_choice_valid_input_1(self):
        """get_menu_choice should accept 1."""
        from src.cli.ui.prompts import get_menu_choice
        with patch('builtins.input', return_value='1'):
            result = get_menu_choice()
        assert result == 1

    def test_get_menu_choice_valid_input_7(self):
        """get_menu_choice should accept 7."""
        from src.cli.ui.prompts import get_menu_choice
        with patch('builtins.input', return_value='7'):
            result = get_menu_choice()
        assert result == 7

    def test_get_menu_choice_valid_with_whitespace(self):
        """get_menu_choice should handle whitespace around number."""
        from src.cli.ui.prompts import get_menu_choice
        with patch('builtins.input', return_value='  3  '):
            result = get_menu_choice()
        assert result == 3

    def test_get_menu_choice_invalid_then_valid(self, capsys):
        """get_menu_choice should reject invalid input, accept valid on retry."""
        from src.cli.ui.prompts import get_menu_choice
        with patch('builtins.input', side_effect=['abc', '5']):
            result = get_menu_choice()
        assert result == 5
        captured = capsys.readouterr()
        assert "Error" in captured.out or "Invalid" in captured.out

    def test_get_menu_choice_out_of_range_then_valid(self, capsys):
        """get_menu_choice should reject 0 and 8, accept valid on retry."""
        from src.cli.ui.prompts import get_menu_choice
        with patch('builtins.input', side_effect=['0', '8', '4']):
            result = get_menu_choice()
        assert result == 4

    def test_get_menu_choice_eof_returns_7(self):
        """get_menu_choice should return 7 (exit) on EOF."""
        from src.cli.ui.prompts import get_menu_choice
        with patch('builtins.input', side_effect=EOFError):
            result = get_menu_choice()
        assert result == 7

    def test_get_menu_choice_keyboard_interrupt_returns_7(self):
        """get_menu_choice should return 7 (exit) on Ctrl+C."""
        from src.cli.ui.prompts import get_menu_choice
        with patch('builtins.input', side_effect=KeyboardInterrupt):
            result = get_menu_choice()
        assert result == 7


class TestRenderInputPrompt:
    """Test boxed input prompt rendering."""

    def test_render_input_prompt_contains_label(self):
        """render_input_prompt should display the label."""
        from src.cli.ui.prompts import render_input_prompt
        result = render_input_prompt("Enter task title:")
        assert "Enter task title:" in result

    def test_render_input_prompt_has_box_chars(self):
        """render_input_prompt should use box characters."""
        from src.cli.ui.prompts import render_input_prompt
        result = render_input_prompt("Test label")
        assert "┌" in result or "│" in result


class TestPrintSuccess:
    """Test success message formatting."""

    def test_print_success_contains_message(self, capsys):
        """print_success should print the message."""
        from src.cli.ui.prompts import print_success
        print_success("Task added successfully")
        captured = capsys.readouterr()
        assert "Task added successfully" in captured.out

    def test_print_success_has_green_color(self, capsys):
        """print_success should use green ANSI code."""
        from src.cli.ui.prompts import print_success
        from src.cli.ui.colors import GREEN
        print_success("Success!")
        captured = capsys.readouterr()
        assert GREEN in captured.out


class TestPrintError:
    """Test error message formatting."""

    def test_print_error_contains_message(self, capsys):
        """print_error should print the message."""
        from src.cli.ui.prompts import print_error
        print_error("Invalid input")
        captured = capsys.readouterr()
        assert "Invalid input" in captured.out

    def test_print_error_has_red_color(self, capsys):
        """print_error should use red ANSI code."""
        from src.cli.ui.prompts import print_error
        from src.cli.ui.colors import RED
        print_error("Error!")
        captured = capsys.readouterr()
        assert RED in captured.out
