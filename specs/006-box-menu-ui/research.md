# Research: Box-Style CLI Menu UI

**Feature**: 006-box-menu-ui
**Date**: 2025-12-09

## Research Summary

This document consolidates research findings for implementing a colored, boxed CLI menu using Python standard library only.

## Topic 1: Cross-Platform ANSI Color Support

### Decision
Use ANSI escape codes directly with platform detection for Windows compatibility.

### Rationale
- ANSI escape codes are universally supported on Linux/macOS terminals
- Windows 10+ supports ANSI via Virtual Terminal Processing (needs enabling)
- Python's `os` module can detect platform; `os.system('')` or ctypes can enable Windows ANSI
- No external dependencies required (colorama not needed)

### Alternatives Considered
| Alternative | Why Rejected |
|-------------|--------------|
| colorama library | External dependency violates constitution |
| termcolor library | External dependency violates constitution |
| No colors (plain text) | Violates spec requirement for colored output |
| Platform-specific code only | ANSI is simpler and works cross-platform with minor init |

### Implementation Pattern
```python
import os
import sys

# Enable ANSI on Windows
if sys.platform == "win32":
    os.system("")  # Enables ANSI escape sequence processing

# ANSI color codes
CYAN = "\033[36m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"
```

## Topic 2: Box Drawing Characters

### Decision
Use Unicode box-drawing characters (U+2500 series) for consistent cross-platform rendering.

### Rationale
- Unicode box characters render consistently in modern terminals
- UTF-8 is default encoding in Python 3
- Provides clean, professional appearance
- Works on Windows, Linux, macOS with UTF-8 terminal support

### Box Drawing Character Set
```
┌ ─ ┐    Top corners and horizontal
│   │    Vertical sides
├ ─ ┤    T-junctions for table rows
└ ─ ┘    Bottom corners
```

### Character Codes
| Character | Unicode | Description |
|-----------|---------|-------------|
| ┌ | U+250C | Top-left corner |
| ┐ | U+2510 | Top-right corner |
| └ | U+2514 | Bottom-left corner |
| ┘ | U+2518 | Bottom-right corner |
| ─ | U+2500 | Horizontal line |
| │ | U+2502 | Vertical line |
| ├ | U+251C | Left T-junction |
| ┤ | U+2524 | Right T-junction |
| ┬ | U+252C | Top T-junction |
| ┴ | U+2534 | Bottom T-junction |
| ┼ | U+253C | Cross junction |

## Topic 3: Input Handling Best Practices

### Decision
Use Python's built-in `input()` with try/except for error handling.

### Rationale
- `input()` is standard library, cross-platform
- Simple numeric validation with `int()` conversion
- Graceful handling of EOF (Ctrl+D) and Keyboard Interrupt (Ctrl+C)

### Implementation Pattern
```python
def get_menu_choice():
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
            return 7  # Exit
```

## Topic 4: Task Count Calculation

### Decision
Add helper functions to task_service.py for count calculations.

### Rationale
- Keeps business logic in service layer
- UI layer calls service functions for counts
- Maintains separation of concerns

### Implementation Pattern
```python
def get_task_counts():
    """Return tuple of (total, done, pending) counts."""
    total = len(tasks)
    done = sum(1 for t in tasks if t["status"])
    pending = total - done
    return (total, done, pending)
```

## Topic 5: Menu Layout Structure

### Decision
Use fixed-width columns with dynamic content truncation.

### Rationale
- Consistent visual appearance
- Prevents layout breakage from long titles
- Simple implementation with string formatting

### Layout Dimensions
| Element | Width | Notes |
|---------|-------|-------|
| No column | 4 chars | "01", "02", etc. |
| Option column | 15 chars | Menu option names |
| Description column | 30 chars | Truncate with "..." |
| Total box width | ~55 chars | Fits 80-column terminals |

## Resolved Unknowns

All technical unknowns from the Technical Context have been resolved:

| Unknown | Resolution |
|---------|------------|
| ANSI support on Windows | Use `os.system("")` to enable VT processing |
| Box characters rendering | Unicode U+2500 series works cross-platform |
| Color codes | Standard ANSI escape sequences |
| Input validation | Built-in `int()` with try/except |
| Task count display | New helper function in task_service.py |

## References

- ANSI Escape Codes: https://en.wikipedia.org/wiki/ANSI_escape_code
- Unicode Box Drawing: https://en.wikipedia.org/wiki/Box-drawing_character
- Python `os.system` for Windows ANSI: Python documentation
