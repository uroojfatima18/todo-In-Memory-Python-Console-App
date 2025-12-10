# CLI Interface Contract: Box-Style Menu UI

**Feature**: 006-box-menu-ui
**Date**: 2025-12-09

## Overview

This document defines the CLI interface contracts for the box-style menu UI. Since this is a CLI application (not REST/GraphQL), contracts are defined as function signatures and I/O specifications.

## UI Module Contracts

### colors.py

```python
# ANSI Color Constants
CYAN: str      # "\033[36m" - Box borders
YELLOW: str    # "\033[33m" - Headers
GREEN: str     # "\033[32m" - Success messages
RED: str       # "\033[31m" - Error messages
RESET: str     # "\033[0m"  - Reset to default

def init_colors() -> None:
    """Initialize ANSI color support (enables on Windows)."""
    pass

def colorize(text: str, color: str) -> str:
    """Wrap text with color code and reset."""
    pass
```

### box.py

```python
# Box Drawing Characters
BOX_TL: str  # "┌" Top-left corner
BOX_TR: str  # "┐" Top-right corner
BOX_BL: str  # "└" Bottom-left corner
BOX_BR: str  # "┘" Bottom-right corner
BOX_H: str   # "─" Horizontal line
BOX_V: str   # "│" Vertical line
BOX_LT: str  # "├" Left T-junction
BOX_RT: str  # "┤" Right T-junction

def draw_box(content: list[str], width: int) -> str:
    """
    Draw a box around content lines.
    
    Args:
        content: List of strings to box
        width: Total box width (including borders)
    
    Returns:
        Formatted string with box characters
    """
    pass

def draw_horizontal_line(width: int, left: str, right: str) -> str:
    """Draw a horizontal line with specified corner characters."""
    pass
```

### menu.py

```python
def render_menu(total: int, done: int, pending: int) -> str:
    """
    Render the main menu with status bar.
    
    Args:
        total: Total task count
        done: Completed task count
        pending: Pending task count
    
    Returns:
        Formatted menu string ready for printing
    """
    pass

def get_menu_choice() -> int:
    """
    Get and validate user menu selection.
    
    Returns:
        int: Valid menu choice (1-7)
    
    Raises:
        SystemExit: On exit selection (7)
    """
    pass
```

### table.py

```python
def render_task_table(tasks: list[dict]) -> str:
    """
    Render tasks as a boxed table.
    
    Args:
        tasks: List of task dictionaries with id, title, description, status
    
    Returns:
        Formatted table string with headers and rows
    """
    pass

def render_empty_message() -> str:
    """Render 'No tasks found' message in a styled box."""
    pass

def format_id(task_id: int) -> str:
    """Format task ID as 2-digit string (01, 02, etc.)."""
    pass

def truncate(text: str, max_width: int) -> str:
    """Truncate text with '...' if exceeds max_width."""
    pass
```

### prompts.py

```python
def boxed_input(prompt_text: str) -> str:
    """
    Display a boxed input prompt and get user input.
    
    Args:
        prompt_text: The prompt message to display
    
    Returns:
        User input string (stripped)
    """
    pass

def print_success(message: str) -> None:
    """Print a success message in green."""
    pass

def print_error(message: str) -> None:
    """Print an error message in red."""
    pass

def get_task_id_input(prompt: str) -> int | None:
    """
    Get and validate task ID from user.
    
    Args:
        prompt: The prompt message
    
    Returns:
        Valid task ID as int, or None if invalid
    """
    pass
```

## Service Layer Contract Extensions

### task_service.py (additions)

```python
def get_task_counts() -> tuple[int, int, int]:
    """
    Get task count summary.
    
    Returns:
        Tuple of (total, done, pending) counts
    """
    pass

def can_add_task() -> bool:
    """
    Check if a new task can be added (under 99 limit).
    
    Returns:
        True if task count < 99, False otherwise
    """
    pass
```

## Main Entry Point Contract

### main.py

```python
def main() -> None:
    """
    Main application entry point.
    
    1. Initialize colors
    2. Display menu loop
    3. Route to appropriate handlers
    4. Return to menu after each operation
    5. Exit on option 7
    """
    pass

def handle_add_task() -> None:
    """Handle Add Task workflow with boxed prompts."""
    pass

def handle_view_tasks() -> None:
    """Handle View Tasks with boxed table display."""
    pass

def handle_mark_complete() -> None:
    """Handle Mark Complete workflow."""
    pass

def handle_update_task() -> None:
    """Handle Update Task workflow."""
    pass

def handle_delete_task() -> None:
    """Handle Delete Task workflow."""
    pass

def handle_help() -> None:
    """Display help information in boxed format."""
    pass
```

## I/O Specifications

### Standard Output Format

| Output Type | Color | Format |
|-------------|-------|--------|
| Menu borders | Cyan | Unicode box characters |
| Menu headers | Yellow | Bold text in boxes |
| Success messages | Green | "✓ [message]" |
| Error messages | Red | "✗ [message]" |
| Task table | Cyan borders | Tabular with columns |

### Standard Input Format

| Input Type | Validation | Error Response |
|------------|------------|----------------|
| Menu choice | Integer 1-7 | Red error, re-prompt |
| Task ID | Integer, exists | Red error, re-prompt |
| Task title | Non-empty string | Red error, re-prompt |
| Task description | Any string | None (optional) |
