---
id: 004
title: Update Task Implementation
stage: green
date: 2025-12-07
surface: agent
model: claude-opus-4-5-20251101
feature: 003-update-task
branch: 003-update-task
user: Urooj
command: /sp.implement
labels: ["implementation", "update-task", "tdd", "green-phase"]
links:
  spec: specs/003-update-task/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/services/task_service.py
  - src/cli/main.py
  - tests/unit/test_task_service.py
  - tests/integration/test_cli.py
tests:
  - tests/unit/test_task_service.py::TestFindTaskById (2 tests)
  - tests/unit/test_task_service.py::TestUpdateTask (8 tests)
  - tests/integration/test_cli.py::TestCliUpdateCommand (8 tests)
---

## Prompt

/sp.implement

Execute all 28 tasks for Update Task feature implementation following TDD workflow.

## Response snapshot

Successfully implemented Update Task feature with full TDD compliance:

**Phase 2: Foundational Functions**
- T001/T003: Unit tests for find_task_by_id (exists/not found)
- T002: Implemented find_task_by_id() function

**Phase 3-6: User Stories Implementation**
- T005-T021: All 8 unit tests for update_task covering:
  - Update both title and description
  - Update title only (empty description keeps original)
  - Update description only (empty title keeps original)
  - Whitespace handling (treated as empty)
  - Error: Task ID not found
  - Error: Nothing to update (both fields empty)
  - Preserves ID and status fields
- T006: Implemented update_task() with partial update semantics

**Phase 7: Integration & Polish**
- T007-T024: All 8 CLI integration tests
- T008: Implemented handle_update_command()
- T009: Registered 'update' command in CLI router
- T025: Added update_task to imports
- T026: Updated CLI help text
- T027: Full test suite verification (47 tests passing)

**Key Implementation Details:**
```python
def find_task_by_id(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def update_task(task_id, new_title, new_description):
    title_to_update = new_title.strip() if new_title else ""
    desc_to_update = new_description.strip() if new_description else ""

    if not title_to_update and not desc_to_update:
        return "Error: Nothing to update"

    task = find_task_by_id(task_id)
    if task is None:
        return "Error: Task ID not found"

    if title_to_update:
        task["title"] = title_to_update
    if desc_to_update:
        task["description"] = desc_to_update

    return task
```

## Outcome

- ✅ Impact: Complete Update Task feature implemented with CLI integration
- 🧪 Tests: 47 tests passing (18 new tests for update functionality)
- 📁 Files: task_service.py, main.py, test_task_service.py, test_cli.py
- 🔁 Next prompts: /sp.git.commit_pr to commit the feature
- 🧠 Reflection: Partial update semantics (empty=skip) provides intuitive UX

## Evaluation notes (flywheel)

- Failure modes observed: pytest not in venv (used system Python)
- Graders run and results (PASS/FAIL): All 47 tests PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
