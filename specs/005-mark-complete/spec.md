# Feature Specification: Mark Complete/Incomplete

**Feature Branch**: `005-mark-complete`
**Created**: 2025-12-07
**Status**: Draft
**Input**: User description: "Feature: Mark Complete/Incomplete - Allow the user to toggle the status of a task"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Toggle Task to Complete (Priority: P1)

As a user, I want to mark a task as complete so that I can track my progress and see which tasks are done.

**Why this priority**: Core functionality - users need to mark tasks as done to track progress. This is the primary use case for a todo app.

**Independent Test**: Can be fully tested by adding a task, marking it complete, and verifying the status changes in the view output.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists with status Incomplete, **When** user enters `complete 1`, **Then** the task status changes to Complete and displays "Task [1] marked as Complete."
2. **Given** a task is marked complete, **When** user runs `view`, **Then** the task shows "Status: Complete" in the output.

---

### User Story 2 - Toggle Task Back to Incomplete (Priority: P2)

As a user, I want to mark a completed task as incomplete so that I can reopen tasks that need more work.

**Why this priority**: Important for workflow flexibility - users may need to revert a task's completion status.

**Independent Test**: Can be tested by marking a task complete, then running the command again to toggle it back to incomplete.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists with status Complete, **When** user enters `complete 1`, **Then** the task status changes to Incomplete and displays "Task [1] marked as Incomplete."
2. **Given** a task was toggled back to incomplete, **When** user runs `view`, **Then** the task shows "Status: Incomplete" in the output.

---

### User Story 3 - Error Handling for Non-existent Task (Priority: P3)

As a user, I want to see a clear error message when I try to mark a non-existent task so that I understand why the operation failed.

**Why this priority**: Edge case handling for robustness, not required for MVP functionality.

**Independent Test**: Can be tested by attempting to complete a task ID that doesn't exist and verifying the error message.

**Acceptance Scenarios**:

1. **Given** no task with ID 99 exists, **When** user enters `complete 99`, **Then** system displays "Error: Task ID not found"

---

### User Story 4 - Invalid Input Handling (Priority: P3)

As a user, I want to see helpful error messages when I provide invalid input so that I can correct my command.

**Why this priority**: Edge case handling for robustness.

**Independent Test**: Can be tested by providing non-integer values and verifying appropriate error messages.

**Acceptance Scenarios**:

1. **Given** user enters `complete abc`, **When** command is processed, **Then** system displays "Error: Invalid task ID"
2. **Given** user enters `complete` with no arguments, **When** command is processed, **Then** system displays "Error: Invalid task ID"

---

### Edge Cases

- What happens when user marks the only task complete? (Task status changes, list still shows one task with Complete status)
- What happens when user provides extra arguments after the ID? (Extra arguments are ignored, toggle proceeds with the ID)
- What happens when task was just created? (Default status is Incomplete, first toggle makes it Complete)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST accept a `complete` command followed by a task ID
- **FR-002**: System MUST toggle the task status between Complete (True) and Incomplete (False)
- **FR-003**: System MUST display "Task [ID] marked as Complete." when status changes to Complete
- **FR-004**: System MUST display "Task [ID] marked as Incomplete." when status changes to Incomplete
- **FR-005**: System MUST display "Error: Task ID not found" when the specified ID does not exist
- **FR-006**: System MUST display "Error: Invalid task ID" when a non-integer value is provided
- **FR-007**: The status change MUST be immediately visible in the `view` command output

### Key Entities

- **Task**: Existing entity with id, title, description, and status attributes. The `complete` command modifies the status attribute (boolean: False=Incomplete, True=Complete).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can toggle task status in a single command (one-step operation)
- **SC-002**: Status changes are immediately reflected in the task list (verified by subsequent `view` command)
- **SC-003**: 100% of invalid inputs (non-integer IDs, missing IDs, non-existent IDs) produce appropriate error messages
- **SC-004**: Toggle operation is idempotent in behavior pattern (running twice returns to original state)

## Assumptions

- Task IDs are positive integers (consistent with existing implementation)
- The `complete` command follows the same parsing pattern as other commands (using shlex)
- Extra arguments after the task ID are silently ignored (consistent with other commands)
- The toggle behavior means the same command is used for both marking complete and incomplete

## Dependencies

- Existing `find_task_by_id()` function from Update Task feature can be reused
- CLI command parsing infrastructure already exists
- Task entity already has a `status` boolean field (False=Incomplete, True=Complete)

## Out of Scope

- Separate commands for mark-complete and mark-incomplete (single toggle command is used)
- Batch status updates (marking multiple tasks at once)
- Status history or completion timestamps
- Progress percentage or completion statistics
