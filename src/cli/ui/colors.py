# src/cli/ui/colors.py
"""ANSI color utilities for cross-platform terminal coloring."""

import os
import sys

# ANSI color escape codes
CYAN = "\033[36m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
RED = "\033[31m"
MAGENTA = "\033[35m"
RESET = "\033[0m"


def init_colors():
    """
    Initialize ANSI color support for Windows terminals.

    On Windows 10+, this enables Virtual Terminal Processing
    which allows ANSI escape codes to work in cmd.exe and PowerShell.

    Returns:
        None
    """
    if sys.platform == "win32":
        # Enable ANSI escape sequence processing on Windows
        os.system("")


def colorize(text, color):
    """
    Wrap text with ANSI color codes.

    Args:
        text: The string to colorize
        color: An ANSI color code constant (CYAN, YELLOW, GREEN, RED)

    Returns:
        str: The text wrapped with color and reset codes
    """
    return f"{color}{text}{RESET}"
