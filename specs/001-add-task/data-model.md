# Data Model: Add Task Feature

**Feature**: 001-add-task
**Date**: 2025-12-07

## Entities

### Task

Represents a single item to be tracked in the todo list.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | Required, auto-generated, unique, sequential, never reused | Unique identifier |
| `title` | `str` | Required, non-empty (not whitespace-only) | Brief task description |
| `description` | `str` | Optional, defaults to empty string | Additional details |
| `status` | `bool` | Required, defaults to `False` | Completion state (`False` = incomplete, `True` = complete) |

**Representation** (Python dictionary):
```python
{
    "id": int,
    "title": str,
    "description": str,
    "status": bool
}
```

**Example**:
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "status": False
}
```

### Task List (Storage)

In-memory list holding all Task entities.

| Property | Type | Description |
|----------|------|-------------|
| `tasks` | `list[dict]` | Ordered collection of Task dictionaries |

**Behavior**:
- Initialized as empty list at application start
- Tasks appended in order of creation
- Data lost on application exit (no persistence)

### ID Counter

Tracks the next available ID for task creation.

| Property | Type | Initial Value | Description |
|----------|------|---------------|-------------|
| `next_id` | `int` | `1` | Counter for auto-incrementing task IDs |

**Behavior**:
- Incremented after each task creation
- Never decremented (IDs never reused after deletion)

## Validation Rules

### Title Validation

| Rule | Implementation |
|------|----------------|
| Non-empty | `title is not None and title.strip() != ""` |
| Error message | `"Error: Task title cannot be empty"` |

### ID Generation

| Rule | Implementation |
|------|----------------|
| Auto-increment | `id = next_id; next_id += 1` |
| Never reuse | Counter only increments, never decrements |
| Start from 1 | Initial `next_id = 1` |

## State Transitions

### Task Creation Flow

```
[User Input] → [Parse Command] → [Validate Title] → [Generate ID] → [Create Task] → [Append to List] → [Display Confirmation]
                                        ↓ (invalid)
                                 [Display Error]
```

| State | Condition | Next State |
|-------|-----------|------------|
| Parse Command | Input received | Validate Title |
| Validate Title | Title valid (non-empty) | Generate ID |
| Validate Title | Title invalid (empty/whitespace) | Display Error |
| Generate ID | Always | Create Task |
| Create Task | Always | Append to List |
| Append to List | Always | Display Confirmation |
| Display Error | Always | Await Next Input |
| Display Confirmation | Always | Await Next Input |

## Relationships

```
┌─────────────────┐     contains     ┌─────────────┐
│   Task List     │ ───────────────> │    Task     │
│   (list)        │      0..*        │   (dict)    │
└─────────────────┘                  └─────────────┘
                                            │
                                            │ uses
                                            ▼
                                     ┌─────────────┐
                                     │ ID Counter  │
                                     │   (int)     │
                                     └─────────────┘
```

## Constitution Compliance

| Principle | Requirement | Model Compliance |
|-----------|-------------|------------------|
| I. Task Representation | Exactly 4 attributes | ✅ id, title, description, status |
| II. Data Integrity | Sequential IDs, never reused | ✅ ID counter only increments |
| III. Simplicity | In-memory, no external deps | ✅ Python dict and list |
| IV. Test-First | Testable model | ✅ Simple dict structure |
