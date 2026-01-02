# Implementation Plan: Mark Complete Todo

**Branch**: `005-complete-todo` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/005-complete-todo/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a toggle completion feature that allows users to mark todos as complete or incomplete using `python src/main.py complete <id>`. The feature toggles the existing `completed` boolean field on the Todo model and provides appropriate success messages ("Todo #X marked as complete/incomplete"). Error handling follows established patterns ("Todo #X not found" for invalid IDs). The list command already displays completion status with ✓/✗ indicators, so no modifications are needed there.

## Technical Context

**Language/Version**: Python 3.13+ with complete type hints (constitutional requirement)
**Primary Dependencies**: Python standard library only (argparse for CLI parsing)
**Storage**: In-memory (Python list structures within TodoService class)
**Testing**: Manual testing (constitutional requirement - no automated test framework)
**Target Platform**: Command-line interface (cross-platform Python)
**Project Type**: Single project (source at `src/` in repository root)
**Performance Goals**: Operations complete under 10ms for lists with fewer than 100 todos
**Constraints**: Maximum function length of 20 lines (excluding docstrings), complete type hints required, SOLID principles enforced
**Scale/Scope**: 5 basic todo features (Add, List, Update, Delete, Complete)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Code Quality Gates
- ✅ **Python 3.13+ with type hints**: All functions will have complete type annotations
- ✅ **Maximum 20 lines per function**: toggle_complete() service method and handle_complete() CLI handler will stay under limit
- ✅ **Dataclasses for models**: Todo model already exists as dataclass with completed field
- ✅ **No code duplication**: Reuses existing get_by_id() pattern from update/delete features
- ✅ **Comprehensive error handling**: Invalid IDs handled with clear "Todo #X not found" message

