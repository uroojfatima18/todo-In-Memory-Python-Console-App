---
id: 001
title: Mark Complete Feature Spec
stage: spec
date: 2025-12-07
surface: agent
model: claude-opus-4-5-20251101
feature: 005-mark-complete
branch: 005-mark-complete
user: Urooj
command: /sp.specify
labels: ["spec", "mark-complete", "feature-specification", "final-feature"]
links:
  spec: specs/005-mark-complete/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/005-mark-complete/spec.md
  - specs/005-mark-complete/checklists/requirements.md
tests:
  - none
---

## Prompt

/sp.specify Feature: Mark Complete/Incomplete
Purpose: Allow the user to toggle the status of a task
Input:

Task ID (integer, required)

Expected Output:

Task status toggled between Complete and Incomplete

Display: Task [ID] marked as Complete or Task [ID] marked as Incomplete

Preconditions:

Task with given ID exists

Postconditions:

Task status updated in memory

Error Handling:

If task ID does not exist, display: Error: Task ID not found

Example:

> complete 1
Task [1] marked as Complete
> complete 1
Task [1] marked as Incomplete

## Response snapshot

Created Mark Complete/Incomplete feature specification with:

**User Stories (4 prioritized)**:
1. P1: Toggle Task to Complete - Core completion tracking
2. P2: Toggle Task Back to Incomplete - Workflow flexibility
3. P3: Error Handling for Non-existent Task
4. P3: Invalid Input Handling

**Functional Requirements (7)**:
- FR-001 to FR-007 covering command acceptance, toggle behavior, success/error messages

**Success Criteria (4)**:
- SC-001: Single command toggle
- SC-002: Immediate visibility in view
- SC-003: 100% error coverage
- SC-004: Idempotent toggle pattern

**Key Design Decision**:
- Single `complete` command toggles status (not separate complete/incomplete commands)
- Same command used twice returns to original state

**Dependencies**:
- Reuses `find_task_by_id()` from Update Task feature
- Uses existing `status` boolean field in Task entity

## Outcome

- ✅ Impact: Complete specification for final feature (005)
- 🧪 Tests: N/A (specification phase)
- 📁 Files: spec.md, requirements.md checklist
- 🔁 Next prompts: /sp.plan to create implementation plan
- 🧠 Reflection: Simple toggle behavior, consistent with existing patterns

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All checklist items PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
