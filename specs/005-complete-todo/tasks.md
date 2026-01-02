---
description: "Task list for Mark Complete Todo feature implementation"
---

# Tasks: Mark Complete Todo

**Input**: Design documents from `/specs/005-complete-todo/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Manual testing only (no automated test framework per constitutional requirement)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Paths shown below assume single project structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: No new setup required - extends existing Add/List/Update/Delete Todo infrastructure

✅ **Already Complete**: Project structure, UV package manager, TodoService class with get_by_id(), argparse CLI framework, Todo model with completed field

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core service layer method that BOTH user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T001 Implement toggle_complete() method in src/services/todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Toggle Todo Completion Status (Priority: P1) 🎯 MVP

**Goal**: Enable users to toggle a todo's completion status by ID with context-aware success messages

**Independent Test**: Add a todo, toggle it to complete (verify ✓ in list and "marked as complete" message), toggle it to incomplete (verify ✗ in list and "marked as incomplete" message)

### Implementation for User Story 1

- [X] T002 [US1] Create complete_handler.py with handle_complete() function in src/cli/complete_handler.py
- [X] T003 [US1] Call service.toggle_complete() and handle False response in src/cli/complete_handler.py
- [X] T004 [US1] Get updated todo and determine status message in src/cli/complete_handler.py
- [X] T005 [US1] Print context-aware success message in src/cli/complete_handler.py
- [X] T006 [US1] Add complete subparser with id argument (type=int) in src/main.py
- [X] T007 [US1] Add complete command routing in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

### Manual Testing for User Story 1

- [X] T008 [US1] Test toggle incomplete todo to complete (verify "marked as complete" message)
- [X] T009 [US1] Test toggle complete todo to incomplete (verify "marked as incomplete" message)
- [X] T010 [US1] Test ✓ appears in list for complete todos
- [X] T011 [US1] Test ✗ appears in list for incomplete todos
- [X] T012 [US1] Test repeated toggling (verify alternating states and messages)
- [X] T013 [US1] Test toggle one todo in mixed status list (verify others unchanged)

**User Story 1 Complete** ✅

---

## Phase 4: User Story 2 - Handle Non-Existent Todo (Priority: P1)

**Goal**: Provide clear feedback when users attempt to toggle non-existent todos

**Independent Test**: Attempt to toggle a todo with ID that doesn't exist, verify "Todo #99 not found" error message and exit code 1

### Implementation for User Story 2

✅ **Already Implemented in US1**: Error handling via service.toggle_complete() bool return (T003)

- [X] T014 [US2] Handle False response from service.toggle_complete() in src/cli/complete_handler.py
- [X] T015 [US2] Print error message "Todo #X not found" for False response in src/cli/complete_handler.py
- [X] T016 [US2] Exit with status code 1 on not-found error in src/cli/complete_handler.py

**Checkpoint**: At this point, User Story 2 should be fully functional and testable independently

### Manual Testing for User Story 2

- [X] T017 [US2] Test toggle non-existent ID shows "Todo #X not found" error
- [X] T018 [US2] Test toggle from empty list shows "not found" error
- [X] T019 [US2] Test toggle already-deleted todo shows "not found" error
- [X] T020 [US2] Test error exit code is 1

**User Story 2 Complete** ✅

---

## Phase 5: Edge Cases & Polish

**Purpose**: Validate edge cases and cross-cutting requirements

- [X] T021 [P] Test toggle immediately after adding todo (verify works on default False state)
- [X] T022 [P] Test toggle with non-sequential IDs in list (e.g., 1, 3, 7)
- [X] T023 [P] Test argparse handles non-integer ID with error message
- [X] T024 Verify toggle_complete() method stays under 20-line constitutional limit
- [X] T025 Verify complete type hints on toggle_complete() method
- [X] T026 Verify docstring on toggle_complete() method
- [X] T027 Verify handle_complete() stays under 20-line limit
- [X] T028 Verify complete type hints on handle_complete() function
- [X] T029 Verify docstring on handle_complete() function
- [X] T030 Create manual test script test_complete_feature.py at repository root
- [X] T031 Run all manual test scenarios from test_complete_feature.py
- [X] T032 Verify list command displays ✓/✗ status correctly (visual check)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: ✅ Already complete (from Add/List/Update/Delete features)
- **Foundational (Phase 2)**: Start immediately - BLOCKS both user stories
- **User Stories (Phase 3-4)**: Both depend on Foundational phase completion
  - User stories can proceed in parallel once Phase 2 is complete
  - Or sequentially in order (US1 → US2)
- **Polish (Phase 5)**: Depends on both user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Phase 2 (T001) - No dependencies on US2
- **User Story 2 (P1)**: Depends on US1 implementation (T002-T005) - Error handling extends US1

### Within Each User Story

- Core implementation (US1) before error handling extension (US2)
- Service layer (T001) before handler layer (T002-T005)
- Handler complete before CLI routing (T006, T007)
- Implementation complete before manual testing

### Parallel Opportunities

- **Phase 2**: Single task (T001), must complete first
- **Phase 3 (US1)**:
  - T002, T003, T004, T005 are sequential (same file, building handle_complete())
  - T006 and T007 are sequential (same file, dependent)
- **Phase 4 (US2)**:
  - T014, T015, T016 are sequential (same function, dependent logic)
  - Note: US2 tasks overlap with US1 tasks (T003 already handles False response)
- **Manual Testing**: All test tasks within each story can run together as a test suite
- **Phase 5**: T021, T022, T023 can run in parallel (independent test scenarios)

---

## Parallel Example: Foundational Phase

```bash
# Single foundational task:
Task: "Implement toggle_complete() method in src/services/todo_service.py"
```

## Parallel Example: User Story 1 Manual Tests

```bash
# Launch all User Story 1 tests together:
Task: "Test toggle incomplete todo to complete"
Task: "Test toggle complete todo to incomplete"
Task: "Test ✓ appears in list for complete todos"
Task: "Test ✗ appears in list for incomplete todos"
Task: "Test repeated toggling"
Task: "Test toggle one todo in mixed status list"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2: Foundational (T001) - ~8 lines
2. Complete Phase 3: User Story 1 Implementation (T002-T007) - ~27 lines
3. Complete Phase 3: User Story 1 Manual Testing (T008-T013)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready - Users can now toggle todos!

