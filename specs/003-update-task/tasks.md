# Tasks: Update Task Feature

**Feature**: 003-update-task
**Date**: 2025-12-07
**Status**: ✅ COMPLETE

## Overview

This task list implements the Update Task feature following TDD (Test-First Development) as required by the constitution. Tasks are organized by user story priority.

## Task Summary

| Phase | Description | Task Count | Status |
|-------|-------------|------------|--------|
| 1 | Setup | 0 (uses existing infrastructure) | ✅ |
| 2 | Foundational Functions | 4 | ✅ |
| 3 | User Story 1 (P1): Update Both Title and Description | 6 | ✅ |
| 4 | User Story 2 (P2): Update Title Only | 4 | ✅ |
| 5 | User Story 3 (P2): Update Description Only | 4 | ✅ |
| 6 | User Story 4 (P3): Error Handling | 6 | ✅ |
| 7 | Integration & Polish | 4 | ✅ |
| **Total** | | **28** | **✅ COMPLETE** |

---

## Phase 2: Foundational Functions

### Task 2.1: Test find_task_by_id returns task when exists
- [x] T001 Write test for find_task_by_id() returning task when ID exists in `tests/unit/test_task_service.py`

### Task 2.2: Implement find_task_by_id function
- [x] T002 Implement find_task_by_id() function in `src/services/task_service.py`

### Task 2.3: Test find_task_by_id returns None when not exists
- [x] T003 Write test for find_task_by_id() returning None when ID not found in `tests/unit/test_task_service.py`

### Task 2.4: Add find_task_by_id to imports
- [x] T004 Ensure find_task_by_id is accessible for import in `tests/unit/test_task_service.py`

**Checkpoint**: ✅ Foundational functions complete

---

## Phase 3: User Story 1 (P1) - Update Both Title and Description

### Task 3.1: Test update_task with both fields
- [x] T005 [US1] Write test for update_task() with both title and description in `tests/unit/test_task_service.py`

### Task 3.2: Implement update_task function
- [x] T006 [US1] Implement update_task() function in `src/services/task_service.py`

### Task 3.3: Test CLI update command with both fields
- [x] T007 [US1] Write integration test for update command in `tests/integration/test_cli.py`

### Task 3.4: Implement handle_update_command
- [x] T008 [US1] Implement handle_update_command() function in `src/cli/main.py`

### Task 3.5: Register update command in CLI
- [x] T009 [US1] Add update command to handle_command() in `src/cli/main.py`

### Task 3.6: Test updated task visible in view
- [x] T010 [US1] Write test verifying updated task shows in view command in `tests/integration/test_cli.py`

**Checkpoint**: ✅ User Story 1 complete

---

## Phase 4: User Story 2 (P2) - Update Title Only

### Task 4.1: Test update_task with title only
- [x] T011 [US2] Write test for update_task() with only title in `tests/unit/test_task_service.py`

### Task 4.2: Test CLI update with title only
- [x] T012 [US2] Write integration test for update with empty description in `tests/integration/test_cli.py`

### Task 4.3: Test whitespace title treated as empty
- [x] T013 [P] [US2] Write test for whitespace-only title in `tests/unit/test_task_service.py`

### Task 4.4: Verify title update preserves ID and status
- [x] T014 [US2] Write test verifying ID and status unchanged after title update in `tests/unit/test_task_service.py`

**Checkpoint**: ✅ User Story 2 complete

---

## Phase 5: User Story 3 (P2) - Update Description Only

### Task 5.1: Test update_task with description only
- [x] T015 [US3] Write test for update_task() with only description in `tests/unit/test_task_service.py`

### Task 5.2: Test CLI update with description only
- [x] T016 [US3] Write integration test for update with empty title in `tests/integration/test_cli.py`

### Task 5.3: Test whitespace description treated as empty
- [x] T017 [P] [US3] Write test for whitespace-only description in `tests/unit/test_task_service.py`

### Task 5.4: Verify description update preserves ID and status
- [x] T018 [US3] Write test verifying ID and status unchanged after description update in `tests/unit/test_task_service.py`

**Checkpoint**: ✅ User Story 3 complete

---

## Phase 6: User Story 4 (P3) - Error Handling

### Task 6.1: Test update_task with non-existent ID
- [x] T019 [US4] Write test for update_task() with non-existent ID in `tests/unit/test_task_service.py`

### Task 6.2: Test CLI update with non-existent ID
- [x] T020 [US4] Write integration test for update with invalid ID in `tests/integration/test_cli.py`

### Task 6.3: Test update_task with nothing to update
- [x] T021 [US4] Write test for update_task() with both fields empty in `tests/unit/test_task_service.py`

### Task 6.4: Test CLI update with nothing to update
- [x] T022 [US4] Write integration test for update with empty fields in `tests/integration/test_cli.py`

### Task 6.5: Test CLI update with invalid ID format
- [x] T023 [US4] Write integration test for update with non-integer ID in `tests/integration/test_cli.py`

### Task 6.6: Test CLI update with missing arguments
- [x] T024 [US4] Write integration test for update with no arguments in `tests/integration/test_cli.py`

**Checkpoint**: ✅ User Story 4 complete

---

## Phase 7: Integration & Polish

### Task 7.1: Add update_task to imports in CLI
- [x] T025 Import update_task from task_service in `src/cli/main.py`

### Task 7.2: Update CLI help text
- [x] T026 Add update command to help text in main() in `src/cli/main.py`

### Task 7.3: Run full test suite
- [x] T027 Run all tests to ensure nothing is broken: `pytest tests/ -v`

### Task 7.4: Manual verification
- [x] T028 Run manual tests per quickstart.md

**Status**: ✅ COMPLETE - All 16 Update Task tests passing

---

## Dependencies

```
Phase 2 (Foundational) → Phase 3 (US1) → Phase 4 (US2) → Phase 5 (US3) → Phase 6 (US4) → Phase 7 (Polish)

T001 → T002 (test before implementation)
T005 → T006 (test before implementation)
T007 → T008 → T009 (sequential CLI implementation)
```

## Parallel Execution Opportunities

Within each phase, tasks marked [P] can run in parallel:
- T013 and T017 (whitespace tests) can run in parallel
- Unit tests and integration tests for different stories can run in parallel once Phase 3 is complete

## Constitution Compliance

| Principle | Verification |
|-----------|--------------|
| I. Task Representation | Uses existing 4-attribute structure |
| II. Data Integrity | Preserves ID, validates existence |
| III. Simplicity | Minimal functions, no over-engineering |
| IV. Test-First | RED tests precede GREEN implementations |

## Test Results

**All 16 tests passing:**
- `TestUpdateTask` (8 unit tests)
- `TestCliUpdateCommand` (8 integration tests)

## MVP Scope

**Suggested MVP**: User Story 1 (Phase 3) alone provides complete update functionality for the common case. Stories 2-4 add polish and edge case handling.
