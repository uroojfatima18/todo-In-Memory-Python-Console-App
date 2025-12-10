# CLI Contract: Add Task

**Feature**: 001-add-task
**Date**: 2025-12-07

## Command Specification

### `add` Command

Adds a new task to the in-memory task list.

#### Syntax

```
add <title> [description]
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `title` | string | Yes | Task title (must be quoted if contains spaces) |
| `description` | string | No | Task description (defaults to empty string) |

#### Input Format

Arguments are parsed using shell-style quoting:
- Quoted strings: `"Buy groceries"` → `Buy groceries`
- Unquoted single words: `test` → `test`
- Multiple words require quotes: `"Multiple words"` → `Multiple words`

#### Output Format

**Success Response**:
```
Task added: [<id>] Title: <title>
```

Where:
- `<id>` is the auto-generated sequential integer ID
- `<title>` is the task title as provided

**Example**:
```
Task added: [1] Title: Buy groceries
```

**Error Response** (empty title):
```
Error: Task title cannot be empty
```

## Request/Response Examples

### Example 1: Add task with title and description

**Input**:
```
add "Buy groceries" "Milk, eggs, bread"
```

**Output**:
```
Task added: [1] Title: Buy groceries
```

**State Change**:
```python
# Before: tasks = []
# After: tasks = [{"id": 1, "title": "Buy groceries", "description": "Milk, eggs, bread", "status": False}]
```

### Example 2: Add task with title only

**Input**:
```
add "Call mom"
```

**Output**:
```
Task added: [2] Title: Call mom
```

**State Change**:
```python
# Before: tasks = [{"id": 1, ...}]
# After: tasks = [{"id": 1, ...}, {"id": 2, "title": "Call mom", "description": "", "status": False}]
```

### Example 3: Add task with empty description

**Input**:
```
add "Review code" ""
```

**Output**:
```
Task added: [3] Title: Review code
```

### Example 4: Error - empty title

**Input**:
```
add "" "Some description"
```

**Output**:
```
Error: Task title cannot be empty
```

**State Change**: None (task list unchanged)

### Example 5: Error - whitespace-only title

**Input**:
```
add "   " "Description"
```

**Output**:
```
Error: Task title cannot be empty
```

**State Change**: None (task list unchanged)

## Error Codes

| Condition | Message | Exit Behavior |
|-----------|---------|---------------|
| Empty title | `Error: Task title cannot be empty` | Continue (await next command) |
| Whitespace-only title | `Error: Task title cannot be empty` | Continue (await next command) |

## Side Effects

| Operation | Effect |
|-----------|--------|
| Successful add | Task appended to list, ID counter incremented |
| Failed add (validation) | No state change |

## Idempotency

**Not idempotent**: Each successful `add` command creates a new task with a unique ID, even if title and description are identical to existing tasks.