### Full Feature Delivery

1. Complete Phase 2: Foundational → Foundation ready
2. Complete Phase 3: User Story 1 → Test independently (T008-T013) → MVP Ready! 🎯
3. Complete Phase 4: User Story 2 → Test independently (T017-T020)
4. Complete Phase 5: Edge Cases & Polish → Feature Complete! ✅

### Constitutional Compliance Strategy

After implementation (before polish phase):
1. Count lines in toggle_complete() method (must be ≤20)
2. Count lines in handle_complete() function (must be ≤20)
3. Verify type hints on toggle_complete() method
4. Verify docstring on toggle_complete() method
5. Verify type hints on handle_complete() function
6. Verify docstring on handle_complete() function
7. If any function exceeds 20 lines, refactor before proceeding

---

## Notes

- [P] tasks = different files or independent test scenarios
- [Story] label maps task to specific user story for traceability
- Each user story should be independently testable
- Manual testing aligns with constitutional requirements (no automated test framework for hackathon)
- Commit after each logical group (Phase 2, Phase 3 implementation, etc.)
- Stop at any checkpoint to validate independently
- US2 error handling extends US1 - T014-T016 overlap with T003 (handler already checks False response)

## Task Count Summary

- **Phase 2 (Foundational)**: 1 task
- **Phase 3 (US1 Implementation)**: 6 tasks
- **Phase 3 (US1 Testing)**: 6 tasks
- **Phase 4 (US2 Implementation)**: 3 tasks (overlap with US1)
- **Phase 4 (US2 Testing)**: 4 tasks
- **Phase 5 (Polish)**: 12 tasks
- **Total**: 32 tasks

**Code Estimate**: ~35 lines (8 service + 17 handler + 10 main)

---

## Detailed Task Descriptions

### Phase 2: Foundational

**T001 - Implement toggle_complete() method in src/services/todo_service.py**
- Add method to TodoService class after delete() method
- Method signature: `def toggle_complete(self, todo_id: int) -> bool:`
- Logic: Call get_by_id(), return False if None, toggle completed field, return True
- Include complete docstring with Args and Returns
- Line count: ~8 lines (under 20-line limit)
- Example from research.md and contracts/service-contract.md

### Phase 3: User Story 1 Implementation

**T002 - Create complete_handler.py with handle_complete() function in src/cli/complete_handler.py**
- Create new file: src/cli/complete_handler.py
- Add module docstring: "CLI handler for the complete command."
- Import sys, argparse.Namespace, TodoService
- Function signature: `def handle_complete(args: Namespace, service: TodoService) -> None:`
- Include complete docstring with Args

**T003 - Call service.toggle_complete() and handle False response in src/cli/complete_handler.py**
- In handle_complete() function, call: `if not service.toggle_complete(args.id):`
- This handles the error case (returns False when todo not found)
- Sets up for error message and exit in T014-T016

**T004 - Get updated todo and determine status message in src/cli/complete_handler.py**
- After successful toggle (when T003 condition is False), call: `todo = service.get_by_id(args.id)`
- Determine message: `status_msg = "complete" if todo.completed else "incomplete"`
- This enables context-aware messaging

**T005 - Print context-aware success message in src/cli/complete_handler.py**
- Print: `f"Todo #{args.id} marked as {status_msg}"`
- Message varies based on new status (complete/incomplete)
- Satisfies FR-004 and FR-005

