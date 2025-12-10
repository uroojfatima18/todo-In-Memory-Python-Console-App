# Tasks: Mark Complete/Incomplete Feature

**Feature**: 005-mark-complete
**Date**: 2025-12-07
**Status**: ✅ COMPLETE

## Overview

This task list implements the Mark Complete/Incomplete feature following TDD (Test-First Development) as required by the constitution. Tasks are organized by user story priority.

## Task Summary

| Phase | Description | Task Count | Status |
|-------|-------------|------------|--------|
| 1 | Setup | 0 (uses existing infrastructure) | ✅ |
| 2 | Foundational Functions | 4 | ✅ |
| 3 | User Story 1 (P1): Toggle to Complete | 6 | ✅ |
| 4 | User Story 2 (P2): Toggle to Incomplete | 4 | ✅ |
| 5 | User Story 3 (P3): Error Handling Not Found | 4 | ✅ |
| 6 | User Story 4 (P3): Invalid Input Handling | 4 | ✅ |
| 7 | Integration & Polish | 4 | ✅ |
| **Total** | | **26** | **✅ COMPLETE** |

---

## Phase 1: Setup

**Purpose**: Project initialization and basic structure

**Status**: ✅ SKIP - Uses existing infrastructure from previous features

All required infrastructure exists:
- `find_task_by_id()` in task_service.py
- Task entity with `status` field
- CLI parsing with shlex
- Test fixtures (`clear_tasks()`, `add_task()`)

---

## Phase 2: Foundational Functions

**Purpose**: Core function needed for all user stories

### Task 2.1: Test toggle_task_status returns task with toggled status
- [x] T001 Write test for toggle_task_status() toggling False→True in `tests/unit/test_task_service.py`

### Task 2.2: Implement toggle_task_status function
- [x] T002 Implement toggle_task_status() function in `src/services/task_service.py`

### Task 2.3: Test toggle_task_status preserves other fields
- [x] T003 Write test verifying ID, title, description unchanged after toggle in `tests/unit/test_task_service.py`

### Task 2.4: Add toggle_task_status to imports
- [x] T004 Ensure toggle_task_status is accessible for import in `tests/unit/test_task_service.py`

**Checkpoint**: ✅ Foundational functions complete

---

## Phase 3: User Story 1 (P1) - Toggle Task to Complete

**Goal**: Mark an incomplete task as complete via the `complete` command

**Independent Test**: Add a task, run `complete 1`, verify status changes to Complete in view output

### Task 3.1: Test CLI complete command marks task complete
- [x] T005 [US1] Write integration test for complete command toggling to Complete in `tests/integration/test_cli.py`

### Task 3.2: Implement handle_complete_command
- [x] T006 [US1] Implement handle_complete_command() function in `src/cli/main.py`

### Task 3.3: Register complete command in CLI
- [x] T007 [US1] Add complete command to handle_command() in `src/cli/main.py`

### Task 3.4: Import toggle_task_status in CLI
- [x] T008 [US1] Import toggle_task_status from task_service in `src/cli/main.py`

### Task 3.5: Test completed task visible in view
- [x] T009 [US1] Write test verifying status shows "Complete" in view command in `tests/integration/test_cli.py`

### Task 3.6: Verify US1 tests pass
- [x] T010 [US1] Run tests and verify User Story 1 complete: `pytest tests/ -v -k "complete"`

**Checkpoint**: ✅ User Story 1 complete - tasks can be marked complete

---

## Phase 4: User Story 2 (P2) - Toggle Task Back to Incomplete

**Goal**: Mark a completed task back to incomplete by running `complete` again

**Independent Test**: Mark a task complete, run `complete 1` again, verify status changes to Incomplete

### Task 4.1: Test toggle_task_status toggles True→False
- [x] T011 [US2] Write test for toggle_task_status() toggling True→False in `tests/unit/test_task_service.py`

### Task 4.2: Test CLI complete command toggles back to incomplete
- [x] T012 [US2] Write integration test for complete command toggling to Incomplete in `tests/integration/test_cli.py`

### Task 4.3: Test toggled task visible in view as Incomplete
- [x] T013 [US2] Write test verifying status shows "Incomplete" after second toggle in `tests/integration/test_cli.py`

