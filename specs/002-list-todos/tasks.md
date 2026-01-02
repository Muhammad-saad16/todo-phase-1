---

description: "Task list for List Todos feature implementation"
---

# Tasks: List Todos

**Input**: Design documents from `/specs/002-list-todos/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No automated tests for this feature (manual testing per constitution for hackathon scope)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- All paths shown below use absolute paths from repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

**Note**: No new setup needed - all infrastructure exists from Add Todo feature (001-add-todo)

✅ Project structure already created (src/models/, src/services/, src/cli/, src/main.py)
✅ UV project already initialized (pyproject.toml exists)
✅ Todo model already exists (src/models/todo.py)
✅ TodoService already exists with add() method (src/services/todo_service.py)
✅ Main entry point already exists with argparse (src/main.py)

**Checkpoint**: Foundation already complete from Add Todo feature

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

**Note**: No foundational tasks needed - all prerequisites exist from Add Todo feature

✅ TodoService in-memory storage already implemented
✅ Todo dataclass already defined with id, title, description, completed fields
✅ Argparse CLI framework already configured in main.py
✅ Absolute imports from src/ root already working

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - View All Todos with Status (Priority: P1) 🎯 MVP

**Goal**: Display all todos in a formatted table with ID, title, description, and status indicators (✓ for completed, ✗ for incomplete)

**Independent Test**: Run `PYTHONPATH=. python3 src/main.py list` after adding several todos (some completed via future Complete feature, or manually in code for testing). Verify output shows all todos with correct status indicators in table format.

### Implementation for User Story 1

- [x] T001 [US1] Extend TodoService with list_all() method in src/services/todo_service.py
- [x] T002 [P] [US1] Create list_handler.py with handle_list() function in src/cli/list_handler.py
- [x] T003 [US1] Update main.py to add 'list' subcommand to argparse in src/main.py

**Task Details**:

**T001**: Add `list_all(self) -> list[Todo]` method to existing TodoService class that returns `self._todos`. Include complete type hints and docstring. Method should be 1-4 lines. See contracts/service-interface.md for exact signature.

**T002**: Create new file with `handle_list(args, service: TodoService) -> None` function. Function should:
1. Call service.list_all() to get todos
2. Check if list is empty - if so, print "No todos found" and return
3. Print table header: "ID    Status    Title                           Description"
4. Print separator line: 70 dashes
5. For each todo, format and print row with: id (5 wide), status (✓ or ✗, 7 wide), title (30 min), description (no truncation)
6. Function should be under 20 lines (extract helpers if needed). See contracts/cli-interface.md for exact format.

**T003**: In existing main.py:
1. Import handle_list from src.cli.list_handler
2. In create_parser(), add: `list_parser = subparsers.add_parser("list", help="List all todos")`
3. In main(), add routing: `elif args.command == "list": handle_list(args, service)`
4. Ensure both create_parser() and main() stay under 20 lines each.

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Handle Empty Todo List (Priority: P1) 🎯 MVP

**Goal**: Display "No todos found" message when no todos exist, providing clear feedback to users

**Independent Test**: Run `PYTHONPATH=. python3 src/main.py list` on fresh application (no todos added). Verify output shows "No todos found" message.

### Implementation for User Story 2

**Note**: User Story 2 is already implemented as part of User Story 1 (T002 includes empty list handling)

✅ Empty list check already included in handle_list() function (T002)
✅ "No todos found" message already specified in T002 implementation

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T004 [P] Manual testing - Execute all 5 test scenarios from quickstart.md
- [x] T005 Verify constitutional compliance - Check all code quality requirements
- [x] T006 [P] Update README.md with list command documentation (if needed)

**Task Details**:

**T004**: Run manual test scenarios from specs/002-list-todos/quickstart.md:
1. Test 1: List with multiple todos (mixed status)
2. Test 2: Empty list
3. Test 3: List with single todo
4. Test 4: Special characters in todos
5. Test 5: Unicode characters in todos
Document results and fix any issues found.

**T005**: Verify compliance with .specify/memory/constitution.md:
- ✅ Python 3.13+ used
- ✅ Complete type hints on all functions
- ✅ SOLID principles (SRP: list_handler only displays)
- ✅ No function exceeds 20 lines
- ✅ Dataclass unchanged (existing Todo)
- ✅ Comprehensive error handling (empty list case)
- ✅ Module and function docstrings present
- ✅ Absolute imports from src/ root

**T006**: If README.md needs updates, add documentation for the list command:
- Command syntax: `python src/main.py list`
- Purpose: Display all todos
- Example output showing table format

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Already complete - no dependencies
- **Foundational (Phase 2)**: Already complete - no dependencies
- **User Stories (Phase 3+)**: Can start immediately (foundation ready)
  - User Story 1 (Phase 3): No dependencies - implements core list functionality
  - User Story 2 (Phase 4): Implemented within User Story 1 - no separate tasks
- **Polish (Phase 5)**: Depends on User Story 1 completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start immediately - No dependencies (foundation ready)
- **User Story 2 (P1)**: Already included in User Story 1 implementation - No separate work needed

### Within User Story 1

- T001 (TodoService.list_all) can be done first
- T002 (list_handler.py) can be done in parallel with T001 (different file)
- T003 (main.py update) depends on T002 being complete (needs to import handle_list)

**Execution Order**:
1. T001 and T002 can run in parallel (different files, no dependencies)
2. T003 must run after T002 (requires handle_list to exist)
3. T004, T005, T006 can run in parallel after T001-T003 complete

### Parallel Opportunities

- **Within User Story 1**: T001 and T002 marked [P] can run in parallel (different files)
- **Polish Phase**: T004 and T006 marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch T001 and T002 together (different files):
Task: "Extend TodoService with list_all() method in src/services/todo_service.py"
Task: "Create list_handler.py with handle_list() function in src/cli/list_handler.py"

# Then launch T003 after T002 completes:
Task: "Update main.py to add 'list' subcommand to argparse in src/main.py"
```

---

## Implementation Strategy

### MVP First (Both User Stories)

1. ✅ Setup already complete (from Add Todo feature)
2. ✅ Foundational already complete (from Add Todo feature)
3. Complete Phase 3: User Story 1 (T001, T002, T003)
4. User Story 2 automatically complete (included in T002)
5. **STOP and VALIDATE**: Execute manual test scenarios (T004)
6. Verify constitutional compliance (T005)
7. Update documentation if needed (T006)

### Incremental Delivery

1. ✅ Foundation ready (from Add Todo feature)
2. Add User Story 1 → Test independently → Feature complete! (MVP includes both US1 and US2)
3. Polish phase → Final validation and documentation

### Task Count Summary

- **Total Tasks**: 6 tasks (3 implementation + 3 polish)
- **User Story 1**: 3 tasks (T001, T002, T003)
- **User Story 2**: 0 tasks (included in US1)
- **Polish**: 3 tasks (T004, T005, T006)
- **Parallel Opportunities**: 2 pairs (T001+T002, T004+T006)

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- User Story 2 is implemented within User Story 1's empty list handling
- No automated tests (manual testing per constitution for hackathon scope)
- Estimated new code: ~25-30 lines total (5 lines service + 20 lines handler + 3-4 lines main.py)
- Commit after each task or logical group
- Stop at checkpoint to validate story independently
- All constitutional requirements verified in T005
