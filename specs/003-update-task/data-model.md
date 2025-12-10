# Data Model: Update Task Feature

**Feature**: 003-update-task
**Date**: 2025-12-07

## Entities

### Task (Existing)

No changes to the Task entity structure. Update operation modifies existing task in-place.

```python
{
    "id": int,           # Immutable, never changes on update
    "title": str,        # Updatable
    "description": str,  # Updatable
    "status": bool       # Not modified by update command
}
```

## New Functions

### find_task_by_id(task_id: int) -> dict | None

Locate a task in the in-memory list by its ID.

**Input**:
- `task_id` (int): The ID to search for

**Output**:
- `dict`: The task dictionary if found
- `None`: If no task with that ID exists

**Behavior**:
```python
def find_task_by_id(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None
```

### update_task(task_id: int, new_title: str | None, new_description: str | None) -> dict | str

Update a task's title and/or description.

**Input**:
- `task_id` (int): ID of task to update
- `new_title` (str | None): New title, or empty/None to skip
- `new_description` (str | None): New description, or empty/None to skip

**Output**:
- `dict`: Updated task on success
- `str`: Error message on failure

**Behavior**:
```python
def update_task(task_id, new_title, new_description):
    # Normalize: whitespace-only = empty
    title_to_update = new_title.strip() if new_title else ""
    desc_to_update = new_description.strip() if new_description else ""

    # Check if anything to update
    if not title_to_update and not desc_to_update:
        return "Error: Nothing to update"

    # Find task
    task = find_task_by_id(task_id)
    if task is None:
        return "Error: Task ID not found"

    # Apply updates (only non-empty values)
    if title_to_update:
        task["title"] = title_to_update
    if desc_to_update:
        task["description"] = desc_to_update

    return task
```

## Validation Rules

| Field | Validation | Error |
|-------|------------|-------|
| task_id | Must be valid integer | "Error: Invalid task ID" |
| task_id | Must exist in list | "Error: Task ID not found" |
| new_title | Whitespace-only treated as empty | (no error, just skip) |
| new_description | Whitespace-only treated as empty | (no error, just skip) |
| Both fields | At least one must be non-empty | "Error: Nothing to update" |

## State Transitions

```
Task exists with ID → update_task(ID, title, desc) → Task modified in-place
                                                    ↓
                                                 ID unchanged
                                                 Status unchanged
                                                 Title/Desc updated
```

## Relationships

- Update operation uses `find_task_by_id()` for lookup
- Update modifies task in the existing `tasks` list (no new objects created)
- Updated task visible immediately via `get_all_tasks()` and `view` command
