# src/cli/ui/menu.py
"""Menu rendering utilities for the box-style CLI menu."""

from src.cli.ui.colors import colorize, CYAN, YELLOW
from src.cli.ui.box import (
    TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT,
    HORIZONTAL, VERTICAL, LEFT_T, RIGHT_T,
    draw_horizontal_line, draw_separator, draw_row
)

# Menu constants
BOX_WIDTH = 55
INNER_WIDTH = BOX_WIDTH - 2

# Menu options
MENU_OPTIONS = [
    ("1", "Add Task", "Create a new task"),
    ("2", "View Tasks", "Display all tasks"),
    ("3", "Mark Complete", "Toggle task completion"),
    ("4", "Update Task", "Modify task details"),
    ("5", "Delete Task", "Remove a task"),
    ("6", "Help", "Show help information"),
    ("7", "Exit", "Close the application"),
]


def render_status_bar(total, done, pending):
    """
    Render the status bar with task counts.

    Args:
        total: Total number of tasks
        done: Number of completed tasks
        pending: Number of pending tasks

    Returns:
        str: Formatted status bar line
    """
    status_text = f"Status: {total} total | {done} done | {pending} pending"
    return f"  {status_text}"


def render_menu_table():
    """
    Render the menu table with all options.

    Returns:
        str: The formatted menu table
    """
    lines = []

    # Column widths (adjusted for inner width)
    no_width = 5
    option_width = 15
    desc_width = INNER_WIDTH - no_width - option_width - 4  # 4 for separators

    # Title
    title = "Todo Task Manager"
    title_padded = title.center(INNER_WIDTH)

    # Top border
    lines.append(colorize(f"{TOP_LEFT}{draw_horizontal_line(INNER_WIDTH)}{TOP_RIGHT}", CYAN))

    # Title row
    lines.append(colorize(f"{VERTICAL}", CYAN) + colorize(title_padded, YELLOW) + colorize(f"{VERTICAL}", CYAN))

    # Separator after title
    lines.append(colorize(f"{LEFT_T}{draw_horizontal_line(INNER_WIDTH)}{RIGHT_T}", CYAN))

    # Placeholder for status bar (inserted dynamically via render_menu)
    lines.append("{STATUS_BAR}")

    # Separator after status
    lines.append(colorize(f"{LEFT_T}{draw_horizontal_line(INNER_WIDTH)}{RIGHT_T}", CYAN))

    # Column headers
    header_no = "No".center(no_width)
    header_option = "Option".center(option_width)
    header_desc = "Description".center(desc_width)
    header_line = colorize(VERTICAL, CYAN) + colorize(f"{header_no}", YELLOW) + \
                  colorize(VERTICAL, CYAN) + colorize(f"{header_option}", YELLOW) + \
                  colorize(VERTICAL, CYAN) + colorize(f"{header_desc}", YELLOW) + \
                  colorize(VERTICAL, CYAN)
    lines.append(header_line)

    # Separator after headers
    lines.append(colorize(f"{LEFT_T}{draw_horizontal_line(no_width)}{LEFT_T[0]}{draw_horizontal_line(option_width)}{LEFT_T[0]}{draw_horizontal_line(desc_width)}{RIGHT_T}", CYAN).replace("├", "┼"))

    # Menu options
    for num, option, desc in MENU_OPTIONS:
        no_cell = num.center(no_width)
        option_cell = option.ljust(option_width)[:option_width]
        desc_cell = desc.ljust(desc_width)[:desc_width]
        row = colorize(VERTICAL, CYAN) + f"{no_cell}" + \
              colorize(VERTICAL, CYAN) + f"{option_cell}" + \
              colorize(VERTICAL, CYAN) + f"{desc_cell}" + \
              colorize(VERTICAL, CYAN)
        lines.append(row)

    # Bottom border
    bottom_sep = f"{BOTTOM_LEFT}{draw_horizontal_line(no_width)}{BOTTOM_LEFT[0]}{draw_horizontal_line(option_width)}{BOTTOM_LEFT[0]}{draw_horizontal_line(desc_width)}{BOTTOM_RIGHT}"
    # Fix the junctions
    bottom_sep = bottom_sep.replace("└└", "┴").replace("└", "┴", 1)
    bottom_sep = f"{BOTTOM_LEFT}{draw_horizontal_line(no_width)}┴{draw_horizontal_line(option_width)}┴{draw_horizontal_line(desc_width)}{BOTTOM_RIGHT}"
    lines.append(colorize(bottom_sep, CYAN))

    return "\n".join(lines)


def render_menu(total=0, done=0, pending=0):
    """
    Render the full menu with status bar.

    Args:
        total: Total number of tasks
        done: Number of completed tasks
        pending: Number of pending tasks

    Returns:
        str: The complete menu ready for display
    """
    menu = render_menu_table()

    # Insert status bar
    status_content = render_status_bar(total, done, pending)
    status_padded = status_content.ljust(INNER_WIDTH)
    status_line = colorize(VERTICAL, CYAN) + status_padded + colorize(VERTICAL, CYAN)

    menu = menu.replace("{STATUS_BAR}", status_line)

    return menu


def render_help():
    """
    Render help information in a boxed format.

    Returns:
        str: Help content in a styled box
    """
    lines = []

    help_width = 50
    inner = help_width - 2

    # Help content
    help_lines = [
        "Help - Todo Task Manager",
        "",
        "1. Add Task    - Create a new task with title",
        "               and optional description",
        "2. View Tasks  - Display all tasks in a table",
        "3. Mark Complete - Toggle task done/pending",
        "4. Update Task - Modify task title or description",
        "5. Delete Task - Remove a task by ID",
        "6. Help        - Show this help information",
        "7. Exit        - Close the application",
        "",
        "Enter a number (1-7) to select an option.",
    ]

    # Top border
    lines.append(colorize(f"{TOP_LEFT}{draw_horizontal_line(inner)}{TOP_RIGHT}", CYAN))

    # Help content lines
    for line in help_lines:
        padded = line.ljust(inner)[:inner]
        lines.append(colorize(VERTICAL, CYAN) + padded + colorize(VERTICAL, CYAN))

    # Bottom border
    lines.append(colorize(f"{BOTTOM_LEFT}{draw_horizontal_line(inner)}{BOTTOM_RIGHT}", CYAN))

    return "\n".join(lines)