**T006 - Add complete subparser with id argument (type=int) in src/main.py**
- Add import: `from src.cli.complete_handler import handle_complete`
- Create helper function: `_add_complete_parser(subparsers)`
- Add subparser: `complete_parser = subparsers.add_parser("complete", help="Toggle todo completion status")`
- Add argument: `complete_parser.add_argument("id", type=int, help="Todo ID to toggle")`

**T007 - Add complete command routing in src/main.py**
- In create_parser(), call: `_add_complete_parser(subparsers)`
- In main(), add: `elif args.command == "complete": handle_complete(args, service)`

### Phase 3: User Story 1 Manual Testing

**T008 - Test toggle incomplete todo to complete**
- Add todo via CLI
- Toggle it via: `uv run python src/main.py complete <id>`
- Verify message: "Todo #X marked as complete"
- Verify exit code 0

**T009 - Test toggle complete todo to incomplete**
- Create todo and manually set completed=True
- Toggle it via CLI
- Verify message: "Todo #X marked as incomplete"
- Verify exit code 0

**T010 - Test ✓ appears in list for complete todos**
- Toggle a todo to complete
- Run list command
- Verify ✓ appears in Status column

**T011 - Test ✗ appears in list for incomplete todos**
- Create or toggle a todo to incomplete
- Run list command
- Verify ✗ appears in Status column

**T012 - Test repeated toggling**
- Toggle same todo 3+ times
- Verify alternating complete/incomplete messages
- Verify state actually changes each time

**T013 - Test toggle one todo in mixed status list**
- Create 3 todos with mixed completion status
- Toggle middle todo
- Verify only target todo changes, others remain unchanged

### Phase 4: User Story 2 Implementation

**T014 - Handle False response from service.toggle_complete() in src/cli/complete_handler.py**
- Already implemented in T003: `if not service.toggle_complete(args.id):`
- This task validates the error path exists

**T015 - Print error message "Todo #X not found" for False response in src/cli/complete_handler.py**
- Inside the if block from T003, add: `print(f"Todo #{args.id} not found")`
- Satisfies FR-006

**T016 - Exit with status code 1 on not-found error in src/cli/complete_handler.py**
- After error message, add: `sys.exit(1)`
- Satisfies FR-008

### Phase 4: User Story 2 Manual Testing

**T017 - Test toggle non-existent ID shows "Todo #X not found" error**
- Create todos with IDs 1-3
- Try to toggle ID 99
- Verify error message and exit code 1

**T018 - Test toggle from empty list shows "not found" error**
- Start with empty TodoService
- Try to toggle any ID
- Verify error message

**T019 - Test toggle already-deleted todo shows "not found" error**
- Add todo, delete it
- Try to toggle the deleted ID
- Verify error message

**T020 - Test error exit code is 1**
- Trigger any error scenario
- Capture exit code: `echo $?` (bash) or check in test script
- Verify equals 1

### Phase 5: Edge Cases & Polish

**T021 - Test toggle immediately after adding todo**
- Add todo (defaults to completed=False)
- Immediately toggle it
- Verify "marked as complete" message

**T022 - Test toggle with non-sequential IDs in list**
- Create todos 1, 2, 3
- Delete todo 2 (creates gap)
- Toggle todo 3
- Verify works correctly with non-sequential IDs

**T023 - Test argparse handles non-integer ID with error message**
- Try: `uv run python src/main.py complete abc`
- Verify argparse error (not application error)

**T024 - Verify toggle_complete() method stays under 20-line constitutional limit**
- Read src/services/todo_service.py
- Count lines in toggle_complete() method (excluding docstring)
- Verify ≤20 lines

**T025 - Verify complete type hints on toggle_complete() method**
- Check method signature has: `def toggle_complete(self, todo_id: int) -> bool:`
- Verify all parameters and return type annotated

**T026 - Verify docstring on toggle_complete() method**
- Verify docstring exists
- Verify includes Args and Returns sections

**T027 - Verify handle_complete() stays under 20-line limit**
- Read src/cli/complete_handler.py
- Count lines in handle_complete() function (excluding docstring)
- Verify ≤20 lines (estimated 17 lines)

**T028 - Verify complete type hints on handle_complete() function**
- Check function signature has: `def handle_complete(args: Namespace, service: TodoService) -> None:`
- Verify all parameters and return type annotated

**T029 - Verify docstring on handle_complete() function**
- Verify docstring exists
- Verify includes Args section

**T030 - Create manual test script test_complete_feature.py at repository root**
- Create file: test_complete_feature.py
- Use template from quickstart.md
- Include all 9 test scenarios

**T031 - Run all manual test scenarios from test_complete_feature.py**
- Execute: `uv run python test_complete_feature.py`
- Verify all tests pass (7+ scenarios)

**T032 - Verify list command displays ✓/✗ status correctly**
- Run list command with mixed completion statuses
- Visual verification: ✓ for complete, ✗ for incomplete
- This is validation that existing list handler works (no changes needed)
