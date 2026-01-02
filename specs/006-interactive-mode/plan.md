# Implementation Plan: Interactive Mode

**Branch**: `006-interactive-mode` | **Date**: 2025-12-28 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/006-interactive-mode/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement Interactive Mode to enable persistent in-memory storage across multiple commands within a single session. Users can run the application without arguments to enter an interactive REPL where todo data persists across add, list, update, delete, and complete operations until they exit. This solves the core problem where data is lost between command executions because each command currently runs in a separate Python process.

**Technical Approach**: Detect no arguments at startup and enter input() loop with persistent TodoService instance. Parse user input using shlex for quote handling, route to existing command handlers, catch sys.exit() to prevent session termination on errors, display welcome/prompt/goodbye messages at appropriate times.

## Technical Context

**Language/Version**: Python 3.13+ (existing from features 001-005)
**Primary Dependencies**: Python standard library only - argparse (CLI parsing), shlex (quote handling), signal (Ctrl+C handling)
**Storage**: In-memory (existing TodoService class, no changes to storage layer)
**Testing**: Manual testing only (per constitutional requirement III - no automated test framework)
**Target Platform**: Linux, macOS, Windows (any platform with Python 3.13+)
**Project Type**: Single project (src/ at repository root)
**Performance Goals**: <100ms response time for interactive commands, support 100+ todos per constitutional scope
**Constraints**: 20-line function limit (constitutional), stdlib only (no external dependencies), maintain backward compatibility with command-line mode
**Scale/Scope**: Single interactive session, 7 commands (add/list/update/delete/complete/help/exit), command-line mode preserved

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Constitutional Compliance Analysis

**Principle I: Code Quality Standards** ✅ PASS
- Python 3.13+ with type hints: Existing codebase compliant, interactive mode will maintain
- SOLID/DRY principles: Reuse existing command handlers, new interactive loop separate concern
- 20-line function limit: Initial design targets 3 functions (run_interactive ~18 lines, parse_input ~12 lines, show_help ~8 lines)
- Dataclasses: No new data models (uses existing Todo, TodoService)
- Error handling: Existing handlers have validation, interactive mode adds try/except around sys.exit

**Principle II: Project Structure Mandate** ✅ PASS
- UV package manager: No changes, existing command continues
- Source location: All code in src/main.py (single file change)
- Module organization: Extends src/main.py only, no new modules needed
- Import convention: Uses existing imports from src/

**Principle III: Spec-Driven Development** ✅ PASS
- Specification: Completed via /sp.specify (16/16 checklist items PASS)
- Planning: In progress (this document)
- Tasks: Will generate via /sp.tasks after this phase
- Implementation: Will use @python-cli-builder agent
- Review: Will use @code-reviewer before commit
- Documentation: Will use @documentation-writer after completion

**Principle IV: Testing Requirements** ✅ PASS
- Manual testing: Test script will cover all 7 commands in interactive mode
- Test scenarios: Success and error cases for each command
- Session persistence: Validate data persists across 10+ commands
- Backward compatibility: Test command-line mode still works

**Principle V: Documentation Standards** ✅ PASS
- README.md: Will document interactive mode usage with examples
- CLAUDE.md: Will update with interactive mode workflow
- Inline docstrings: All new functions will have complete docstrings
- specs/ folder: This plan.md + research.md + data-model.md + contracts/ + quickstart.md

**Principle VI: Feature Requirements** ✅ PASS
- Interactive mode extends existing 5 features, doesn't add new features
- All 5 operations (Add/View/Update/Delete/Complete) work in interactive mode
- Two new supporting commands (help/exit) for session management only

### Gate Status

**Pre-Research (Phase 0)**: ✅ APPROVED
- All constitutional principles satisfied
- No violations requiring justification
- Ready to proceed with research phase

**Post-Design (Phase 1)**: ✅ APPROVED
- Research complete (8 technical questions resolved)
- Data model defined (no new entities, reuses existing)
- Contracts complete (3 functions, all under 20 lines)
- Quickstart guide ready (60-minute implementation)
- All constitutional principles still satisfied:
  - Function line counts: show_help (8), _execute_command (19), parse_and_execute (14), run_interactive (11) ✅
  - Type hints: Complete on all 4 new functions ✅
  - Docstrings: Complete with Args/Returns sections ✅
  - DRY: Zero modifications to existing handlers ✅
  - No new data models: Uses existing Todo/TodoService ✅
- Ready for `/sp.tasks` command

## Project Structure

### Documentation (this feature)

```text
specs/006-interactive-mode/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── interactive-contract.md  # Interactive mode function contracts
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── todo.py                 # Existing - no changes
├── services/
│   └── todo_service.py         # Existing - no changes
├── cli/
│   ├── add_handler.py          # Existing - no changes
│   ├── list_handler.py         # Existing - no changes
│   ├── update_handler.py       # Existing - no changes
│   ├── delete_handler.py       # Existing - no changes
│   └── complete_handler.py     # Existing - no changes
└── main.py                     # MODIFIED - add interactive mode logic

tests/
├── test_interactive_mode.py    # NEW - manual test script
└── [existing test files]       # Unchanged
```

**Structure Decision**: Single project structure maintained. All changes confined to src/main.py (add interactive mode entry point, input loop, command parser, help handler). No new modules or files in src/ needed - maximizes code reuse of existing handlers. Test script added at repository root following existing pattern (test_complete_feature.py, test_delete_feature.py, etc.).

## Complexity Tracking

**No violations** - All constitutional principles satisfied without requiring justification.
