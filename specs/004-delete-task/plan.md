# Implementation Plan: Delete Task

**Branch**: `004-delete-task` | **Date**: 2025-12-07 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/004-delete-task/spec.md`

## Summary

Implement the Delete Task feature allowing users to remove tasks by ID from the in-memory task list. The feature adds a `delete_task()` service function and `handle_delete_command()` CLI handler, reusing the existing `find_task_by_id()` function from Update Task. Core functionality removes a task from the list with appropriate success/error messaging.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (Python standard library only)
**Storage**: In-memory list (existing `tasks` list in task_service.py)
**Testing**: pytest
**Target Platform**: Console/CLI (Windows/Linux/macOS)
**Project Type**: Single project
**Performance Goals**: N/A (interactive console app)
**Constraints**: No external dependencies, in-memory only
**Scale/Scope**: Single user, ephemeral data

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Task Representation | ✅ PASS | Delete operates on existing 4-attribute task model, no changes to structure |
| II. Data Integrity | ✅ PASS | Task removal from list, IDs not reused (existing ID generator continues from last value) |
| III. Simplicity | ✅ PASS | Single function in service layer + CLI handler, no external dependencies |
| IV. Test-First Development | ✅ PASS | TDD workflow: unit tests for delete_task, integration tests for CLI |

**Gate Status**: ✅ PASSED - All principles satisfied

## Project Structure

### Documentation (this feature)

```text
specs/004-delete-task/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── checklists/          # Validation checklists
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py           # Task model (existing, no changes)
├── services/
│   └── task_service.py   # Add delete_task() function
├── cli/
│   └── main.py           # Add handle_delete_command() + register command
└── lib/
    └── id_generator.py   # Existing, no changes

tests/
├── integration/
│   └── test_cli.py       # Add TestCliDeleteCommand class
└── unit/
    └── test_task_service.py  # Add TestDeleteTask class
```

**Structure Decision**: Single project structure maintained, consistent with existing Add/View/Update features.

## Design Decisions

### 1. Service Layer Function

```python
def delete_task(task_id):
    """
    Delete a task by ID.

    Args:
        task_id: Integer ID of task to delete

    Returns:
        dict: The deleted task on success
        str: Error message on failure
    """
```

**Rationale**: Follows existing pattern from `update_task()` - returns the entity on success, error string on failure.

### 2. Reuse find_task_by_id()

The existing `find_task_by_id()` function from Update Task feature will be reused to locate the task before deletion. This maintains DRY principle and consistency.

### 3. List Removal Strategy

Use Python's `list.remove()` method to remove the task from the in-memory list. Since we have the task object from `find_task_by_id()`, direct removal is straightforward.

### 4. CLI Handler Pattern

```python
def handle_delete_command(args):
    """Handle the 'delete' command."""
```

**Rationale**: Follows exact pattern from `handle_update_command()`:
1. Validate args length
2. Parse integer ID (catch ValueError)
3. Call service function
4. Return appropriate message

## Function Specifications

### delete_task(task_id) - Service Layer

| Input | Output | Behavior |
|-------|--------|----------|
| Valid existing ID | `{"id": N, "title": "...", ...}` | Remove task from list, return deleted task |
| Non-existent ID | `"Error: Task ID not found"` | No modification, return error |

### handle_delete_command(args) - CLI Layer

| Input | Output |
|-------|--------|
| `["2"]` (valid ID exists) | `"Task [2] deleted successfully."` |
| `["99"]` (ID not found) | `"Error: Task ID not found"` |
| `["abc"]` (non-integer) | `"Error: Invalid task ID"` |
| `[]` (no args) | `"Error: Invalid task ID"` |

## Test Plan Summary

### Unit Tests (test_task_service.py)

| Test ID | Description | Scenario |
|---------|-------------|----------|
| T001 | Delete existing task | Task removed, returns deleted task |
| T002 | Delete non-existent ID | Returns error string |
| T003 | Delete preserves other tasks | Only target task removed |
| T004 | Deleted task not in get_all_tasks | Verification after delete |

### Integration Tests (test_cli.py)

| Test ID | Description | Command |
|---------|-------------|---------|
| T005 | Delete command success | `delete 1` → "Task [1] deleted successfully." |
| T006 | Delete not found | `delete 99` → "Error: Task ID not found" |
| T007 | Delete invalid ID | `delete abc` → "Error: Invalid task ID" |
| T008 | Delete no args | `delete` → "Error: Invalid task ID" |
| T009 | Delete visible in view | After delete, task not in view |

## Complexity Tracking

> No violations - all gates passed without justification needed.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |

## Dependencies on Previous Features

- **find_task_by_id()**: From Update Task (003), reused for locating task
- **tasks list**: From Add Task (001), the in-memory storage
- **CLI infrastructure**: From Add Task (001), command parsing and routing
