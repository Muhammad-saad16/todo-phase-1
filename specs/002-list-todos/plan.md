# Implementation Plan: List Todos

**Branch**: `002-list-todos` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-list-todos/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement the "List Todos" feature to display all existing todos with ID, title, description, and completion status. Users will execute `python src/main.py list` to view a formatted table showing all todos with ✓ for completed and ✗ for incomplete items. The feature gracefully handles empty todo lists with a "No todos found" message.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: UV package manager (mandatory), Python standard library only (argparse for CLI routing, existing from Add feature)
**Storage**: In-memory (retrieves from existing TodoService._todos list)
**Testing**: Manual testing (comprehensive manual test scenarios per constitution)
**Target Platform**: Cross-platform CLI (Linux, macOS, Windows via `uv run`)
**Project Type**: Single project (CLI application)
**Performance Goals**: Instant response (<10ms for list operations with <100 todos in memory)
**Constraints**: In-memory only (displays current session todos), no persistence, no pagination
**Scale/Scope**: Hackathon MVP - Feature 2 of 5 basic features (Add, View, Update, Delete, Complete)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Initial Check (Before Phase 0)

#### Principle I: Code Quality Standards
- ✅ Python 3.13+ confirmed in Technical Context
- ✅ Type hints required on all functions (will enforce in implementation)
- ✅ Clean code (SOLID, DRY) - no duplication allowed
- ✅ Max 20 lines per function enforced
- ✅ Dataclasses for Todo model (already exists from Add feature)
- ✅ Comprehensive error handling (empty list handling in spec)

#### Principle II: Project Structure Mandate
- ✅ UV package manager confirmed (no pip/venv/poetry)
- ✅ Source under `src/` directory (existing structure)
- ✅ Module organization: `src/models/`, `src/services/`, `src/cli/` (already exists)
- ✅ Absolute imports from `src/` root

#### Principle III: Spec-Driven Development
- ✅ Specification created via `/sp.specify` (spec.md exists)
- ✅ Planning phase in progress via `/sp.plan` (this file)
- ⏳ Task breakdown via `/sp.tasks` (pending - after this command)
- ⏳ Implementation via agents (pending)
- ⏳ Review via `@code-reviewer` (pending)
- ⏳ Documentation via `@documentation-writer` (pending)

#### Principle IV: Testing Requirements
- ✅ Manual testing approach confirmed (no automated tests for hackathon)
- ✅ Test scenarios defined in spec (success + empty list cases)
- ⏳ Validation via `@testing-expert` (pending implementation)

#### Principle V: Documentation Standards
- ✅ README.md exists (to be updated after implementation)
- ✅ CLAUDE.md exists with development workflow
- ✅ Inline docstrings required (will enforce in implementation)
- ✅ specs/ folder maintained (this planning artifact)

#### Principle VI: Feature Requirements
- ✅ Feature 2 of 5 basic features (List/View)
- ✅ Stays within scope (no feature creep)
- ✅ Follows defined interface: `python src/main.py list`

**INITIAL GATE STATUS**: ✅ PASS - All applicable checks satisfied.

### Post-Design Re-evaluation (After Phase 1)

#### Principle I: Code Quality Standards
- ✅ Python 3.13+ maintained in all artifacts
- ✅ Type hints verified in contracts: `list_all(self) -> list[Todo]`, `handle_list(args, service: TodoService) -> None`
- ✅ SOLID confirmed: Single responsibility (list_handler only displays), service layer separation
- ✅ DRY verified: No duplication with add_handler, reuses existing Todo model
- ✅ 20-line limit: list_all() is 1-4 lines, handle_list() is ~20 lines (may need helper extraction)
- ✅ Dataclass reused: Todo model from Add feature unchanged
- ✅ Error handling: Empty list case explicitly handled ("No todos found" message)

#### Principle II: Project Structure Mandate
- ✅ UV confirmed in all contexts (research.md, quickstart.md)
- ✅ File locations verified: `src/cli/list_handler.py`, `src/services/todo_service.py`
- ✅ Module organization maintained: cli/ for handlers, services/ for business logic
- ✅ Absolute imports planned: `from src.services.todo_service import TodoService`

#### Principle III: Spec-Driven Development
- ✅ Specification followed exactly (no deviations in design)
- ✅ Planning artifacts complete: research.md, data-model.md, contracts/, quickstart.md
- ✅ Ready for task breakdown (`/sp.tasks` next)
- ✅ Design includes acceptance criteria and test scenarios

#### Principle IV: Testing Requirements
- ✅ Manual test scenarios detailed in quickstart.md (5 test cases)
- ✅ Edge cases covered: empty list, single todo, multiple todos, special characters, unicode
- ✅ Both success and failure paths tested
- ✅ Test execution instructions provided (PYTHONPATH=. python3 src/main.py list)

#### Principle V: Documentation Standards
- ✅ Module docstrings required in contracts (verified in service-interface.md and cli-interface.md)
- ✅ Function docstrings required (verified in quickstart.md examples)
- ✅ Planning documentation complete (6 artifacts created)
- ✅ Implementation guide provided (quickstart.md with step-by-step instructions)

#### Principle VI: Feature Requirements
- ✅ Scope verified: Only list functionality, no filtering/sorting/pagination
- ✅ No feature creep: Spec requirements exactly matched in design
- ✅ Interface stability confirmed: `python src/main.py list` with no arguments
- ✅ Integration with Add feature verified: Reuses Todo model and TodoService

**FINAL GATE STATUS**: ✅ PASS - All design artifacts conform to constitution. No violations. Ready for task breakdown and implementation.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── todo.py              # Todo dataclass (existing from Add feature)
├── services/
│   └── todo_service.py      # TodoService with new list_all() method
├── cli/
│   ├── add_handler.py       # Existing from Add feature
│   └── list_handler.py      # NEW: CLI handler for 'list' command
└── main.py                  # Updated: add 'list' subcommand to argparse
```

**Structure Decision**: Single project structure. This is a CLI-only application with no frontend/backend separation. The structure follows the constitutional mandate with clear separation: models for data, services for business logic, and cli for command handling. No tests/ directory needed as manual testing is the constitutional requirement for this hackathon scope.

**New Files for This Feature**:
- `src/cli/list_handler.py` - List command handler with formatting logic
- Modifications to existing files:
  - `src/services/todo_service.py` - Add `list_all()` method
  - `src/main.py` - Add 'list' subcommand to argparse

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations detected. Constitution Check passed cleanly.
