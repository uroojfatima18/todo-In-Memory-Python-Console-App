# Implementation Plan: Box-Style CLI Menu UI

**Branch**: `006-box-menu-ui` | **Date**: 2025-12-09 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/006-box-menu-ui/spec.md`

## Summary

Replace the current text-based CLI with a colored, boxed, table-style interactive menu. The menu displays on startup with a status bar showing task counts. Users navigate via numeric input (1-7) to perform task operations. All output uses ANSI escape codes for colors (cyan borders, yellow headers, green success, red errors) and box-drawing characters for consistent styling across Windows, Linux, and macOS terminals.

## Technical Context

**Language/Version**: Python 3.11+ (existing project uses Python standard library only per constitution)
**Primary Dependencies**: None (Python standard library only - uses ANSI escape codes for colors)
**Storage**: In-memory list (existing `tasks` list in task_service.py)
**Testing**: pytest (existing test framework in use)
**Target Platform**: Cross-platform CLI (Windows, Linux, macOS terminals)
**Project Type**: Single project (existing structure)
**Performance Goals**: Instant menu rendering (<100ms), responsive input handling
**Constraints**: No external dependencies, standard library only, cross-platform ANSI support
**Scale/Scope**: Maximum 99 tasks (per clarification), single user, in-memory storage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Compliance Notes |
|-----------|--------|------------------|
| I. Task Representation | PASS | No changes to task model; UI only displays existing 4 attributes (ID, Title, Description, Status) |
| II. Data Integrity | PASS | No changes to data layer; UI reads from existing task_service.py; adds max 99 task limit enforcement |
| III. Simplicity | PASS | Uses Python standard library only; ANSI codes built-in; no external dependencies added |
| IV. Test-First Development | PASS | Will write tests before implementing UI components |
| Box-based CLI | PASS | Core feature requirement - implementing colored, boxed menus per constitution amendment |

**Gate Result**: PASS - All constitution principles satisfied. Proceeding to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/006-box-menu-ui/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI interface contracts)
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py          # Existing - no changes needed
├── services/
│   └── task_service.py  # Existing - minor updates for task count helpers
├── cli/
│   ├── main.py          # MODIFY - replace text menu with box menu
│   └── ui/              # NEW - UI rendering components
│       ├── __init__.py
│       ├── colors.py    # ANSI color constants and helpers
│       ├── box.py       # Box drawing utilities
│       ├── menu.py      # Main menu rendering
│       ├── table.py     # Task table rendering
│       └── prompts.py   # Boxed input prompts
└── lib/
    └── id_generator.py  # Existing - no changes needed

tests/
├── integration/
│   └── test_cli.py      # UPDATE - test new menu interactions
└── unit/
    ├── test_task.py           # Existing
    ├── test_task_service.py   # Existing
    └── test_ui/               # NEW - UI component tests
        ├── __init__.py
        ├── test_colors.py
        ├── test_box.py
        ├── test_menu.py
        ├── test_table.py
        └── test_prompts.py
```

**Structure Decision**: Single project structure maintained. New `src/cli/ui/` module added for UI rendering components, keeping separation of concerns between data layer (services) and presentation layer (cli/ui).

## Complexity Tracking

> No constitution violations requiring justification.

| Item | Notes |
|------|-------|
| New ui/ module | Acceptable complexity - separates UI rendering from business logic per good design principles |
