# src/cli/ui/table.py
"""Task table rendering utilities."""

from src.cli.ui.colors import colorize, MAGENTA, YELLOW
from src.cli.ui.box import (
    TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT,
    HORIZONTAL, VERTICAL, LEFT_T, RIGHT_T, TOP_T, BOTTOM_T, CROSS,
    draw_horizontal_line
)

# Table layout constants
TABLE_WIDTH = 55
ID_WIDTH = 5
TITLE_WIDTH = 15
DESC_WIDTH = TABLE_WIDTH - ID_WIDTH - TITLE_WIDTH - 6  # 6 for borders/separators


def render_task_table(tasks):
    """
    Render tasks in a boxed table format.

    Args:
        tasks: List of task dictionaries with id, title, description, status

    Returns:
        str: The formatted table
    """
    if not tasks:
        return render_empty_message()

    lines = []
    inner_width = TABLE_WIDTH - 2

    # Title
    title = "Task List"
    title_padded = title.center(inner_width)

    # Top border
    lines.append(colorize(f"{TOP_LEFT}{draw_horizontal_line(inner_width)}{TOP_RIGHT}", MAGENTA))

    # Title row
    lines.append(colorize(VERTICAL, MAGENTA) + colorize(title_padded, YELLOW) + colorize(VERTICAL, MAGENTA))

    # Separator with column dividers
    sep = f"{LEFT_T}{draw_horizontal_line(ID_WIDTH)}{TOP_T}{draw_horizontal_line(TITLE_WIDTH)}{TOP_T}{draw_horizontal_line(DESC_WIDTH)}{RIGHT_T}"
    lines.append(colorize(sep, MAGENTA))

    # Column headers
    id_header = "ID".center(ID_WIDTH)
    title_header = "Title".center(TITLE_WIDTH)
    desc_header = "Description".center(DESC_WIDTH)
    header_line = (
        colorize(VERTICAL, MAGENTA) + colorize(id_header, YELLOW) +
        colorize(VERTICAL, MAGENTA) + colorize(title_header, YELLOW) +
        colorize(VERTICAL, MAGENTA) + colorize(desc_header, YELLOW) +
        colorize(VERTICAL, MAGENTA)
    )
    lines.append(header_line)

    # Separator after headers
    sep = f"{LEFT_T}{draw_horizontal_line(ID_WIDTH)}{CROSS}{draw_horizontal_line(TITLE_WIDTH)}{CROSS}{draw_horizontal_line(DESC_WIDTH)}{RIGHT_T}"
    lines.append(colorize(sep, MAGENTA))

    # Task rows
    for task in tasks:
        task_id = f"{task['id']:02d}".center(ID_WIDTH)
        title_val = task['title'][:TITLE_WIDTH].ljust(TITLE_WIDTH)
        desc_val = task['description'][:DESC_WIDTH].ljust(DESC_WIDTH) if task['description'] else "".ljust(DESC_WIDTH)

        row = (
            colorize(VERTICAL, MAGENTA) + task_id +
            colorize(VERTICAL, MAGENTA) + title_val +
            colorize(VERTICAL, MAGENTA) + desc_val +
            colorize(VERTICAL, MAGENTA)
        )
        lines.append(row)

    # Bottom border with column dividers
    bottom = f"{BOTTOM_LEFT}{draw_horizontal_line(ID_WIDTH)}{BOTTOM_T}{draw_horizontal_line(TITLE_WIDTH)}{BOTTOM_T}{draw_horizontal_line(DESC_WIDTH)}{BOTTOM_RIGHT}"
    lines.append(colorize(bottom, MAGENTA))

    return "\n".join(lines)


def render_empty_message():
    """
    Render an empty task list message in a box.

    Returns:
        str: The formatted empty message
    """
    lines = []
    inner_width = TABLE_WIDTH - 2

    # Top border
    lines.append(colorize(f"{TOP_LEFT}{draw_horizontal_line(inner_width)}{TOP_RIGHT}", MAGENTA))

    # Empty message
    message = "No tasks found. Use option 1 to add a task."
    padded = message.center(inner_width)
    lines.append(colorize(VERTICAL, MAGENTA) + padded + colorize(VERTICAL, MAGENTA))

    # Bottom border
    lines.append(colorize(f"{BOTTOM_LEFT}{draw_horizontal_line(inner_width)}{BOTTOM_RIGHT}", MAGENTA))

    return "\n".join(lines)