### Task 4.4: Verify US2 tests pass
- [x] T014 [US2] Run tests and verify User Story 2 complete: `pytest tests/ -v -k "incomplete"`

**Checkpoint**: ✅ User Story 2 complete - tasks can be toggled back to incomplete

---

## Phase 5: User Story 3 (P3) - Error Handling for Non-existent Task

**Goal**: Display error message when completing a task that doesn't exist

**Independent Test**: Run `complete 99` when no such task exists, verify error message

### Task 5.1: Test toggle_task_status with non-existent ID
- [x] T015 [US3] Write test for toggle_task_status() with non-existent ID in `tests/unit/test_task_service.py`

### Task 5.2: Test CLI complete with non-existent ID
- [x] T016 [US3] Write integration test for complete command with invalid ID in `tests/integration/test_cli.py`

### Task 5.3: Verify error message matches spec
- [x] T017 [US3] Verify error message is "Error: Task ID not found" in `tests/integration/test_cli.py`

### Task 5.4: Verify US3 tests pass
- [x] T018 [US3] Run tests and verify User Story 3 complete: `pytest tests/ -v -k "not_found"`

**Checkpoint**: ✅ User Story 3 complete - error handling for non-existent tasks

---

## Phase 6: User Story 4 (P3) - Invalid Input Handling

**Goal**: Display error message for invalid inputs (non-integer, missing ID)

**Independent Test**: Run `complete abc` and `complete`, verify error messages

### Task 6.1: Test CLI complete with non-integer ID
- [x] T019 [US4] Write integration test for complete with non-integer ID in `tests/integration/test_cli.py`

### Task 6.2: Test CLI complete with no arguments
- [x] T020 [US4] Write integration test for complete with no arguments in `tests/integration/test_cli.py`

### Task 6.3: Verify error message matches spec
- [x] T021 [US4] Verify error message is "Error: Invalid task ID" in `tests/integration/test_cli.py`

### Task 6.4: Verify US4 tests pass
- [x] T022 [US4] Run tests and verify User Story 4 complete: `pytest tests/ -v -k "invalid"`

**Checkpoint**: ✅ User Story 4 complete - error handling for invalid inputs

---

## Phase 7: Integration & Polish

**Purpose**: Final integration and cross-cutting concerns

### Task 7.1: Update CLI help text
- [x] T023 Add complete command to help text in main() in `src/cli/main.py`

### Task 7.2: Run full test suite
- [x] T024 Run all tests to ensure nothing is broken: `pytest tests/ -v`

### Task 7.3: Manual verification
- [x] T025 Run manual tests per quickstart.md

### Task 7.4: Update tasks.md status
- [x] T026 Mark all tasks complete and update status to COMPLETE

**Status**: ✅ COMPLETE - All 67 tests passing (11 new for Mark Complete)

---

## Dependencies

```
Phase 2 (Foundational) → Phase 3 (US1) → Phase 4 (US2) → Phase 5 (US3) → Phase 6 (US4) → Phase 7 (Polish)

T001 → T002 (test before implementation)
T005 → T006 → T007 → T008 (sequential CLI implementation)
T015/T016/T017 share implementation from T006 (error path already in handle_complete_command)
```

## Parallel Execution Opportunities

Within each phase, tasks marked [P] can run in parallel:
- T019 and T020 (invalid input tests) can run in parallel
- Unit tests and integration tests for different stories can run in parallel once Phase 3 is complete

## Constitution Compliance

| Principle | Verification |
|-----------|--------------|
| I. Task Representation | Uses existing 4-attribute structure, modifies only `status` |
| II. Data Integrity | Validates task exists via find_task_by_id() before toggle |
| III. Simplicity | Single toggle function, no external dependencies |
| IV. Test-First | RED tests precede GREEN implementations |

## Test Results

**All 67 tests passing:**
- `TestToggleTaskStatus` (4 unit tests)
- `TestCliCompleteCommand` (7 integration tests)

## MVP Scope

**Suggested MVP**: User Story 1 (Phase 3) alone provides the ability to mark tasks as complete. Stories 2-4 add toggle back and edge case handling.
