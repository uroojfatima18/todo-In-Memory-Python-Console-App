# Data Model: Delete Task

**Feature**: 004-delete-task
**Date**: 2025-12-07

## Entity: Task (Existing - No Changes)

The Delete Task feature operates on the existing Task entity. No modifications to the data model are required.

### Task Attributes

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| id | integer | Auto-incremented, unique, immutable | Assigned by system |
| title | string | Non-empty, required | User-provided |
| description | string | Optional (can be empty) | User-provided |
| status | boolean | False=incomplete, True=complete | Default: False |

### State Transitions

```
[Task Exists] --delete_task(id)--> [Task Removed]
                                        |
                                        v
                              (Task no longer in list)
                              (ID not reused)
```

## Storage: In-Memory List (Existing)

```python
# src/services/task_service.py
tasks = []  # Global list of task dictionaries
```

### Delete Operation Effect

```python
# Before delete_task(2)
tasks = [
    {"id": 1, "title": "Task 1", "description": "...", "status": False},
    {"id": 2, "title": "Task 2", "description": "...", "status": False},  # <- Target
    {"id": 3, "title": "Task 3", "description": "...", "status": True}
]

# After delete_task(2)
tasks = [
    {"id": 1, "title": "Task 1", "description": "...", "status": False},
    {"id": 3, "title": "Task 3", "description": "...", "status": True}
]
# Task 2 removed, ID 2 never reused
```

## Validation Rules

| Rule | Enforcement | Error |
|------|-------------|-------|
| ID must be integer | CLI layer (parseInt) | "Error: Invalid task ID" |
| ID must exist | Service layer (find_task_by_id) | "Error: Task ID not found" |

## Relationships

- **ID Generator**: Continue from last value (IDs not recycled)
- **View Command**: Deleted tasks excluded from output
- **Other Tasks**: Unaffected by deletion

## Integrity Constraints

1. **Atomicity**: Delete either succeeds completely or fails with no side effects
2. **Isolation**: Each delete operates on single task
3. **No Cascade**: No dependent entities to clean up
4. **ID Permanence**: Once assigned, ID never reused (even after deletion)
