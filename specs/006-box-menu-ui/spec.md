# Feature Specification: Box-Style CLI Menu UI

**Feature Branch**: `006-box-menu-ui`
**Created**: 2025-12-09
**Status**: Draft
**Input**: User description: "Show a colored, boxed, table-style interactive menu on app start. Users must navigate via menu, not by typing long commands."

## Clarifications

### Session 2025-12-09

- Q: What should happen when a user submits empty input during data entry prompts? → A: Show error message and re-prompt (require non-empty input)
- Q: What is the maximum number of tasks the system should support? → A: Maximum 99 tasks (enforces 2-digit ID constraint strictly)
- Q: Should the prompt support any text commands besides numeric menu selection (1-7)? → A: No commands - only accept numbers 1-7 (prompt changed to "Select option (1-7) >")

## User Scenarios & Testing *(mandatory)*

### User Story 1 - View Main Menu on Startup (Priority: P1)

As a user, when I start the application, I see a colored box-style menu displaying all available options with a status bar showing task counts, so I can quickly understand what actions are available and the current state of my tasks.

**Why this priority**: This is the foundational entry point for all user interactions. Without the menu appearing on startup, users cannot access any functionality. It also provides immediate context via the status bar.

**Independent Test**: Can be fully tested by launching the application and verifying the boxed menu appears with correct formatting, colors, and status bar.

**Acceptance Scenarios**:

1. **Given** the application is started, **When** the main screen loads, **Then** a rectangular boxed menu appears with cyan borders
2. **Given** the application is started, **When** the main screen loads, **Then** a status bar displays above the menu showing "Status: <total> | <done> | <pending>" with actual task counts
3. **Given** the application is started, **When** the main screen loads, **Then** the menu displays 7 options in a table format with columns: No, Option, Description
4. **Given** the application is started, **When** the main screen loads, **Then** a prompt "Select option (1-7) >" appears below the menu

---

### User Story 2 - Navigate Using Menu Options (Priority: P1)

As a user, I want to select menu options by entering a number (1-7) so that I can perform task management actions without typing long commands.

**Why this priority**: Core navigation mechanism; without this, the menu is non-functional.

**Independent Test**: Can be tested by entering each number 1-7 and verifying the corresponding action is triggered.

**Acceptance Scenarios**:

1. **Given** the menu is displayed, **When** the user enters "1", **Then** the Add Task workflow is initiated
2. **Given** the menu is displayed, **When** the user enters "2", **Then** the View Tasks screen is displayed
3. **Given** the menu is displayed, **When** the user enters "3", **Then** the Mark Complete workflow is initiated
4. **Given** the menu is displayed, **When** the user enters "4", **Then** the Update Task workflow is initiated
5. **Given** the menu is displayed, **When** the user enters "5", **Then** the Delete Task workflow is initiated
6. **Given** the menu is displayed, **When** the user enters "6", **Then** the Help information is displayed
7. **Given** the menu is displayed, **When** the user enters "7", **Then** the application exits gracefully

---

### User Story 3 - View Tasks in Boxed Table (Priority: P2)

As a user, I want to view my tasks displayed in a formatted boxed table with ID, Title, and Description columns, so I can easily see my task list in an organized manner.

**Why this priority**: Essential for task visibility, but depends on menu navigation being functional first.

**Independent Test**: Can be tested by selecting option 2 and verifying tasks appear in a properly formatted boxed table.

**Acceptance Scenarios**:

1. **Given** tasks exist, **When** the user selects "View Tasks" (option 2), **Then** tasks are displayed in a boxed table with cyan borders
2. **Given** tasks exist, **When** viewing the task table, **Then** each task ID is displayed in 2-digit format (01, 02, etc.)
3. **Given** tasks exist, **When** viewing the task table, **Then** columns displayed are: ID, Title, Description (no Status column)
4. **Given** no tasks exist, **When** the user selects "View Tasks", **Then** an appropriate message is displayed in a styled box

---

### User Story 4 - Add Task via Boxed Input (Priority: P2)

As a user, I want to add a new task using styled input prompts within boxed frames, so the input experience is consistent with the overall UI.

**Why this priority**: Key functionality for task creation with proper UI styling.

**Independent Test**: Can be tested by selecting option 1 and completing the add task workflow.

**Acceptance Scenarios**:

1. **Given** the menu is displayed, **When** the user selects "Add Task" (option 1), **Then** a boxed input prompt appears for task title
2. **Given** a boxed input prompt is displayed, **When** the user enters a task title, **Then** a boxed input prompt appears for task description
3. **Given** valid inputs are provided, **When** the task is created successfully, **Then** a success message appears in green color
4. **Given** invalid input is provided, **When** validation fails, **Then** an error message appears in red color

---

### User Story 5 - Mark Task Complete via Boxed Input (Priority: P2)

As a user, I want to mark a task as complete using styled boxed input prompts, so I can track task completion with consistent UI.

**Why this priority**: Core task management functionality with proper styling.

**Independent Test**: Can be tested by selecting option 3 and completing the mark complete workflow.

**Acceptance Scenarios**:

1. **Given** tasks exist, **When** the user selects "Mark Complete" (option 3), **Then** a boxed input prompt appears asking for task ID
2. **Given** a valid task ID is entered, **When** the task is marked complete, **Then** a success message appears in green color
3. **Given** an invalid task ID is entered, **When** the operation fails, **Then** an error message appears in red color

---

