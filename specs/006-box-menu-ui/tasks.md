# Tasks: Box-Style CLI Menu UI

**Input**: Design documents from `/specs/006-box-menu-ui/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

**Tests**: Tests are included per the project's TDD approach specified in plan.md (Constitution Principle IV: Test-First Development).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md structure)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create UI module structure and foundation files

- [ ] T001 Create `src/cli/ui/__init__.py` for UI module initialization
- [ ] T002 [P] Create `tests/unit/test_ui/__init__.py` for test module initialization

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core UI infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

### Tests for Foundational Components

- [ ] T003 [P] Write tests for ANSI color initialization and colorize functions in `tests/unit/test_ui/test_colors.py`
- [ ] T004 [P] Write tests for box drawing utilities in `tests/unit/test_ui/test_box.py`

### Implementation for Foundational Components

- [ ] T005 Implement ANSI color constants and helpers in `src/cli/ui/colors.py` (includes Windows ANSI enable via os.system)
- [ ] T006 Implement box drawing utilities with Unicode characters in `src/cli/ui/box.py`
- [ ] T007 Add helper function `get_task_counts()` in `src/services/task_service.py` returning (total, done, pending)
- [ ] T008 Add helper function `can_add_task()` in `src/services/task_service.py` returning True if task count < 99

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - View Main Menu on Startup (Priority: P1)

**Goal**: Display colored box-style menu with status bar on application startup

**Independent Test**: Launch application and verify boxed menu appears with correct formatting, colors, and status bar

### Tests for User Story 1

- [ ] T009 [P] [US1] Write tests for menu rendering with status bar in `tests/unit/test_ui/test_menu.py`

### Implementation for User Story 1

- [ ] T010 [US1] Implement menu rendering with header, status bar, and 7 options in `src/cli/ui/menu.py`
- [ ] T011 [US1] Implement `render_status_bar()` function using `get_task_counts()` in `src/cli/ui/menu.py`
- [ ] T012 [US1] Implement `render_menu_table()` function with cyan borders and yellow headers in `src/cli/ui/menu.py`
- [ ] T013 [US1] Update `main()` function in `src/cli/main.py` to display boxed menu on startup

**Checkpoint**: User Story 1 complete - menu displays on startup with status bar and all options

---

## Phase 4: User Story 2 - Navigate Using Menu Options (Priority: P1)

**Goal**: Enable numeric navigation (1-7) for menu options instead of text commands

**Independent Test**: Enter each number 1-7 and verify corresponding action triggers

### Tests for User Story 2

- [ ] T014 [P] [US2] Write tests for menu input validation (1-7 only) in `tests/unit/test_ui/test_menu.py`
- [ ] T015 [P] [US2] Write tests for input prompt rendering in `tests/unit/test_ui/test_prompts.py`

### Implementation for User Story 2

- [ ] T016 [US2] Implement `get_menu_choice()` function with "Select option (1-7) >" prompt in `src/cli/ui/prompts.py`
- [ ] T017 [US2] Implement input validation for numeric 1-7 only with red error messages in `src/cli/ui/prompts.py`
- [ ] T018 [US2] Replace text command loop with numeric menu dispatch in `src/cli/main.py`
- [ ] T019 [US2] Wire menu options to existing handlers (1=Add, 2=View, 3=Mark Complete, 4=Update, 5=Delete, 6=Help, 7=Exit) in `src/cli/main.py`
- [ ] T020 [US2] Implement return to main menu after each operation (except Exit) in `src/cli/main.py`

**Checkpoint**: User Story 2 complete - users navigate via 1-7, invalid input shows red error, returns to menu after operations

---

## Phase 5: User Story 3 - View Tasks in Boxed Table (Priority: P2)

**Goal**: Display tasks in formatted boxed table with ID, Title, Description columns

**Independent Test**: Select option 2 and verify tasks appear in properly formatted boxed table

### Tests for User Story 3

- [ ] T021 [P] [US3] Write tests for task table rendering with columns and 2-digit ID format in `tests/unit/test_ui/test_table.py`
- [ ] T022 [P] [US3] Write tests for empty task list message in `tests/unit/test_ui/test_table.py`

### Implementation for User Story 3

- [ ] T023 [US3] Implement `render_task_table()` with ID, Title, Description columns in `src/cli/ui/table.py`
- [ ] T024 [US3] Implement 2-digit ID formatting (01, 02, etc.) in `src/cli/ui/table.py`
- [ ] T025 [US3] Implement "No tasks found" styled message in `src/cli/ui/table.py`
- [ ] T026 [US3] Update `handle_view_command()` to use boxed table renderer in `src/cli/main.py`

**Checkpoint**: User Story 3 complete - tasks display in boxed table with cyan borders, 2-digit IDs

---

## Phase 6: User Story 4 - Add Task via Boxed Input (Priority: P2)

**Goal**: Add tasks using styled boxed input prompts

**Independent Test**: Select option 1 and complete add task workflow with boxed prompts

### Tests for User Story 4

- [ ] T027 [P] [US4] Write tests for boxed input prompt rendering in `tests/unit/test_ui/test_prompts.py`
- [ ] T028 [P] [US4] Write tests for success/error message styling in `tests/unit/test_ui/test_prompts.py`

### Implementation for User Story 4

- [ ] T029 [US4] Implement `render_input_prompt(label)` with boxed frame in `src/cli/ui/prompts.py`
- [ ] T030 [US4] Implement `print_success(message)` with green color in `src/cli/ui/prompts.py`
- [ ] T031 [US4] Implement `print_error(message)` with red color in `src/cli/ui/prompts.py`
- [ ] T032 [US4] Update `handle_add_command_interactive()` to use boxed prompts in `src/cli/main.py`
- [ ] T033 [US4] Add empty title validation with red error and re-prompt in `src/cli/main.py`
- [ ] T034 [US4] Add task limit (99) check using `can_add_task()` in `src/cli/main.py`

**Checkpoint**: User Story 4 complete - add task uses boxed prompts, green success, red error messages

---

## Phase 7: User Story 5 - Mark Task Complete via Boxed Input (Priority: P2)

**Goal**: Mark tasks complete using styled boxed input prompts

**Independent Test**: Select option 3 and complete mark complete workflow

### Implementation for User Story 5

- [ ] T035 [US5] Update `handle_complete_command()` to use boxed ID prompt in `src/cli/main.py`
- [ ] T036 [US5] Add green success message for completed toggle in `src/cli/main.py`
- [ ] T037 [US5] Add red error message for invalid task ID in `src/cli/main.py`

**Checkpoint**: User Story 5 complete - mark complete uses boxed prompts with colored feedback

---

## Phase 8: User Story 6 - Update Task via Boxed Input (Priority: P2)

**Goal**: Update tasks using styled boxed input prompts

**Independent Test**: Select option 4 and complete update workflow

### Implementation for User Story 6

- [ ] T038 [US6] Update `handle_update_command()` to use boxed ID prompt in `src/cli/main.py`
- [ ] T039 [US6] Use boxed prompts for new title and description inputs in `src/cli/main.py`
- [ ] T040 [US6] Add green success message for successful update in `src/cli/main.py`
- [ ] T041 [US6] Add red error message for invalid task ID or empty update in `src/cli/main.py`

**Checkpoint**: User Story 6 complete - update uses boxed prompts with colored feedback

---

## Phase 9: User Story 7 - Delete Task via Boxed Input (Priority: P2)

**Goal**: Delete tasks using styled boxed input prompts

**Independent Test**: Select option 5 and complete delete workflow

### Implementation for User Story 7

- [ ] T042 [US7] Update `handle_delete_command()` to use boxed ID prompt in `src/cli/main.py`
- [ ] T043 [US7] Add green success message for successful deletion in `src/cli/main.py`
- [ ] T044 [US7] Add red error message for invalid task ID in `src/cli/main.py`

**Checkpoint**: User Story 7 complete - delete uses boxed prompts with colored feedback

---

## Phase 10: User Story 8 - View Help Information (Priority: P3)

**Goal**: Display help information in styled box format

**Independent Test**: Select option 6 and verify help content appears in styled box

### Tests for User Story 8

- [ ] T045 [P] [US8] Write tests for help box rendering in `tests/unit/test_ui/test_menu.py`

### Implementation for User Story 8

- [ ] T046 [US8] Implement `render_help()` function with boxed help content in `src/cli/ui/menu.py`
- [ ] T047 [US8] Add `handle_help_command()` in `src/cli/main.py` using boxed help renderer

**Checkpoint**: User Story 8 complete - help displays in styled box

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Final integration, edge cases, and cross-platform validation

- [ ] T048 [P] Update integration tests in `tests/integration/test_cli.py` for new menu interactions
- [ ] T049 Verify cross-platform ANSI color support (Windows, Linux, macOS)
- [ ] T050 Handle graceful fallback if terminal doesn't support ANSI colors
- [ ] T051 Handle EOF (Ctrl+D) and KeyboardInterrupt (Ctrl+C) gracefully
- [ ] T052 Run all tests and verify passing via `pytest`
- [ ] T053 Run quickstart.md validation checklist manually

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational - Menu display
- **User Story 2 (Phase 4)**: Depends on US1 - Navigation requires menu
- **User Stories 3-8 (Phases 5-10)**: Depend on US2 - Require navigation to access
- **Polish (Phase 11)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2)
- **User Story 2 (P1)**: Requires US1 complete (menu must exist to navigate)
- **User Story 3-8 (P2/P3)**: Require US2 complete (navigation must work) - can then proceed in priority order

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Foundation components (colors, box) before display components
- Display components before main.py integration
- Core implementation before polish
- Story complete before moving to next priority

### Parallel Opportunities

- T001, T002 can run in parallel (different directories)
- T003, T004 can run in parallel (different test files)
- T009, T014, T015 can run in parallel (different test files)
- T021, T022, T027, T028 can run in parallel (different test files)
- T048 can run in parallel with T049-T051

---

## Parallel Example: Foundational Phase

```bash
# Launch all foundational tests together:
Task: T003 "Write tests for ANSI color initialization in tests/unit/test_ui/test_colors.py"
Task: T004 "Write tests for box drawing utilities in tests/unit/test_ui/test_box.py"
```

## Parallel Example: User Story Tests

```bash
# Launch US1-US4 tests in parallel after foundational is complete:
Task: T009 "Write tests for menu rendering in tests/unit/test_ui/test_menu.py"
Task: T014 "Write tests for menu input validation in tests/unit/test_ui/test_menu.py"
Task: T015 "Write tests for input prompt rendering in tests/unit/test_ui/test_prompts.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1-2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (colors.py, box.py, service helpers)
3. Complete Phase 3: User Story 1 (menu display)
4. Complete Phase 4: User Story 2 (navigation)
5. **STOP and VALIDATE**: Test basic menu + navigation independently
6. Deploy/demo if ready - basic functional UI!

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add US1 + US2 → Menu + Navigation (MVP!)
3. Add US3 → View tasks in boxed table
4. Add US4 → Add task with boxed prompts
5. Add US5-US7 → Complete/Update/Delete with boxed prompts
6. Add US8 → Help display
7. Polish → Cross-platform validation, edge cases

---

## Summary

| Metric | Count |
|--------|-------|
| **Total Tasks** | 53 |
| **Setup Tasks** | 2 |
| **Foundational Tasks** | 6 |
| **US1 Tasks** | 5 |
| **US2 Tasks** | 7 |
| **US3 Tasks** | 6 |
| **US4 Tasks** | 8 |
| **US5 Tasks** | 3 |
| **US6 Tasks** | 4 |
| **US7 Tasks** | 3 |
| **US8 Tasks** | 3 |
| **Polish Tasks** | 6 |
| **Parallel Opportunities** | 16 tasks marked [P] |

### Suggested MVP Scope

**MVP = Setup + Foundational + US1 + US2** (20 tasks)

This delivers a functional boxed menu UI with numeric navigation. Users can:
- See the colored boxed menu on startup
- See status bar with task counts
- Navigate using 1-7 inputs
- Access all existing functionality through numeric menu

Remaining stories (US3-US8) enhance the experience with boxed tables and prompts.

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
