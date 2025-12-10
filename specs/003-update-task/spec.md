# Feature Specification: Update Task

**Feature Branch**: `003-update-task`
**Created**: 2025-12-07
**Status**: Draft
**Input**: User description: "Allow the user to update the title and/or description of an existing task using its ID"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Update Task Title and Description (Priority: P1)

As a user, I want to update both the title and description of an existing task so that I can correct mistakes or refine task details.

**Why this priority**: This is the primary use case - users most commonly need to update task information when requirements change or they made an error.

**Independent Test**: Can be fully tested by creating a task, then updating it with new title and description, verifying the changes persist and confirmation message displays.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists with title "Buy groceries" and description "Milk, eggs", **When** I run `update 1 "Buy groceries and fruits" "Milk, eggs, apples"`, **Then** the task is updated and I see "Task [1] updated successfully."

2. **Given** a task with ID 1 exists, **When** I update it with a new title and description, **Then** the task ID and status remain unchanged.

---

### User Story 2 - Update Task Title Only (Priority: P2)

As a user, I want to update only the title of a task while keeping the description unchanged.

**Why this priority**: Common scenario when the task name needs clarification but the details are already correct.

**Independent Test**: Can be tested by creating a task, updating only the title while leaving description empty, verifying only the title changes.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists with title "Call mom" and description "Discuss weekend plans", **When** I run `update 1 "Call mom today" ""`, **Then** the title updates to "Call mom today" and description remains "Discuss weekend plans".

---

### User Story 3 - Update Task Description Only (Priority: P2)

As a user, I want to update only the description of a task while keeping the title unchanged.

**Why this priority**: Common scenario when task details need refinement but the task name is already clear.

**Independent Test**: Can be tested by creating a task, updating only the description while leaving title empty, verifying only the description changes.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists with title "Buy groceries" and description "Milk", **When** I run `update 1 "" "Milk, eggs, bread"`, **Then** the description updates and title remains "Buy groceries".

---

### User Story 4 - Error Handling for Invalid Updates (Priority: P3)

As a user, I want clear error messages when I attempt invalid updates so that I understand what went wrong.

**Why this priority**: Error handling improves user experience but is secondary to core functionality.

**Independent Test**: Can be tested by attempting various invalid update scenarios and verifying appropriate error messages.

**Acceptance Scenarios**:

1. **Given** no task with ID 5 exists, **When** I run `update 5 "New title" ""`, **Then** I see "Error: Task ID not found".

2. **Given** a task with ID 1 exists, **When** I run `update 1 "" ""`, **Then** I see "Error: Nothing to update".

---

### Edge Cases

- What happens when user provides a non-integer ID? Display "Error: Invalid task ID"
- What happens when user provides a negative ID? Display "Error: Task ID not found"
- How does system handle whitespace-only title? Treat as empty (nothing to update for that field)
- How does system handle very long titles/descriptions? Accept without length limit (in-memory only)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to update a task by its ID
- **FR-002**: System MUST accept task ID as first argument (required)
- **FR-003**: System MUST accept new title as second argument (optional)
- **FR-004**: System MUST accept new description as third argument (optional)
- **FR-005**: System MUST display "Task [ID] updated successfully." on successful update
- **FR-006**: System MUST display "Error: Task ID not found" when ID does not exist
- **FR-007**: System MUST display "Error: Nothing to update" when both title and description are empty
- **FR-008**: System MUST preserve task ID after update (IDs are immutable)
- **FR-009**: System MUST preserve task status after update (status unchanged by update command)
- **FR-010**: System MUST only update provided fields (empty string means "keep current value")

### Key Entities

- **Task**: Existing entity with ID (integer), Title (string), Description (string), Status (boolean). Update operation modifies Title and/or Description only.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can update any task in under 5 seconds
- **SC-002**: All update operations provide immediate feedback (success or error message)
- **SC-003**: Updated tasks display correctly in view command with new values
- **SC-004**: 100% of error scenarios display appropriate user-friendly messages

## Assumptions

- Empty string for title or description means "do not update this field"
- Whitespace-only values are treated as empty (no update for that field)
- Task IDs are always positive integers
- The `update` command follows the same CLI parsing as `add` command (shlex-based)
