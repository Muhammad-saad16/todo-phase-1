---
description: "Task list for Delete Todo feature implementation"
---

# Tasks: Delete Todo

**Input**: Design documents from `/specs/004-delete-todo/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: No automated tests requested (manual testing per constitution)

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

**Purpose**: No new setup required - extends existing Add/List/Update Todo infrastructure

✅ **Already Complete**: Project structure, UV package manager, TodoService class with get_by_id(), argparse CLI framework

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core service layer method that BOTH user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T001 Implement delete() method in src/services/todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Delete Existing Todo (Priority: P1) 🎯 MVP

**Goal**: Enable users to delete an existing todo by ID with success confirmation

**Independent Test**: Add a todo, delete it by ID, verify it no longer appears in the list and remaining todos keep original IDs

### Implementation for User Story 1

- [X] T002 [US1] Create delete_handler.py with handle_delete() function in src/cli/delete_handler.py
- [X] T003 [US1] Call service.delete() and handle True response in src/cli/delete_handler.py
- [X] T004 [US1] Print success message "Todo #X deleted successfully" in src/cli/delete_handler.py
- [X] T005 [US1] Add delete subparser with id argument (type=int) in src/main.py
- [X] T006 [US1] Add delete command routing in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

### Manual Testing for User Story 1

- [X] T007 [US1] Test successful deletion of existing todo
- [X] T008 [US1] Test deleted todo is removed from list
- [X] T009 [US1] Test remaining todos retain original IDs after deletion
- [X] T010 [US1] Test deleting last remaining todo (list becomes empty)

**User Story 1 Complete** ✅

---

## Phase 4: User Story 2 - Handle Non-Existent Todo (Priority: P1)

**Goal**: Provide clear feedback when users attempt to delete non-existent todos

**Independent Test**: Attempt to delete a todo with ID that doesn't exist, verify "not found" error message and exit code 1

### Implementation for User Story 2

✅ **Already Implemented in US1**: Error handling via service.delete() bool return (T003)

- [X] T011 [US2] Handle False response from service.delete() in src/cli/delete_handler.py
- [X] T012 [US2] Print error message "Todo #X not found" for False response in src/cli/delete_handler.py
- [X] T013 [US2] Exit with status code 1 on not-found error in src/cli/delete_handler.py

**Checkpoint**: At this point, User Story 2 should be fully functional and testable independently

### Manual Testing for User Story 2

- [X] T014 [US2] Test delete non-existent ID shows "Todo #X not found" error
- [X] T015 [US2] Test delete from empty list shows "not found" error
- [X] T016 [US2] Test delete already-deleted todo shows "not found" error
- [X] T017 [US2] Test error exit code is 1

**User Story 2 Complete** ✅

---

## Phase 5: Edge Cases & Polish

**Purpose**: Validate edge cases and cross-cutting requirements

- [X] T018 [P] Test delete from list with non-sequential IDs (e.g., 1, 3, 7)
- [X] T019 [P] Test delete completed todo (verify works same as active)
- [X] T020 [P] Test argparse handles non-integer ID with error message
- [X] T021 Verify delete() method stays under 20-line constitutional limit
- [X] T022 Verify complete type hints on delete() method
- [X] T023 Verify docstring on delete() method
- [X] T024 Verify handle_delete() stays under 20-line limit
- [X] T025 Run all 7 test scenarios from quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: ✅ Already complete (from Add/List/Update features)
- **Foundational (Phase 2)**: Start immediately - BLOCKS both user stories
- **User Stories (Phase 3-4)**: Both depend on Foundational phase completion
  - User stories can proceed in parallel once Phase 2 is complete
  - Or sequentially in order (US1 → US2)
- **Polish (Phase 5)**: Depends on both user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Phase 2 (T001) - No dependencies on US2
- **User Story 2 (P1)**: Depends on US1 implementation (T002-T004) - Error handling extends US1

### Within Each User Story

- Core implementation (US1) before error handling extension (US2)
- Service layer (T001) before handler layer (T002-T004)
- Handler complete before CLI routing (T005, T006)
- Implementation complete before manual testing

### Parallel Opportunities

- **Phase 2**: Single task (T001), must complete first
- **Phase 3 (US1)**:
  - T002, T003, T004 are sequential (same file, building handle_delete())
  - T005 and T006 are sequential (same file, dependent)
- **Phase 4 (US2)**:
  - T011, T012, T013 are sequential (same function, dependent logic)
- **Manual Testing**: All test tasks within each story can run together as a test suite
- **Phase 5**: T018, T019, T020 can run in parallel (independent test scenarios)

---

## Parallel Example: Foundational Phase

```bash
# Single foundational task:
Task: "Implement delete() method in src/services/todo_service.py"
```

## Parallel Example: User Story 1 Manual Tests

```bash
# Launch all User Story 1 tests together:
Task: "Test successful deletion of existing todo"
Task: "Test deleted todo is removed from list"
Task: "Test remaining todos retain original IDs after deletion"
Task: "Test deleting last remaining todo (list becomes empty)"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2: Foundational (T001) - ~10 lines
2. Complete Phase 3: User Story 1 Implementation (T002-T006) - ~20 lines
3. Complete Phase 3: User Story 1 Manual Testing (T007-T010)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready - Users can now delete todos!

### Full Feature Delivery

1. Complete Phase 2: Foundational → Foundation ready
2. Complete Phase 3: User Story 1 → Test independently (T007-T010) → MVP Ready! 🎯
3. Complete Phase 4: User Story 2 → Test independently (T014-T017)
4. Complete Phase 5: Edge Cases & Polish → Feature Complete! ✅

### Constitutional Compliance Strategy

After implementation (before polish phase):
1. Count lines in delete() method (must be ≤20)
2. Count lines in handle_delete() function (must be ≤20)
3. Verify type hints on delete() method
4. Verify docstring on delete() method
5. If any function exceeds 20 lines, refactor before proceeding

---

## Notes

- [P] tasks = different files or independent test scenarios
- [Story] label maps task to specific user story for traceability
- Each user story should be independently testable
- Manual testing aligns with constitutional requirements (no automated test framework for hackathon)
- Commit after each logical group (Phase 2, Phase 3 implementation, etc.)
- Stop at any checkpoint to validate independently
- US2 error handling extends US1 - only error path testing is separate

## Task Count Summary

- **Phase 2 (Foundational)**: 1 task
- **Phase 3 (US1 Implementation)**: 5 tasks
- **Phase 3 (US1 Testing)**: 4 tasks
- **Phase 4 (US2 Implementation)**: 3 tasks
- **Phase 4 (US2 Testing)**: 4 tasks
- **Phase 5 (Polish)**: 8 tasks
- **Total**: 25 tasks

**Code Estimate**: ~35 lines (10 service + 20 handler + 5 main)
