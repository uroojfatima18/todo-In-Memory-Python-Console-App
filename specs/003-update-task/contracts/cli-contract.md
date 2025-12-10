# CLI Contract: Update Command

**Feature**: 003-update-task
**Date**: 2025-12-07

## Command Syntax

```
update <id> "<new_title>" "<new_description>"
```

## Arguments

| Position | Name | Type | Required | Description |
|----------|------|------|----------|-------------|
| 1 | id | integer | Yes | ID of task to update |
| 2 | new_title | string | No* | New title (empty string to skip) |
| 3 | new_description | string | No* | New description (empty string to skip) |

*At least one of new_title or new_description must be non-empty.

## Examples

### Update Both Title and Description
```
> update 1 "Buy groceries and fruits" "Milk, eggs, apples"
Task [1] updated successfully.
```

### Update Title Only
```
> update 1 "Call mom today" ""
Task [1] updated successfully.
```

### Update Description Only
```
> update 1 "" "New detailed description"
Task [1] updated successfully.
```

### Error: Task Not Found
```
> update 99 "New title" "New desc"
Error: Task ID not found
```

### Error: Nothing to Update
```
> update 1 "" ""
Error: Nothing to update
```

### Error: Invalid ID
```
> update abc "Title" "Desc"
Error: Invalid task ID
```

## Response Format

### Success
```
Task [<id>] updated successfully.
```

### Error Responses

| Condition | Message |
|-----------|---------|
| ID doesn't exist | `Error: Task ID not found` |
| Both fields empty | `Error: Nothing to update` |
| Non-integer ID | `Error: Invalid task ID` |

## Integration with View Command

After a successful update, the `view` command displays the modified task:

```
> add "Original title" "Original description"
Task added: [1] Title: Original title

> update 1 "Updated title" "Updated description"
Task [1] updated successfully.

> view
[1] Title: Updated title | Description: Updated description | Status: Incomplete
```

## Parsing Rules

- Uses shlex for shell-style quoting (consistent with add command)
- Whitespace-only values treated as empty
- ID must be parseable as integer
