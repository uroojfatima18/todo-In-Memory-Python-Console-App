# Tasks: Add Task

**Input**: Design documents from `/specs/001-add-task/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED per Constitution Principle IV (Test-First Development). Tests MUST be written before implementation (Red-Green-Refactor cycle).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below follow the structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure: src/models/, src/services/, src/cli/, src/lib/, tests/unit/, tests/integration/
- [x] T002 [P] Create src/__init__.py for package initialization
- [x] T003 [P] Create src/models/__init__.py for models package
- [x] T004 [P] Create src/services/__init__.py for services package
- [x] T005 [P] Create src/cli/__init__.py for cli package
- [x] T006 [P] Create src/lib/__init__.py for lib package
- [x] T007 [P] Create tests/__init__.py for tests package
- [x] T008 [P] Create tests/unit/__init__.py for unit tests package
- [x] T009 [P] Create tests/integration/__init__.py for integration tests package

**Checkpoint**: Project structure ready for implementation ✅

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T010 Create ID generator module with get_next_id() function in src/lib/id_generator.py
- [x] T011 Create Task creation helper function (create_task) in src/models/task.py
- [x] T012 Create in-memory task storage (tasks list) in src/services/task_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin ✅

---

## Phase 3: User Story 1 - Add Task with Title and Description (Priority: P1)

**Goal**: Users can add a task with a title (required) and optional description to the task list

**Independent Test**: Run `add "Buy groceries" "Milk, eggs"` and verify task created with ID=1, correct title/description, status=False, and confirmation message displayed

### Tests for User Story 1 (REQUIRED per Constitution)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T013 [P] [US1] Write unit test for create_task() with valid title and description in tests/unit/test_task.py
- [x] T014 [P] [US1] Write unit test for create_task() with title only (description defaults to empty) in tests/unit/test_task.py
- [x] T015 [P] [US1] Write unit test for add_task() returns task with auto-incremented ID in tests/unit/test_task_service.py
- [x] T016 [P] [US1] Write unit test for add_task() appends task to storage list in tests/unit/test_task_service.py
- [x] T017 [P] [US1] Write unit test for sequential ID generation (1, 2, 3...) in tests/unit/test_task_service.py
- [x] T018 [US1] Write integration test for CLI add command with title and description in tests/integration/test_cli.py

### Implementation for User Story 1

- [x] T019 [US1] Implement create_task(id, title, description, status) in src/models/task.py (make T013, T014 pass)
- [x] T020 [US1] Implement add_task(title, description) in src/services/task_service.py (make T015, T016, T017 pass)
- [x] T021 [US1] Implement CLI command parser using shlex in src/cli/main.py
- [x] T022 [US1] Implement add command handler in src/cli/main.py that calls add_task()
- [x] T023 [US1] Implement success output format "Task added: [ID] Title: <title>" in src/cli/main.py (make T018 pass)

**Checkpoint**: User Story 1 complete - users can add tasks with title and description ✅

---

## Phase 4: User Story 2 - Error Handling for Empty Title (Priority: P2)

**Goal**: Users receive clear error feedback when attempting to add a task without a valid title

**Independent Test**: Run `add "" "description"` and verify error message displayed, no task created

### Tests for User Story 2 (REQUIRED per Constitution)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T024 [P] [US2] Write unit test for validate_title() returns False for empty string in tests/unit/test_task_service.py
- [x] T025 [P] [US2] Write unit test for validate_title() returns False for whitespace-only string in tests/unit/test_task_service.py
- [x] T026 [P] [US2] Write unit test for validate_title() returns True for valid title in tests/unit/test_task_service.py
- [x] T027 [P] [US2] Write unit test for add_task() raises/returns error for empty title in tests/unit/test_task_service.py
- [x] T028 [US2] Write integration test for CLI add command with empty title shows error in tests/integration/test_cli.py
- [x] T029 [US2] Write integration test for CLI add command with whitespace title shows error in tests/integration/test_cli.py

### Implementation for User Story 2

- [x] T030 [US2] Implement validate_title(title) function in src/services/task_service.py (make T024, T025, T026 pass)
- [x] T031 [US2] Update add_task() to validate title before creating task in src/services/task_service.py (make T027 pass)
- [x] T032 [US2] Implement error output "Error: Task title cannot be empty" in src/cli/main.py (make T028, T029 pass)

**Checkpoint**: User Story 2 complete - error handling for empty titles works ✅

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final cleanup and verification

- [x] T033 [P] Verify all unit tests pass: pytest tests/unit/
- [x] T034 [P] Verify all integration tests pass: pytest tests/integration/
- [x] T035 Run quickstart.md validation steps manually
- [x] T036 Code cleanup: remove any debug statements, ensure consistent formatting

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately ✅
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories ✅
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion ✅
- **User Story 2 (Phase 4)**: Depends on Foundational phase completion (can run parallel to US1 if needed) ✅
- **Polish (Phase 5)**: Depends on all user stories being complete ✅

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories ✅
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds on US1's add_task but tests are independent ✅

### Within Each User Story

- Tests MUST be written and FAIL before implementation (Constitution Principle IV) ✅
- Models before services ✅
- Services before CLI ✅
- Core implementation before output formatting ✅

### Parallel Opportunities

- All Setup tasks T002-T009 can run in parallel ✅
- All US1 test tasks T013-T017 can run in parallel ✅
- All US2 test tasks T024-T027 can run in parallel ✅
- T033 and T034 can run in parallel ✅

---

## Parallel Example: User Story 1 Tests

```bash
# Launch all unit tests for User Story 1 together:
Task: "Write unit test for create_task() with valid title and description in tests/unit/test_task.py"
Task: "Write unit test for create_task() with title only in tests/unit/test_task.py"
Task: "Write unit test for add_task() returns task with auto-incremented ID in tests/unit/test_task_service.py"
Task: "Write unit test for add_task() appends task to storage list in tests/unit/test_task_service.py"
Task: "Write unit test for sequential ID generation in tests/unit/test_task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup ✅
2. Complete Phase 2: Foundational ✅
3. Complete Phase 3: User Story 1 (Tests first, then implementation) ✅
4. **STOP and VALIDATE**: Run all tests, verify add command works ✅
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready ✅
2. Add User Story 1 → Test independently → MVP ready! ✅
3. Add User Story 2 → Test independently → Error handling complete ✅
4. Each story adds value without breaking previous stories ✅

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable and testable
- Tests MUST fail before implementing (Red-Green-Refactor)
- Commit after each task or logical group
- Constitution Principle IV mandates test-first development

---

## Implementation Summary

**Status**: ✅ ALL TASKS COMPLETE

**Test Results**: 18/18 tests passing
- Unit tests: 13 passed
- Integration tests: 5 passed

**Files Created**:
- src/lib/id_generator.py
- src/models/task.py
- src/services/task_service.py
- src/cli/main.py
- tests/unit/test_task.py
- tests/unit/test_task_service.py
- tests/integration/test_cli.py
