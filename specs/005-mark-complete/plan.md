# Implementation Plan: Mark Complete/Incomplete

**Branch**: `005-mark-complete` | **Date**: 2025-12-07 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/005-mark-complete/spec.md`

## Summary

Implement a toggle command (`complete <id>`) that switches a task's status between Complete (True) and Incomplete (False). This is the final feature (005) of the Todo app, reusing existing `find_task_by_id()` infrastructure and the task's existing `status` boolean field.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (Python standard library only per constitution)
**Storage**: In-memory list (existing `tasks` list in task_service.py)
**Testing**: pytest
**Target Platform**: Console/CLI
**Project Type**: Single project
**Performance Goals**: N/A (simple toggle operation)
**Constraints**: No external dependencies, in-memory only
**Scale/Scope**: Single-user console app

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Verification |
|-----------|--------|--------------|
| I. Task Representation | ✅ PASS | Uses existing 4-attribute structure (id, title, description, status). No new attributes needed. |
| II. Data Integrity | ✅ PASS | Task ID validated via existing `find_task_by_id()`. Status toggle preserves all other fields. |
| III. Simplicity | ✅ PASS | Single toggle function in task_service.py, single CLI handler. No external dependencies. |
| IV. Test-First Development | ✅ PASS | Tests will be written before implementation following Red-Green-Refactor cycle. |

**Gate Status**: ✅ ALL PASS - Proceed to implementation

## Project Structure

### Documentation (this feature)

```text
specs/005-mark-complete/
├── spec.md              # Feature specification ✅
├── plan.md              # This file ✅
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── checklists/
│   └── requirements.md  # Requirements checklist ✅
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py          # Task entity (existing, unchanged)
├── services/
│   └── task_service.py  # ADD: toggle_task_status() function
├── cli/
│   └── main.py          # ADD: handle_complete_command(), register 'complete' command
└── lib/
    └── id_generator.py  # ID generator (existing, unchanged)

tests/
├── integration/
│   └── test_cli.py      # ADD: TestCliCompleteCommand class
└── unit/
    └── test_task_service.py  # ADD: TestToggleTaskStatus class
```

**Structure Decision**: Single project structure (existing). New code follows established patterns from Update Task (003) and Delete Task (004) features.

## Implementation Approach

### Phase 1: Service Layer (toggle_task_status)

Add `toggle_task_status()` function to `task_service.py`:
- Reuse existing `find_task_by_id()` for task lookup
- Toggle the `status` field: `task["status"] = not task["status"]`
- Return the task with new status, or error message if not found

**Pattern follows**: `delete_task()` and `update_task()` implementations

### Phase 2: CLI Layer (handle_complete_command)

Add `handle_complete_command()` function to `main.py`:
- Parse task ID from args (integer required)
- Call `toggle_task_status(task_id)`
- Format output based on new status:
  - "Task [ID] marked as Complete." (if status is now True)
  - "Task [ID] marked as Incomplete." (if status is now False)

**Pattern follows**: `handle_delete_command()` implementation

### Phase 3: CLI Registration

- Import `toggle_task_status` from task_service
- Add `elif command == "complete":` handler in `handle_command()`
- Update help text in `main()` function

## Key Functions

| Function | Location | Purpose |
|----------|----------|---------|
| `toggle_task_status(task_id)` | task_service.py | Toggle status boolean, return task or error |
| `handle_complete_command(args)` | main.py | Parse ID, call service, format output |

## Error Handling

| Error Condition | Message | Source |
|-----------------|---------|--------|
| Non-existent ID | "Error: Task ID not found" | toggle_task_status() |
| Invalid ID format | "Error: Invalid task ID" | handle_complete_command() |
| Missing ID argument | "Error: Invalid task ID" | handle_complete_command() |

## Test Strategy

Following TDD (Red-Green-Refactor):

1. **Unit Tests** (test_task_service.py):
   - `test_toggle_task_status_to_complete` - Incomplete → Complete
   - `test_toggle_task_status_to_incomplete` - Complete → Incomplete
   - `test_toggle_task_status_not_found` - Non-existent ID returns error

2. **Integration Tests** (test_cli.py):
   - `test_complete_command_marks_complete` - CLI toggle to complete
   - `test_complete_command_marks_incomplete` - CLI toggle back to incomplete
   - `test_complete_command_not_found` - CLI with invalid ID
   - `test_complete_command_invalid_id` - CLI with non-integer ID
   - `test_complete_command_no_args` - CLI with no arguments
   - `test_complete_visible_in_view` - Status change reflected in view output

## Complexity Tracking

> **No violations detected** - Implementation follows established patterns

| Aspect | Complexity | Justification |
|--------|-----------|---------------|
| New functions | 2 | Minimum needed: service + CLI handler |
| New tests | ~9 | Cover all user stories and edge cases |
| Files modified | 4 | task_service.py, main.py, test files |

## Dependencies

```
Existing infrastructure (no changes needed):
├── find_task_by_id() ← reuse for task lookup
├── Task entity ← status field already exists
├── CLI parsing ← shlex-based parsing exists
└── Test fixtures ← clear_tasks(), add_task() exist
```

## Risks and Mitigations

| Risk | Mitigation |
|------|------------|
| Toggle behavior unclear to users | Clear message states new status |
| ID validation edge cases | Reuse proven pattern from delete_task |

## Next Steps

1. Run `/sp.tasks` to generate detailed task breakdown
2. Implement following TDD (write tests first, then code)
3. Run `/sp.implement` to execute tasks
4. Run `/sp.git.commit_pr` to commit completed feature
