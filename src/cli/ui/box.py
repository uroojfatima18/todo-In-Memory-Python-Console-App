# src/cli/ui/box.py
"""Box drawing utilities using Unicode characters."""

# Box drawing characters (Unicode U+2500 series)
TOP_LEFT = "┌"
TOP_RIGHT = "┐"
BOTTOM_LEFT = "└"
BOTTOM_RIGHT = "┘"
HORIZONTAL = "─"
VERTICAL = "│"
LEFT_T = "├"
RIGHT_T = "┤"
TOP_T = "┬"
BOTTOM_T = "┴"
CROSS = "┼"


def draw_horizontal_line(width):
    """
    Draw a horizontal line of specified width.

    Args:
        width: Number of horizontal characters

    Returns:
        str: A string of horizontal line characters
    """
    return HORIZONTAL * width


def draw_box(content, width):
    """
    Draw a box around text content.

    Args:
        content: Text content (can be multiline with \\n)
        width: Total width of the box including borders

    Returns:
        str: The boxed content as a multiline string
    """
    inner_width = width - 2  # Account for left and right borders
    lines = content.split("\n")

    result = []
    # Top border
    result.append(f"{TOP_LEFT}{draw_horizontal_line(inner_width)}{TOP_RIGHT}")

    # Content lines
    for line in lines:
        padded = line.ljust(inner_width)[:inner_width]
        result.append(f"{VERTICAL}{padded}{VERTICAL}")

    # Bottom border
    result.append(f"{BOTTOM_LEFT}{draw_horizontal_line(inner_width)}{BOTTOM_RIGHT}")

    return "\n".join(result)


def draw_row(columns, widths):
    """
    Draw a table row with column separators.

    Args:
        columns: List of column values
        widths: List of column widths

    Returns:
        str: A row with vertical separators
    """
    cells = []
    for col, width in zip(columns, widths):
        cell = str(col).ljust(width)[:width]
        cells.append(cell)

    return VERTICAL + VERTICAL.join(cells) + VERTICAL


def draw_separator(widths, position="middle"):
    """
    Draw a horizontal separator line for tables.

    Args:
        widths: List of column widths
        position: "top", "middle", or "bottom"

    Returns:
        str: A separator line with appropriate junction characters
    """
    if position == "top":
        left = TOP_LEFT
        junction = TOP_T
        right = TOP_RIGHT
    elif position == "bottom":
        left = BOTTOM_LEFT
        junction = BOTTOM_T
        right = BOTTOM_RIGHT
    else:  # middle
        left = LEFT_T
        junction = CROSS
        right = RIGHT_T

    segments = [draw_horizontal_line(w) for w in widths]
    return left + junction.join(segments) + right
