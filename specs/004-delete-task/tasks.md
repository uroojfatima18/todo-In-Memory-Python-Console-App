# Tasks: Delete Task

**Input**: Design documents from `/specs/004-delete-task/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: TDD approach - tests are written FIRST and must FAIL before implementation (per constitution IV).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Skip - Existing Infrastructure)

**Purpose**: No setup required - project infrastructure already exists from previous features.

**Status**: ✅ SKIPPED - Using existing project structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T001 [P] Write unit test for delete_task returns deleted task in tests/unit/test_task_service.py
- [x] T002 [P] Write unit test for delete_task removes task from list in tests/unit/test_task_service.py
- [x] T003 Implement delete_task(task_id) function in src/services/task_service.py

**Checkpoint**: ✅ Foundation ready - `delete_task()` service function exists and passes basic tests

---

## Phase 3: User Story 1 - Delete Existing Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to delete a task by ID, removing it from the in-memory list

**Independent Test**: Add a task, delete it by ID, verify it no longer appears in task list via `view` command

### Tests for User Story 1 (TDD - RED Phase)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T004 [P] [US1] Write unit test for delete preserves other tasks in tests/unit/test_task_service.py
- [x] T005 [P] [US1] Write integration test for delete command success in tests/integration/test_cli.py
- [x] T006 [P] [US1] Write integration test for delete not in view in tests/integration/test_cli.py

### Implementation for User Story 1 (TDD - GREEN Phase)

- [x] T007 [US1] Implement handle_delete_command(args) in src/cli/main.py
- [x] T008 [US1] Register 'delete' command in handle_command() in src/cli/main.py
- [x] T009 [US1] Add delete_task to imports in src/cli/main.py
- [x] T010 [US1] Run tests to verify US1 implementation in tests/

**Checkpoint**: ✅ User Story 1 complete - users can delete tasks by ID

---

## Phase 4: User Story 2 - Error Handling Non-existent Task (Priority: P2)

**Goal**: Display clear error message when user tries to delete a task that doesn't exist

**Independent Test**: Attempt to delete non-existent ID, verify "Error: Task ID not found" message

### Tests for User Story 2 (TDD - RED Phase)

- [x] T011 [P] [US2] Write unit test for delete_task not found in tests/unit/test_task_service.py
- [x] T012 [P] [US2] Write integration test for delete not found error in tests/integration/test_cli.py

### Implementation for User Story 2 (TDD - GREEN Phase)

- [x] T013 [US2] Verify error handling in delete_task returns "Error: Task ID not found" (already implemented in T003)
- [x] T014 [US2] Verify CLI passes through error message correctly (already implemented in T007)
- [x] T015 [US2] Run tests to verify US2 error handling in tests/

**Checkpoint**: ✅ User Story 2 complete - non-existent ID errors handled correctly

---

## Phase 5: User Story 3 - Invalid Input Handling (Priority: P3)

**Goal**: Display helpful error messages for invalid input (non-integer IDs, missing arguments)

**Independent Test**: Enter `delete abc` or `delete` with no args, verify "Error: Invalid task ID" message

### Tests for User Story 3 (TDD - RED Phase)

- [x] T016 [P] [US3] Write integration test for delete invalid ID in tests/integration/test_cli.py
- [x] T017 [P] [US3] Write integration test for delete no args in tests/integration/test_cli.py

### Implementation for User Story 3 (TDD - GREEN Phase)

- [x] T018 [US3] Verify handle_delete_command handles non-integer ID (already implemented in T007)
- [x] T019 [US3] Verify handle_delete_command handles missing args (already implemented in T007)
- [x] T020 [US3] Run tests to verify US3 input validation in tests/

**Checkpoint**: ✅ User Story 3 complete - all invalid inputs handled with appropriate errors

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final integration and help text updates

- [x] T021 Update CLI help text to include delete command in src/cli/main.py
- [x] T022 Run full test suite to verify all features still work in tests/
- [x] T023 Manual verification of delete command per quickstart.md

**Status**: ✅ COMPLETE - 56 tests passing

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: SKIPPED - existing infrastructure
- **Foundational (Phase 2)**: No dependencies - can start immediately
- **User Stories (Phase 3-5)**: All depend on Foundational phase (T001-T003) completion
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends only on Foundational (T003) - No dependencies on other stories
- **User Story 2 (P2)**: Depends on Foundational (T003) - Uses same error handling in delete_task
- **User Story 3 (P3)**: Depends on US1 (T007) - Uses same CLI handler

### Within Each User Story (TDD Flow)

1. Write failing tests (RED)
2. Implement to pass tests (GREEN)
3. Run tests to verify
4. Story complete before moving to next priority

### Parallel Opportunities

- T001 and T002 can run in parallel (different test cases, same file but no conflict)
- T004, T005, T006 can run in parallel (different test cases)
- T011 and T012 can run in parallel
- T016 and T017 can run in parallel

---

## Parallel Example: Foundational Phase

```bash
# Launch all foundational tests together:
Task: "Write unit test for delete_task returns deleted task in tests/unit/test_task_service.py"
Task: "Write unit test for delete_task removes task from list in tests/unit/test_task_service.py"

# Then implement:
Task: "Implement delete_task(task_id) function in src/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2: Foundational (T001-T003)
2. Complete Phase 3: User Story 1 (T004-T010)
3. **STOP and VALIDATE**: Test delete command works
4. Deploy/demo if ready

### Incremental Delivery

1. Complete Foundational → `delete_task()` function exists
2. Add User Story 1 → Test delete command → MVP Complete!
3. Add User Story 2 → Verify error handling
4. Add User Story 3 → Verify input validation
5. Polish → Update help text, final verification

---

## Summary

| Phase | Tasks | Description | Status |
|-------|-------|-------------|--------|
| 1 | 0 | Setup (skipped - existing) | ✅ |
| 2 | 3 | Foundational (T001-T003) | ✅ |
| 3 | 7 | User Story 1 - Delete Task (T004-T010) | ✅ |
| 4 | 5 | User Story 2 - Not Found Error (T011-T015) | ✅ |
| 5 | 5 | User Story 3 - Invalid Input (T016-T020) | ✅ |
| 6 | 3 | Polish (T021-T023) | ✅ |
| **Total** | **23** | | **✅ COMPLETE** |

---

## Notes

- [P] tasks = different files or test cases, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable and testable
- TDD: Verify tests fail before implementing
- Commit after each task or logical group
- Reuses existing `find_task_by_id()` from Update Task feature
