---
description: "Task list for Add Todo feature implementation"
---

# Tasks: Add Todo

**Input**: Design documents from `/specs/001-add-todo/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md

**Tests**: Manual testing only (per constitutional requirement). No automated test tasks included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story. All three user stories have P1 priority and work together to deliver the complete "Add Todo" feature.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

Single project structure:
- Source code: `src/` at repository root
- Models: `src/models/`
- Services: `src/services/`
- CLI handlers: `src/cli/`
- No automated tests directory (manual testing per constitution)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure per constitutional requirements

- [x] T001 Initialize UV project with Python 3.13+ in pyproject.toml
- [x] T002 [P] Create source directory structure: src/models/, src/services/, src/cli/
- [x] T003 [P] Create __init__.py files in src/, src/models/, src/services/, src/cli/

**Checkpoint**: Project structure ready per constitutional mandate (UV, src/ layout)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data model and service layer that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 [P] Implement Todo dataclass in src/models/todo.py with id, title, description, completed fields and complete type hints
- [x] T005 Implement TodoService class in src/services/todo_service.py with __init__, add() method, _todos list, and _next_id counter

**Checkpoint**: Foundation ready - Todo model and TodoService complete. User story implementation can now begin.

---

## Phase 3: User Story 1 - Create Todo with Valid Input (Priority: P1) 🎯 MVP

**Goal**: Users can successfully add a todo item with title and description via CLI, receive auto-incremented ID, and see success message

**Independent Test**: Execute `uv run src/main.py add "Buy groceries" "Get milk, bread, and eggs"` and verify output "Todo #1 added successfully"

**Why this is the MVP**: This is the foundational feature. Without the ability to add todos, no other features (view, update, delete, complete) have any value. This story delivers immediate user value by enabling task capture.

### Implementation for User Story 1

- [x] T006 [P] [US1] Implement handle_add function in src/cli/add_handler.py with input validation (title and description empty checks)
- [x] T007 [P] [US1] Implement main entry point in src/main.py with argparse setup, add subcommand, and handler routing
- [x] T008 [US1] Integrate add_handler with TodoService in src/cli/add_handler.py (call service.add(), print success message)

**Manual Test Scenarios for User Story 1** (from quickstart.md):
1. Add first todo → Expect "Todo #1 added successfully"
2. Add second todo → Expect "Todo #2 added successfully" (ID increment)
3. Add todo with special characters → Expect success with next ID
4. Add todo with unicode characters → Expect success with next ID

**Checkpoint**: At this point, User Story 1 should be fully functional. Users can add todos with valid input and receive success messages with auto-incremented IDs.

---

## Phase 4: User Story 2 - Handle Empty Title Input (Priority: P1)

**Goal**: System prevents creation of todos with empty or whitespace-only titles, displaying clear error message "Title cannot be empty"

**Independent Test**: Execute `uv run src/main.py add "" "Some description"` and verify output "Title cannot be empty" with no todo created

**Why this is P1**: Data validation is critical for maintaining data integrity. Empty titles would create unusable todos and degrade user experience. This must be implemented with the happy path.

### Implementation for User Story 2

- [x] T009 [US2] Add title validation logic to handle_add in src/cli/add_handler.py (strip and check empty, exit(1) on failure)

**Manual Test Scenarios for User Story 2** (from quickstart.md):
1. Empty title string → Expect "Title cannot be empty"
2. Whitespace-only title → Expect "Title cannot be empty"

**Checkpoint**: At this point, User Stories 1 AND 2 should both work. Valid inputs create todos, empty titles show error.

---

## Phase 5: User Story 3 - Handle Empty Description Input (Priority: P1)

**Goal**: System prevents creation of todos with empty or whitespace-only descriptions, displaying clear error message "Description cannot be empty"

**Independent Test**: Execute `uv run src/main.py add "Buy groceries" ""` and verify output "Description cannot be empty" with no todo created

**Why this is P1**: Descriptions provide context for todos. Empty descriptions would reduce the usefulness of the application. This validation ensures data quality and must be implemented alongside title validation.

### Implementation for User Story 3

- [x] T010 [US3] Add description validation logic to handle_add in src/cli/add_handler.py (strip and check empty, exit(1) on failure)

**Manual Test Scenarios for User Story 3** (from quickstart.md):
1. Empty description string → Expect "Description cannot be empty"
2. Whitespace-only description → Expect "Description cannot be empty"

**Checkpoint**: All user stories (1, 2, 3) are now complete and functional. Add feature fully implements spec requirements.

---

## Phase 6: Polish & Validation

**Purpose**: Final quality checks and documentation verification

- [x] T011 Verify all functions have complete type hints per constitutional requirement
- [x] T012 Verify all functions have docstrings per constitutional requirement
- [x] T013 Verify no function exceeds 20 lines per constitutional requirement
- [x] T014 [P] Verify all code follows SOLID principles (SRP for handlers, services, models)
- [x] T015 [P] Verify no code duplication (DRY principle)
- [x] T016 Run all manual test scenarios from quickstart.md and verify expected outputs
- [x] T017 Verify edge cases: both title and description empty (title error shown first), special characters, unicode characters

**Checkpoint**: Feature complete and ready for code review

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3, 4, 5)**: All depend on Foundational phase completion
  - User Story 1 (US1): Can start after Foundational - No dependencies on other stories
  - User Story 2 (US2): Can start after Foundational - Adds to US1 handler but independently testable
  - User Story 3 (US3): Can start after Foundational - Adds to US1 handler but independently testable
  - **Note**: US2 and US3 both modify the same file (add_handler.py) so cannot run in true parallel, but are separate validation concerns
- **Polish (Phase 6)**: Depends on all user stories (US1, US2, US3) being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Adds validation to US1's handler
- **User Story 3 (P1)**: Can start after US2 completion (same file modification) - Adds validation to US1's handler

### Within Each Phase

**Phase 2 (Foundational)**:
- T004 (Todo model) and T005 (TodoService) can run in parallel (different files)

**Phase 3 (User Story 1)**:
- T006 (handler) and T007 (main.py) can run in parallel (different files)
- T008 depends on T006 and T007 being complete (integration)

**Phase 4 (User Story 2)**:
- T009 depends on T006 being complete (modifies same handler)

**Phase 5 (User Story 3)**:
- T010 depends on T009 being complete (modifies same handler)

**Phase 6 (Polish)**:
- T011-T015 can run in parallel (different verification tasks)
- T016-T017 must run after all implementation complete

### Parallel Opportunities

- **Setup (Phase 1)**: T002 and T003 marked [P] can run in parallel
- **Foundational (Phase 2)**: T004 and T005 marked [P] can run in parallel
- **User Story 1 (Phase 3)**: T006 and T007 marked [P] can run in parallel
- **Polish (Phase 6)**: T011, T012, T013, T014, T015 marked [P] can run in parallel

---

## Parallel Example: Foundational Phase

```bash
# Launch both foundational tasks together (different files):
Task T004: "Implement Todo dataclass in src/models/todo.py"
Task T005: "Implement TodoService class in src/services/todo_service.py"
```

## Parallel Example: User Story 1

```bash
# Launch CLI handler and main.py together (different files):
Task T006: "Implement handle_add function in src/cli/add_handler.py"
Task T007: "Implement main entry point in src/main.py"

