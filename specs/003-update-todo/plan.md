# Implementation Plan: Update Todo

**Branch**: `003-update-todo` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/003-update-todo/spec.md`

## Summary

Implement the "Update Todo" feature to modify an existing todo's title and description by ID via command-line arguments. Users execute `python src/main.py update <id> "new_title" "new_description"` to update a todo. The system validates inputs (non-empty title/description), finds the todo by ID, updates it in-place, and provides clear feedback. Validation logic will be reused from the Add feature for consistency.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: UV package manager (mandatory), Python standard library only (argparse for CLI routing, existing from Add/List features)
**Storage**: In-memory (extends existing TodoService with get_by_id() and update() methods)
**Testing**: Manual testing (comprehensive manual test scenarios per constitution)
**Target Platform**: Cross-platform CLI (Linux, macOS, Windows via `uv run`)
**Project Type**: Single project (CLI application)
**Performance Goals**: Instant response (<10ms for update operations with <100 todos in memory)
**Constraints**: In-memory only (updates persist only during application session), no persistence
**Scale/Scope**: Hackathon MVP - Feature 3 of 5 basic features (Add, List, Update, Delete, Complete)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

All 6 constitutional principles verified (matches List Todos pattern):
- ✅ Python 3.13+ with complete type hints
- ✅ Max 20 lines per function
- ✅ UV package manager
- ✅ SOLID principles (SRP: separate handlers/services)
- ✅ Spec-driven development workflow
- ✅ Manual testing requirements

**GATE STATUS**: ✅ PASS

## Project Structure

### New Files
- `src/cli/update_handler.py` - Update command handler with validation

### Modified Files
- `src/services/todo_service.py` - Add get_by_id() and update() methods
- `src/main.py` - Add update subcommand to argparse

Total new code: ~55 lines (20 service + 30 handler + 5 main.py)