### Project Structure Gates
- ✅ **UV package manager**: All Python execution via `uv run`
- ✅ **Source under src/**: Service method in `src/services/todo_service.py`, handler in `src/cli/complete_handler.py`
- ✅ **Module organization**: Follows established pattern (services for logic, cli for handlers)
- ✅ **Absolute imports from src**: All imports use `from src.models...` and `from src.services...` pattern

### Workflow Gates
- ✅ **Spec-driven development**: Following /sp.specify → /sp.plan → /sp.tasks → implementation workflow
- ✅ **Agent-based implementation**: Will use @python-cli-dev agent
- ✅ **Code review gate**: Will use @code-reviewer before commit
- ✅ **Documentation gate**: Will use @documentation-writer after completion

### Feature Scope Gate
- ✅ **Within 5 basic features**: Complete is the 5th and final feature (Add, List, Update, Delete, Complete)
- ✅ **No scope creep**: Toggle functionality only, no additional features

**STATUS**: ✅ ALL GATES PASSED - No violations to justify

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
│   └── todo.py              # Todo dataclass (EXISTING - no changes needed)
├── services/
│   └── todo_service.py      # TodoService class (MODIFY - add toggle_complete method)
├── cli/
│   ├── add_handler.py       # (existing)
│   ├── list_handler.py      # (existing - already displays ✓/✗ status)
│   ├── update_handler.py    # (existing)
│   ├── delete_handler.py    # (existing)
│   └── complete_handler.py  # (NEW - handle complete command)
└── main.py                  # Entry point (MODIFY - add complete command routing)

# Manual testing (no automated test framework per constitution)
test_complete_feature.py     # (NEW - manual test script similar to test_delete_feature.py)
```

**Structure Decision**: Single project structure at repository root. This feature follows the established pattern from Add, List, Update, and Delete features:
- Service layer method in `todo_service.py`
- CLI handler in dedicated `complete_handler.py` file
- Command routing in `main.py` via argparse
- Manual test script at repository root for validation

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

**No violations identified.** All constitutional gates passed. This feature follows established patterns and requires no complexity justification.

## Post-Design Constitution Re-Check

*Phase 1 Design Complete - Re-evaluating all gates*

### Code Quality Gates (Re-Check)
- ✅ **Python 3.13+ with type hints**: Confirmed in contracts - all method signatures have complete type hints
- ✅ **Maximum 20 lines per function**: Confirmed in quickstart - toggle_complete() is 8 lines, handle_complete() is 17 lines
- ✅ **Dataclasses for models**: Todo model unchanged, already dataclass with completed field
- ✅ **No code duplication**: Confirmed in research.md - reuses get_by_id() pattern, follows established handler pattern
- ✅ **Comprehensive error handling**: Confirmed in contracts - non-existent ID returns False, handler exits with code 1

### Project Structure Gates (Re-Check)
- ✅ **UV package manager**: Confirmed in quickstart - all commands use `uv run`
- ✅ **Source under src/**: Confirmed in project structure - service in src/services/, handler in src/cli/
- ✅ **Module organization**: Follows pattern - services for logic, cli for handlers, models for data
- ✅ **Absolute imports from src**: Confirmed in contracts and quickstart code examples

### Workflow Gates (Re-Check)
- ✅ **Spec-driven development**: Currently in /sp.plan phase (spec complete, plan in progress)
- ✅ **Agent-based implementation**: Documented in quickstart - will use @python-cli-dev agent
- ✅ **Code review gate**: Documented in quickstart - @code-reviewer before commit
- ✅ **Documentation gate**: Documented in quickstart - @documentation-writer after completion

### Feature Scope Gate (Re-Check)
- ✅ **Within 5 basic features**: Confirmed - Complete is feature 5 of 5 (Add, List, Update, Delete, Complete)
- ✅ **No scope creep**: Design scoped to toggle only - no additional features in contracts

**POST-DESIGN STATUS**: ✅ ALL GATES PASSED - Ready for /sp.tasks

---

## Phase 0 Summary: Research Complete ✅

**Research File**: `research.md`

**Questions Resolved**: 5/5
1. Service layer implementation pattern (toggle_complete method)
2. Success message format (context-aware based on new status)
3. List command modifications (none needed - already displays ✓/✗)
4. Error handling approach (follow delete/update pattern)
5. Testing approach (manual test script at repository root)

**Decisions Documented**: 6
- Toggle method signature and behavior
- Message formats for complete/incomplete
- No list handler changes required
- Error handling strategy
- SOLID principles application
- Technology stack (Python stdlib only)

**Outcome**: Zero NEEDS CLARIFICATION markers remaining

---

## Phase 1 Summary: Design Complete ✅

**Data Model**: `data-model.md`
- Todo entity documented (existing, no changes)
- Service layer method specified (toggle_complete)
- CLI handler model defined (handle_complete)
- State transitions documented (False ↔ True toggle)
- Performance characteristics analyzed (O(n) lookup acceptable)

**Contracts**: `contracts/`
- Service contract: `service-contract.md` (toggle_complete method specification)
- CLI contract: `cli-contract.md` (handle_complete function specification)

**Quickstart**: `quickstart.md`
- 5-minute implementation guide created
- Code examples for all three files (service, handler, main)
- Manual test script template provided
- Usage examples with expected output
- Verification checklist included

**Agent Context**: Updated
- CLAUDE.md updated with feature 005-complete-todo technology
- Language, framework, database info preserved

---

## Implementation Summary

### Files to Create (1)
- `src/cli/complete_handler.py` (~17 lines)

### Files to Modify (2)
- `src/services/todo_service.py` (add toggle_complete method, ~8 lines)
- `src/main.py` (add import, subparser helper, parser call, routing, ~10 lines total)

### Test Files to Create (1)
- `test_complete_feature.py` (~150 lines, manual test scenarios)

### Total Code Impact
- **New code**: ~35 lines of application code
- **Test code**: ~150 lines (manual test script)
- **Complexity**: LOW (follows established patterns exactly)

### Estimated Effort
- Implementation: 5-10 minutes
- Testing: 5 minutes
- Review: 5 minutes
- **Total**: ~20 minutes

---

## Ready for Next Phase

**Status**: ✅ Planning Complete

**Generated Artifacts**:
- ✅ plan.md (this file)
- ✅ research.md (Phase 0 - all unknowns resolved)
- ✅ data-model.md (Phase 1 - entity and service model documented)
- ✅ contracts/ (Phase 1 - service and CLI contracts specified)
- ✅ quickstart.md (Phase 1 - implementation guide created)

**Next Command**: `/sp.tasks` to generate task breakdown

**Implementation Ready**: All design decisions made, contracts defined, patterns established. No ambiguities remain.
