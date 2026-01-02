# Implementation Plan: Delete Todo

**Branch**: `004-delete-todo` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/004-delete-todo/spec.md`

## Summary

Implement the "Delete Todo" feature to remove an existing todo by ID via command-line argument. Users execute `python src/main.py delete <id>` to delete a todo. The system locates the todo by ID, removes it from the in-memory list, preserves remaining todo IDs (no re-numbering), and provides clear feedback. Uses the existing get_by_id() method from Update feature for ID lookup.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: UV package manager (mandatory), Python standard library only (argparse for CLI routing, existing from Add/List/Update features)
**Storage**: In-memory (extends existing TodoService with delete() method)
**Testing**: Manual testing (comprehensive manual test scenarios per constitution)
**Target Platform**: Cross-platform CLI (Linux, macOS, Windows via `uv run`)
**Project Type**: Single project (CLI application)
**Performance Goals**: Instant response (<10ms for delete operations with <100 todos in memory)
**Constraints**: In-memory only (deletions persist only during application session), no persistence, no undo
**Scale/Scope**: Hackathon MVP - Feature 4 of 5 basic features (Add, List, Update, Delete, Complete)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

All 6 constitutional principles verified (matches Add/List/Update pattern):
- ✅ Python 3.13+ with complete type hints
- ✅ Max 20 lines per function
- ✅ UV package manager
- ✅ SOLID principles (SRP: separate handlers/services)
- ✅ Spec-driven development workflow
- ✅ Manual testing requirements

**GATE STATUS**: ✅ PASS

## Project Structure

### New Files
- `src/cli/delete_handler.py` - Delete command handler with ID lookup and feedback

### Modified Files
- `src/services/todo_service.py` - Add delete() method
- `src/main.py` - Add delete subcommand to argparse

Total new code: ~35 lines (10 service + 20 handler + 5 main.py)