### User Story 6 - Update Task via Boxed Input (Priority: P2)

As a user, I want to update an existing task using styled boxed input prompts, so I can modify task details with consistent UI.

**Why this priority**: Important for task management but less frequent than viewing or adding.

**Independent Test**: Can be tested by selecting option 4 and completing the update workflow.

**Acceptance Scenarios**:

1. **Given** tasks exist, **When** the user selects "Update Task" (option 4), **Then** a boxed input prompt appears asking for task ID
2. **Given** a valid task ID is entered, **When** prompted for new values, **Then** boxed input prompts appear for new title and description
3. **Given** valid updates are provided, **When** the task is updated, **Then** a success message appears in green color

---

### User Story 7 - Delete Task via Boxed Input (Priority: P2)

As a user, I want to delete a task using styled boxed input prompts, so I can remove tasks with consistent UI.

**Why this priority**: Important for task management but less frequent operation.

**Independent Test**: Can be tested by selecting option 5 and completing the delete workflow.

**Acceptance Scenarios**:

1. **Given** tasks exist, **When** the user selects "Delete Task" (option 5), **Then** a boxed input prompt appears asking for task ID
2. **Given** a valid task ID is entered, **When** the task is deleted, **Then** a success message appears in green color
3. **Given** an invalid task ID is entered, **When** the operation fails, **Then** an error message appears in red color

---

### User Story 8 - View Help Information (Priority: P3)

As a user, I want to view help information in a styled format, so I can understand how to use the application.

**Why this priority**: Supporting feature, not core functionality.

**Independent Test**: Can be tested by selecting option 6 and verifying help content appears.

**Acceptance Scenarios**:

1. **Given** the menu is displayed, **When** the user selects "Help" (option 6), **Then** help information is displayed in a styled box format

---

### Edge Cases

- What happens when terminal does not support ANSI colors? (Graceful fallback to non-colored output)
- What happens when user enters invalid input (not 1-7)? (Error message in red, re-display prompt)
- What happens when user enters non-numeric input? (Error message in red, re-display prompt)
- How does system handle empty task list when viewing tasks? (Display "No tasks found" message)
- What happens when terminal window is very narrow? (Text wrapping within box constraints)
- How does system handle task ID that doesn't exist? (Error message in red)
- What happens when user submits empty input during data entry? (Show error message in red and re-prompt; non-empty input is required for title fields)
- What happens when user tries to add a task when 99 tasks already exist? (Show error message indicating maximum task limit reached)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST display a rectangular boxed menu automatically on application startup
- **FR-002**: System MUST display a status bar above the menu showing total, done, and pending task counts in format "Status: <total> | <done> | <pending>"
- **FR-003**: System MUST display the menu as a boxed table with columns: No, Option, Description
- **FR-004**: System MUST include exactly 7 menu options: Add Task, View Tasks, Mark Complete, Update Task, Delete Task, Help, Exit
- **FR-005**: System MUST use cyan color for all box borders
- **FR-006**: System MUST use yellow color for table headers
- **FR-007**: System MUST use green color for success messages
- **FR-008**: System MUST use red color for error messages
- **FR-009**: System MUST display the prompt "Select option (1-7) >" below the menu and only accept numeric input 1-7
- **FR-010**: System MUST display tasks in a boxed table with columns: ID, Title, Description (no Status column)
- **FR-011**: System MUST display task IDs in 2-digit format (01, 02, 03, etc.)
- **FR-012**: System MUST use boxed input prompts for all data entry operations (Add, Update, Delete, Mark Complete)
- **FR-013**: System MUST NOT use raw print-based UI output
- **FR-014**: System MUST work consistently across Windows, Linux, and macOS terminals
- **FR-015**: System MUST return to the main menu after completing any operation (except Exit)
- **FR-016**: System MUST reject empty input for required fields (title) with an error message and re-prompt
- **FR-017**: System MUST enforce a maximum limit of 99 tasks and display an error when limit is reached

### Key Entities

- **Menu**: The main navigation interface containing options and status bar; displays as a boxed table
- **Status Bar**: Summary display showing task counts (total, done, pending)
- **Task Table**: View-only display of tasks in boxed format with ID, Title, Description columns
- **Input Prompt**: Styled boxed prompt for user data entry during operations

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can navigate all menu options using single numeric inputs (1-7) without typing command names
- **SC-002**: Menu displays correctly with visible box borders and colors on Windows, Linux, and macOS terminals
- **SC-003**: 100% of task IDs display in 2-digit format in the task view table
- **SC-004**: All user feedback (success/error) displays in appropriate colors (green for success, red for errors)
- **SC-005**: Users can complete any task operation (add, view, update, delete, mark complete) within 3 user inputs
- **SC-006**: Status bar accurately reflects current task counts (total, done, pending) after each operation
- **SC-007**: Application maintains consistent box styling across all screens and prompts

## Assumptions

- The existing task management functionality (add, view, update, delete, mark complete) is already implemented and this feature wraps it with a new UI
- ANSI escape codes are supported by target terminals (standard for modern terminals on all platforms)
- Standard library terminal handling is sufficient for the color and box drawing requirements
- Task IDs are sequential integers that can be formatted to 2 digits
- The existing task data structure includes fields for title, description, and completion status

## Out of Scope

- Mouse-based interaction
- Keyboard arrow navigation for menu selection
- Persistent configuration for color preferences
- Terminal size detection and dynamic resizing
- Rich text or markdown formatting within task descriptions
