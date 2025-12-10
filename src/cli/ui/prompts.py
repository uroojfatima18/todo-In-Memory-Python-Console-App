# src/cli/ui/prompts.py
"""Input prompt utilities for the box-style CLI."""

from src.cli.ui.colors import colorize, CYAN, GREEN, RED
from src.cli.ui.box import (
    TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT,
    VERTICAL, draw_horizontal_line
)


def get_menu_choice():
    """
    Get menu choice from user (1-7).

    Validates that input is a number between 1 and 7.
    Returns 7 (exit) on EOF or KeyboardInterrupt.

    Returns:
        int: The selected menu option (1-7)
    """
    while True:
        try:
            choice = input("Select option (1-7) > ").strip()
            num = int(choice)
            if 1 <= num <= 7:
                return num
            print_error("Invalid option. Enter 1-7.")
        except ValueError:
            print_error("Invalid input. Enter a number 1-7.")
        except (EOFError, KeyboardInterrupt):
            print()  # Newline for clean exit
            return 7  # Exit


def render_input_prompt(label):
    """
    Render a boxed input prompt.

    Args:
        label: The prompt label to display

    Returns:
        str: The formatted prompt box
    """
    width = max(len(label) + 4, 40)
    inner = width - 2

    lines = []
    lines.append(colorize(f"{TOP_LEFT}{draw_horizontal_line(inner)}{TOP_RIGHT}", CYAN))
    padded_label = f"  {label}".ljust(inner)
    lines.append(colorize(VERTICAL, CYAN) + padded_label + colorize(VERTICAL, CYAN))
    lines.append(colorize(f"{BOTTOM_LEFT}{draw_horizontal_line(inner)}{BOTTOM_RIGHT}", CYAN))

    return "\n".join(lines)


def get_input_with_prompt(label):
    """
    Display a boxed prompt and get user input.

    Args:
        label: The prompt label to display

    Returns:
        str: User input (stripped), or None on EOF/interrupt
    """
    print(render_input_prompt(label))
    try:
        return input("> ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None


def print_success(message):
    """
    Print a success message in green.

    Args:
        message: The success message to display
    """
    print(colorize(f"✓ {message}", GREEN))


def print_error(message):
    """
    Print an error message in red.

    Args:
        message: The error message to display
    """
    print(colorize(f"✗ {message}", RED))
