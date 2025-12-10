# Research: Add Task Feature

**Feature**: 001-add-task
**Date**: 2025-12-07

## Overview

This document captures research decisions for implementing the Add Task feature in the Todo In-Memory Python Console App.

## Decisions

### 1. Data Structure for Tasks

**Decision**: Use Python dictionary for task representation

**Rationale**:
- Aligns with constitution principle I (Task Representation)
- Simple, readable, and requires no external dependencies
- Easy to serialize if persistence is added later
- Native Python data type with good performance

**Alternatives Considered**:
- Named tuple: Immutable, harder to update status
- Dataclass: Requires Python 3.7+, slight overhead for this simple use case
- Custom class: Over-engineered for 4-attribute model

**Implementation**:
```python
task = {
    "id": 1,
    "title": "Task title",
    "description": "Task description",
    "status": False  # False = incomplete, True = complete
}
```

### 2. Storage Mechanism

**Decision**: Use Python list as in-memory storage

**Rationale**:
- Constitution principle III mandates in-memory storage
- List provides O(1) append for adding tasks
- Simple iteration for ID lookup
- No external dependencies

**Alternatives Considered**:
- Dictionary keyed by ID: Faster lookup but more complex
- Database: Explicitly out of scope per constitution

**Implementation**:
```python
tasks = []  # Global or module-level list
```

### 3. ID Generation Strategy

**Decision**: Track highest ID separately, increment on each add

**Rationale**:
- Constitution principle II requires IDs never be reused
- Tracking `next_id` counter ensures sequential IDs even after deletion
- Simple and predictable

**Alternatives Considered**:
- `len(tasks) + 1`: Fails after deletion (ID reuse)
- `max(id) + 1`: O(n) on each add, fails on empty list
- UUID: Over-engineered, not sequential integers

**Implementation**:
```python
next_id = 1  # Global counter

def get_next_id():
    global next_id
    current = next_id
    next_id += 1
    return current
```

### 4. CLI Command Parsing

**Decision**: Use Python's `shlex` module for argument parsing

**Rationale**:
- Handles quoted strings correctly (`add "Buy groceries" "Milk, eggs"`)
- Standard library only (no external deps)
- Robust handling of edge cases

**Alternatives Considered**:
- `str.split()`: Breaks on spaces inside quotes
- `argparse`: Too heavy for single command
- Manual parsing: Error-prone

**Implementation**:
```python
import shlex
tokens = shlex.split(user_input)  # ['add', 'Buy groceries', 'Milk, eggs']
```

### 5. Title Validation

**Decision**: Strip and check for empty string

**Rationale**:
- Spec requires whitespace-only titles be treated as empty
- Simple `str.strip()` handles leading/trailing whitespace
- Clear error message per spec

**Implementation**:
```python
def validate_title(title: str) -> bool:
    return bool(title and title.strip())
```

### 6. Testing Framework

**Decision**: Use pytest

**Rationale**:
- Constitution allows pytest or unittest
- pytest has cleaner syntax and better assertion messages
- Widely adopted standard
- No configuration needed for simple tests

**Alternatives Considered**:
- unittest: More verbose, requires class-based tests
- doctest: Limited for complex scenarios

## Resolved Clarifications

All technical context items are resolved:
- Language: Python 3.x with standard library only
- Dependencies: None (per constitution)
- Storage: In-memory list
- Testing: pytest
- Platform: Cross-platform console

## Open Items

None - all decisions finalized.
