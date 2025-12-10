<!--
  Sync Impact Report
  ==================
  Version change: N/A → 1.0.0 (initial ratification)
  Modified principles: N/A (new document)
  Added sections:
    - Core Principles (4 principles)
    - Governance
  Removed sections: N/A
  Templates requiring updates:
    - plan-template.md: ✅ no changes required (generic constitution check)
    - spec-template.md: ✅ no changes required (generic template)
    - tasks-template.md: ✅ no changes required (generic template)
  Follow-up TODOs: None
-->

# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Task Representation

Every task in the system MUST have exactly four attributes:

- **ID**: Auto-incremented integer, unique identifier assigned by the system
- **Title**: Non-empty string describing the task briefly
- **Description**: String providing additional details (may be empty)
- **Status**: Boolean value where `False` = incomplete, `True` = complete

No additional attributes are permitted. The task model MUST remain minimal and focused.

### II. Data Integrity

- Task IDs MUST be auto-generated and sequential (1, 2, 3, ...)
- Task IDs MUST never be reused after deletion
- Title MUST be validated as non-empty before task creation
- All task operations MUST preserve referential integrity
- In-memory storage means data is ephemeral; persistence is explicitly out of scope

### III. Simplicity

- The application MUST operate as a single-file or minimal-module Python console app
- No external database or persistence layer; all data lives in memory
- No external dependencies beyond Python standard library
- User interaction via stdin/stdout with clear prompts
- YAGNI applies: implement only what is needed, nothing more

### IV. Test-First Development

- All task operations (create, read, update, delete, list) MUST have corresponding unit tests
- Tests MUST be written before implementation (Red-Green-Refactor cycle)
- Edge cases (empty title, invalid ID, status toggle) MUST be covered
- Tests MUST run via `pytest` or Python's built-in `unittest`

## Governance

- This constitution supersedes all other practices for this project
- Amendments require documentation and explicit rationale
- All code changes MUST verify compliance with these four principles
- Complexity beyond these principles MUST be justified in writing

**Version**: 1.0.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2025-12-07

- The CLI must be fully box-based and colorized.
- Plain text menus are not allowed.