# After both complete, integrate:
Task T008: "Integrate add_handler with TodoService"
```

## Parallel Example: Polish Phase

```bash
# Launch all verification tasks together (independent checks):
Task T011: "Verify all functions have complete type hints"
Task T012: "Verify all functions have docstrings"
Task T013: "Verify no function exceeds 20 lines"
Task T014: "Verify SOLID principles"
Task T015: "Verify no code duplication"
```

---

## Implementation Strategy

### MVP First (All Three User Stories Required)

**Important**: For this feature, ALL three user stories are P1 priority and work together to deliver the complete "Add Todo" functionality. The MVP includes success case (US1) AND validation (US2, US3).

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (success case)
4. Complete Phase 4: User Story 2 (title validation)
5. Complete Phase 5: User Story 3 (description validation)
6. Complete Phase 6: Polish & Validation
7. **VALIDATE**: Run all manual tests from quickstart.md
8. Ready for code review and commit

### Sequential Execution (Recommended)

Given that US2 and US3 both modify the same file (add_handler.py), sequential execution is recommended:

1. Phase 1: Setup (parallel T002, T003)
2. Phase 2: Foundational (parallel T004, T005)
3. Phase 3: User Story 1 (parallel T006, T007 → then T008)
4. **Test US1**: Verify basic add functionality works
5. Phase 4: User Story 2 (T009)
6. **Test US2**: Verify title validation works
7. Phase 5: User Story 3 (T010)
8. **Test US3**: Verify description validation works
9. Phase 6: Polish (parallel T011-T015, then T016-T017)
10. **Final validation**: All test scenarios pass

### Testing Checkpoints

**After Phase 3 (US1)**:
```bash
uv run src/main.py add "Buy groceries" "Get milk and bread"
# Expected: Todo #1 added successfully
```

**After Phase 4 (US2)**:
```bash
uv run src/main.py add "" "Some description"
# Expected: Title cannot be empty
```

**After Phase 5 (US3)**:
```bash
uv run src/main.py add "Buy groceries" ""
# Expected: Description cannot be empty
```

**After Phase 6 (Polish)**:
```bash
# Run all 10 test scenarios from quickstart.md
# All should pass with expected outputs
```

---

## Task Summary

**Total Tasks**: 17
- Phase 1 (Setup): 3 tasks
- Phase 2 (Foundational): 2 tasks
- Phase 3 (User Story 1): 3 tasks
- Phase 4 (User Story 2): 1 task
- Phase 5 (User Story 3): 1 task
- Phase 6 (Polish): 7 tasks

**Parallel Opportunities**: 8 tasks marked [P] can run in parallel with other tasks
- Setup: 2 parallel tasks (T002, T003)
- Foundational: 2 parallel tasks (T004, T005)
- User Story 1: 2 parallel tasks (T006, T007)
- Polish: 5 parallel tasks (T011-T015) + 2 serial tasks (T016-T017)

**User Stories Covered**: 3 (all P1 priority)
- US1: Create Todo with Valid Input (3 tasks)
- US2: Handle Empty Title Input (1 task)
- US3: Handle Empty Description Input (1 task)

**Testing Strategy**: Manual testing (10 test scenarios defined in quickstart.md)

**Constitutional Compliance**: All tasks follow constitutional requirements (UV, Python 3.13+, type hints, docstrings, 20-line limit, dataclasses, SOLID principles)

---

## Notes

- All tasks include exact file paths for clarity
- [P] tasks operate on different files and can run in parallel
- [Story] labels (US1, US2, US3) map tasks to specific user stories for traceability
- No automated test tasks (manual testing per constitution)
- Validation tasks (T009, T010) modify same file, so must run sequentially
- Each checkpoint enables independent validation of that story's functionality
- Stop at any checkpoint to validate incrementally
- All tasks designed to be LLM-executable without additional context
