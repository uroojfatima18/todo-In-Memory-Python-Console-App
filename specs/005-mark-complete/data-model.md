# Data Model: Mark Complete/Incomplete

**Feature**: 005-mark-complete
**Date**: 2025-12-07
**Status**: Complete

## Overview

This feature operates on the existing Task entity without modifications. The `status` field already exists and is used for tracking completion state.

## Existing Entity: Task

```python
# No changes - uses existing structure
task = {
    "id": int,          # Auto-generated, unique, sequential
    "title": str,       # Non-empty string
    "description": str, # Optional string (can be empty)
    "status": bool      # False=Incomplete, True=Complete
}
```

### Status Field Behavior

| Value | Display Text | Initial State |
|-------|--------------|---------------|
| `False` | "Incomplete" | Default when task created |
| `True` | "Complete" | After first toggle |

### Toggle Operation

```python
# Before toggle
task = {"id": 1, "title": "Test", "description": "", "status": False}

# After toggle_task_status(1)
task = {"id": 1, "title": "Test", "description": "", "status": True}

# After second toggle_task_status(1)
task = {"id": 1, "title": "Test", "description": "", "status": False}
```

## Data Flow

```
User Input          Service Layer           Storage
-----------         -------------           -------
complete 1    →     toggle_task_status(1)   →   tasks[i]["status"] = not tasks[i]["status"]
              ←     return task (updated)   ←
```

## Validation Rules

| Rule | Source | Error Message |
|------|--------|---------------|
| Task ID must exist | `find_task_by_id()` | "Error: Task ID not found" |
| Task ID must be integer | CLI handler | "Error: Invalid task ID" |
| Task ID must be provided | CLI handler | "Error: Invalid task ID" |

## State Transitions

```
                    ┌─────────────┐
                    │  Incomplete │
                    │ (status=F)  │
                    └──────┬──────┘
                           │
                    complete <id>
                           │
                           ▼
                    ┌─────────────┐
                    │   Complete  │
                    │ (status=T)  │
                    └──────┬──────┘
                           │
                    complete <id>
                           │
                           ▼
                    ┌─────────────┐
                    │  Incomplete │
                    │ (status=F)  │
                    └─────────────┘
```

## No Schema Changes Required

The existing Task entity fully supports this feature:
- `status` boolean field exists
- `format_task()` already displays "Complete"/"Incomplete"
- No migration or data transformation needed
