# src/cli/ui/__init__.py
"""
UI module for box-style CLI menu rendering.

This module provides utilities for rendering colored, boxed menus
and tables using ANSI escape codes and Unicode box-drawing characters.
"""

from src.cli.ui.colors import init_colors, colorize, CYAN, YELLOW, GREEN, RED, RESET
from src.cli.ui.box import draw_box, draw_horizontal_line
from src.cli.ui.menu import render_menu, render_status_bar, render_help
from src.cli.ui.table import render_task_table
from src.cli.ui.prompts import (
    get_menu_choice,
    render_input_prompt,
    get_input_with_prompt,
    print_success,
    print_error,
)

__all__ = [
    # Colors
    "init_colors",
    "colorize",
    "CYAN",
    "YELLOW",
    "GREEN",
    "RED",
    "RESET",
    # Box drawing
    "draw_box",
    "draw_horizontal_line",
    # Menu
    "render_menu",
    "render_status_bar",
    "render_help",
    # Table
    "render_task_table",
    # Prompts
    "get_menu_choice",
    "render_input_prompt",
    "get_input_with_prompt",
    "print_success",
    "print_error",
]
