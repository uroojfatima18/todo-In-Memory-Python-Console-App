# Todo Task Manager

A beautiful, box-style command-line task manager built with Python. Features a colorized menu interface with Unicode box-drawing characters for a modern terminal experience.

```
┌─────────────────────────────────────────────────────┐
│               Todo Task Manager                     │
├─────────────────────────────────────────────────────┤
│  Status: 3 total | 1 done | 2 pending               │
├─────────────────────────────────────────────────────┤
│ No  │ Option          │ Description                 │
├─────┼─────────────────┼─────────────────────────────┤
│  1  │ Add Task        │ Create a new task           │
│  2  │ View Tasks      │ Display all tasks           │
│  3  │ Mark Complete   │ Toggle task completion      │
│  4  │ Update Task     │ Modify task details         │
│  5  │ Delete Task     │ Remove a task               │
│  6  │ Help            │ Show help information       │
│  7  │ Exit            │ Close the application       │
└─────┴─────────────────┴─────────────────────────────┘
```

## Features

- **Add Task** - Create tasks with a title and optional description
- **View Tasks** - Display all tasks in a formatted table with 2-digit IDs
- **Mark Complete** - Toggle task status between complete/incomplete
- **Update Task** - Modify task title and/or description
- **Delete Task** - Remove tasks by ID
- **Help** - View usage instructions

### Visual Features

- Box-style menu with Unicode borders
- Color-coded interface:
  - **Cyan** borders for all boxes
  - **Yellow** table headers
  - **Green** success messages
  - **Red** error messages
- Live status bar showing task counts (total/done/pending)
- Cross-platform terminal support (Windows, macOS, Linux)

## Requirements

- **Python 3.11+** (tested with Python 3.12.9)
- **UV** package manager (recommended) - [Install UV](https://docs.astral.sh/uv/getting-started/installation/)
- No external runtime dependencies - uses Python standard library only

## Installation

### Using UV (Recommended)

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd hackthon2-phase1
   ```

2. Install dependencies with UV:
   ```bash
   uv sync
   ```

3. Run the application:
   ```bash
   uv run python -m src.cli.main
   ```

### Using Standard Python

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd hackthon2-phase1
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv .venv

   # Windows
   .venv\Scripts\activate

   # macOS/Linux
   source .venv/bin/activate
   ```

3. No additional packages required - the application uses only the Python standard library.

## Usage

### Running the Application

```bash
python -m src.cli.main
```

Or run directly:

```bash
python src/cli/main.py
```

### Navigation

1. The main menu displays automatically on startup
2. Enter a number (1-7) and press Enter to select an option
3. Follow the boxed prompts to complete each operation
4. The menu returns automatically after each operation

### Example Session

```
Select option (1-7) > 1

┌──────────────────────────────────────┐
│ Enter task title:                    │
└──────────────────────────────────────┘
> Buy groceries

┌──────────────────────────────────────┐
│ Enter task description (optional):   │
└──────────────────────────────────────┘
> Milk, eggs, bread

✓ Task added: [01] Buy groceries
```

### Viewing Tasks

```
┌─────────────────────────────────────────────────────┐
│                     Task List                       │
├─────┬─────────────────┬─────────────────────────────┤
│ ID  │ Title           │ Description                 │
├─────┼─────────────────┼─────────────────────────────┤
│ 01  │ Buy groceries   │ Milk, eggs, bread           │
│ 02  │ Call mom        │ Birthday wishes             │
└─────┴─────────────────┴─────────────────────────────┘
```

## Project Structure

```
hackthon2-phase1/
├── src/
│   ├── cli/
│   │   ├── main.py           # Application entry point and handlers
│   │   └── ui/
│   │       ├── colors.py     # ANSI color constants and utilities
│   │       ├── box.py        # Unicode box-drawing utilities
│   │       ├── menu.py       # Main menu rendering
│   │       ├── table.py      # Task table rendering
│   │       └── prompts.py    # Input prompts and validation
│   ├── models/
│   │   └── task.py           # Task data model (4 attributes)
│   ├── services/
│   │   └── task_service.py   # Business logic for task operations
│   └── lib/
│       └── id_generator.py   # Sequential ID generation
├── tests/
│   ├── unit/
│   │   ├── test_task_service.py
│   │   └── test_ui/          # UI component tests
│   └── integration/
│       └── test_cli.py       # CLI integration tests
├── specs/                    # Feature specifications
├── history/                  # Prompt history records
├── pyproject.toml            # UV/Python project configuration
├── uv.lock                   # UV dependency lock file
├── CLAUDE.md                 # AI assistant instructions
└── README.md                 # This file
```

## Architecture

### Task Model

Each task has exactly 4 attributes (per project constitution):

| Attribute   | Type    | Description                              |
|-------------|---------|------------------------------------------|
| `id`        | int     | Auto-incremented unique identifier (1-99)|
| `title`     | str     | Non-empty task title                     |
| `description` | str   | Optional task details                    |
| `status`    | bool    | `False` = incomplete, `True` = complete  |

### Data Storage

- **In-memory storage** - Tasks are stored in a Python list
- **Ephemeral** - Data is not persisted between sessions
- **Maximum 99 tasks** - Supports 2-digit ID display format

### Design Principles

1. **Simplicity** - Minimal-module console app
2. **No external dependencies** - Python standard library only
3. **Test-first development** - All operations have unit tests
4. **Box-based UI** - All prompts and displays use Unicode boxes

## Running Tests

### Using UV (Recommended)

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/unit/test_task_service.py

# Run UI tests only
uv run pytest tests/unit/test_ui/

# Run integration tests
uv run pytest tests/integration/
```

### Using Standard Python

```bash
# Run all tests
python -m pytest

# Run with verbose output
python -m pytest -v

# Run specific test file
python -m pytest tests/unit/test_task_service.py

# Run UI tests only
python -m pytest tests/unit/test_ui/

# Run integration tests
python -m pytest tests/integration/
```

### Test Coverage

- **116 total tests** (100% pass rate)
- Unit tests for all UI components
- Integration tests for CLI workflows
- Service layer tests for business logic

## Keyboard Shortcuts

- `Ctrl+C` - Exit the application gracefully
- `Ctrl+D` (Unix) / `Ctrl+Z` (Windows) - Exit via EOF

## Limitations

- Data is not persisted - restarts clear all tasks
- Maximum of 99 tasks (2-digit ID format)
- Terminal must support Unicode characters
- Minimum terminal width of 55 characters recommended

## Development

This project follows **Spec-Driven Development (SDD)**:

1. Features are specified in `specs/<feature>/spec.md`
2. Architecture is planned in `specs/<feature>/plan.md`
3. Tasks are broken down in `specs/<feature>/tasks.md`
4. Implementation follows Red-Green-Refactor TDD cycle

## License

This project was created for a hackathon. See LICENSE file for details.

## Contributing

1. Read the project constitution in `.specify/memory/constitution.md`
2. Follow the spec-driven development workflow
3. Ensure all tests pass before submitting changes
4. Maintain the box-based, colorized UI pattern
