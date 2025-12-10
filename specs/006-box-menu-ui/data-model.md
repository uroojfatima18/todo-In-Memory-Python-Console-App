# Data Model: Box-Style CLI Menu UI

**Feature**: 006-box-menu-ui
**Date**: 2025-12-09

## Overview

This feature is primarily a UI layer - it does not introduce new data entities. It wraps the existing task data model with a styled presentation layer.

## Existing Entities (No Changes)

### Task (from src/models/task.py)

The existing task model remains unchanged per Constitution Principle I.

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | int | Auto-increment, unique, never reused | Display as 2-digit format (01-99) |
| title | str | Non-empty, required | Truncate display if >15 chars |
| description | str | Optional (empty string default) | Truncate display if >25 chars |
| status | bool | False=incomplete, True=complete | Used for count calculations only |

## New UI Components (Display Only)

These are rendering components, not data entities.

### Menu Display Structure

```
┌─────────────────────────────────────────────────────┐
│              Todo Task Manager                       │
├─────────────────────────────────────────────────────┤
│  Status: 5 total | 2 done | 3 pending               │
├─────────────────────────────────────────────────────┤
│  No │ Option        │ Description                   │
├─────────────────────────────────────────────────────┤
│  1  │ Add Task      │ Create a new task             │
│  2  │ View Tasks    │ Display all tasks             │
│  3  │ Mark Complete │ Toggle task completion        │
│  4  │ Update Task   │ Modify task details           │
│  5  │ Delete Task   │ Remove a task                 │
│  6  │ Help          │ Show help information         │
│  7  │ Exit          │ Close the application         │
└─────────────────────────────────────────────────────┘
Select option (1-7) >
```

### Task Table Display Structure

```
┌─────────────────────────────────────────────────────┐
│                    Task List                         │
├─────┬───────────────┬───────────────────────────────┤
│ ID  │ Title         │ Description                   │
├─────┼───────────────┼───────────────────────────────┤
│ 01  │ Buy groceries │ Milk, eggs, bread             │
│ 02  │ Call mom      │ Weekly check-in               │
│ 03  │ Finish report │ Q4 sales analysis             │
└─────┴───────────────┴───────────────────────────────┘
```

### Input Prompt Structure

```
┌─────────────────────────────────────────────────────┐
│  Enter task title:                                   │
└─────────────────────────────────────────────────────┘
>
```

## Service Layer Additions

### New Helper Function: get_task_counts()

**Location**: `src/services/task_service.py`

| Return | Type | Description |
|--------|------|-------------|
| total | int | Total number of tasks (0-99) |
| done | int | Count of tasks with status=True |
| pending | int | Count of tasks with status=False |

### New Helper Function: can_add_task()

**Location**: `src/services/task_service.py`

| Return | Type | Description |
|--------|------|-------------|
| result | bool | True if task count < 99, False otherwise |

## Validation Rules

| Rule | Enforcement Point | Error Message |
|------|-------------------|---------------|
| Title non-empty | UI prompts module | "Error: Title cannot be empty" |
| Task limit (99) | Service layer | "Error: Maximum task limit (99) reached" |
| Valid menu option (1-7) | Main menu loop | "Error: Invalid option. Enter 1-7" |
| Valid task ID | Service layer | "Error: Task ID not found" |

## State Transitions

No new state transitions. The UI reads existing task states:

```
Task Status: False (Incomplete) ←→ True (Complete)
             via toggle_task_status()
```

## Display Constants

| Constant | Value | Usage |
|----------|-------|-------|
| MAX_TASKS | 99 | Enforces 2-digit ID format |
| TITLE_WIDTH | 15 | Column width for title |
| DESC_WIDTH | 25 | Column width for description |
| ID_WIDTH | 4 | Column width for ID (includes padding) |
