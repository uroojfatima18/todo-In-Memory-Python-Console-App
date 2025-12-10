# tests/unit/test_ui/test_colors.py
"""Tests for ANSI color utilities."""

import pytest


class TestColorConstants:
    """Test ANSI color constant definitions."""

    def test_cyan_constant_defined(self):
        """CYAN constant should be ANSI cyan escape code."""
        from src.cli.ui.colors import CYAN
        assert CYAN == "\033[36m"

    def test_yellow_constant_defined(self):
        """YELLOW constant should be ANSI yellow escape code."""
        from src.cli.ui.colors import YELLOW
        assert YELLOW == "\033[33m"

    def test_green_constant_defined(self):
        """GREEN constant should be ANSI green escape code."""
        from src.cli.ui.colors import GREEN
        assert GREEN == "\033[32m"

    def test_red_constant_defined(self):
        """RED constant should be ANSI red escape code."""
        from src.cli.ui.colors import RED
        assert RED == "\033[31m"

    def test_reset_constant_defined(self):
        """RESET constant should be ANSI reset escape code."""
        from src.cli.ui.colors import RESET
        assert RESET == "\033[0m"


class TestColorize:
    """Test colorize helper function."""

    def test_colorize_with_cyan(self):
        """colorize should wrap text with color and reset codes."""
        from src.cli.ui.colors import colorize, CYAN, RESET
        result = colorize("Hello", CYAN)
        assert result == f"{CYAN}Hello{RESET}"

    def test_colorize_with_yellow(self):
        """colorize should work with yellow color."""
        from src.cli.ui.colors import colorize, YELLOW, RESET
        result = colorize("Warning", YELLOW)
        assert result == f"{YELLOW}Warning{RESET}"

    def test_colorize_with_green(self):
        """colorize should work with green color."""
        from src.cli.ui.colors import colorize, GREEN, RESET
        result = colorize("Success", GREEN)
        assert result == f"{GREEN}Success{RESET}"

    def test_colorize_with_red(self):
        """colorize should work with red color."""
        from src.cli.ui.colors import colorize, RED, RESET
        result = colorize("Error", RED)
        assert result == f"{RED}Error{RESET}"

    def test_colorize_empty_string(self):
        """colorize should handle empty string."""
        from src.cli.ui.colors import colorize, CYAN, RESET
        result = colorize("", CYAN)
        assert result == f"{CYAN}{RESET}"


class TestInitColors:
    """Test color initialization for Windows ANSI support."""

    def test_init_colors_returns_none(self):
        """init_colors should execute without errors."""
        from src.cli.ui.colors import init_colors
        # Should not raise any exception
        result = init_colors()
        assert result is None
