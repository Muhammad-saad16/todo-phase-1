---
description: "Task list for Update Todo feature implementation"
---

# Tasks: Update Todo

**Input**: Design documents from `/specs/003-update-todo/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: No automated tests requested (manual testing per constitution)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Paths shown below assume single project structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: No new setup required - extends existing Add/List Todo infrastructure

✅ **Already Complete**: Project structure, UV package manager, TodoService class, argparse CLI framework

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core service layer methods that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T001 [P] Implement get_by_id() method in src/services/todo_service.py
- [X] T002 [P] Implement update() method in src/services/todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Update Todo Title and Description (Priority: P1) 🎯 MVP

**Goal**: Enable users to update an existing todo's title and description by ID with validation and success confirmation

**Independent Test**: Add a todo, run update command with new values, verify todo displays updated information when listed

### Implementation for User Story 1

- [X] T003 [US1] Create update_handler.py with handle_update() function in src/cli/update_handler.py
- [X] T004 [US1] Add validation for non-empty title in src/cli/update_handler.py
- [X] T005 [US1] Add validation for non-empty description in src/cli/update_handler.py
- [X] T006 [US1] Call service.update() and handle response in src/cli/update_handler.py
- [X] T007 [US1] Print success message "Todo #X updated successfully" in src/cli/update_handler.py
- [X] T008 [US1] Add update subparser with id, title, description arguments in src/main.py
- [X] T009 [US1] Add update command routing in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

### Manual Testing for User Story 1

- [X] T010 [US1] Test successful update of existing todo
- [X] T011 [US1] Test update displays correct values in list command
- [X] T012 [US1] Test multiple todos remain unchanged when updating one

**User Story 1 Complete** ✅

---

## Phase 4: User Story 2 - Handle Empty Title Validation (Priority: P1)

**Goal**: Prevent data corruption by rejecting updates with empty titles and providing clear error feedback

**Independent Test**: Attempt to update a todo with empty title, verify error message and original values preserved

### Implementation for User Story 2

✅ **Already Implemented in US1**: Title validation in handle_update() (T004)

### Manual Testing for User Story 2

- [X] T013 [US2] Test empty title shows "Title cannot be empty" error
- [X] T014 [US2] Test original todo values preserved after title validation failure

**User Story 2 Complete** ✅

---

## Phase 5: User Story 3 - Handle Empty Description Validation (Priority: P1)

**Goal**: Ensure task completeness by rejecting updates with empty descriptions and providing clear error feedback

**Independent Test**: Attempt to update a todo with empty description, verify error message and original values preserved

### Implementation for User Story 3

✅ **Already Implemented in US1**: Description validation in handle_update() (T005)

### Manual Testing for User Story 3

- [X] T015 [US3] Test empty description shows "Description cannot be empty" error
- [X] T016 [US3] Test original todo values preserved after description validation failure

**User Story 3 Complete** ✅

---

## Phase 6: User Story 4 - Handle Non-Existent Todo ID (Priority: P1)

**Goal**: Provide clear feedback when users attempt to update non-existent todos

**Independent Test**: Attempt to update a todo with ID that doesn't exist, verify "not found" error message

### Implementation for User Story 4

✅ **Already Implemented in US1**: ID lookup and error handling via service.update() bool return (T006, T007)

### Manual Testing for User Story 4

- [X] T017 [US4] Test non-existent ID shows "Todo #X not found" error
- [X] T018 [US4] Test update attempt with ID 99 when only IDs 1-2 exist
- [X] T019 [US4] Test update attempt when no todos exist

**User Story 4 Complete** ✅

---

## Phase 7: Edge Cases & Polish

**Purpose**: Validate edge cases and cross-cutting requirements

- [X] T020 [P] Test update with special characters (quotes, apostrophes, ampersands)
- [X] T021 [P] Test update with very long title and description text
- [X] T022 [P] Test updating a completed todo preserves completion status
- [X] T023 Verify all functions stay under 20-line constitutional limit
- [X] T024 Verify complete type hints on all new methods
- [X] T025 Verify docstrings on all new methods
- [X] T026 Run all 7 test scenarios from quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: ✅ Already complete (from Add/List features)
- **Foundational (Phase 2)**: Start immediately - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can proceed in parallel once Phase 2 is complete
  - Or sequentially in order (US1 → US2 → US3 → US4)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Phase 2 (T001, T002) - No dependencies on other stories
- **User Story 2 (P1)**: ✅ Implementation included in US1 - Only needs testing
- **User Story 3 (P1)**: ✅ Implementation included in US1 - Only needs testing
- **User Story 4 (P1)**: ✅ Implementation included in US1 - Only needs testing

### Within Each User Story

- Core implementation (US1) before validation testing (US2, US3, US4)
- Service layer (T001, T002) before handler layer (T003-T007)
- Handler complete before CLI routing (T008, T009)
- Implementation complete before manual testing

### Parallel Opportunities

- **Phase 2**: T001 and T002 can run in parallel (different methods, no dependencies)
- **Phase 3 (US1)**:
  - T003, T004, T005 are sequential (same file, building handle_update())
  - T006, T007 are sequential (same function, dependent logic)
  - T008 and T009 are sequential (same file, dependent)
- **Manual Testing**: All test tasks within each story can run together as a test suite
- **Phase 7**: T020, T021, T022 can run in parallel (independent test scenarios)

---

## Parallel Example: Foundational Phase

```bash
# Launch foundational service methods together:
Task: "Implement get_by_id() method in src/services/todo_service.py"
Task: "Implement update() method in src/services/todo_service.py"
```

## Parallel Example: User Story 1 Manual Tests

```bash
# Launch all User Story 1 tests together:
Task: "Test successful update of existing todo"
Task: "Test update displays correct values in list command"
Task: "Test multiple todos remain unchanged when updating one"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2: Foundational (T001, T002) - ~20 lines
2. Complete Phase 3: User Story 1 Implementation (T003-T009) - ~35 lines
3. Complete Phase 3: User Story 1 Manual Testing (T010-T012)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready - Users can now update todos!

### Full Feature Delivery

1. Complete Phase 2: Foundational → Foundation ready
2. Complete Phase 3: User Story 1 → Test independently (T010-T012) → MVP Ready! 🎯
3. Complete Phase 4: User Story 2 → Test independently (T013-T014)
4. Complete Phase 5: User Story 3 → Test independently (T015-T016)
5. Complete Phase 6: User Story 4 → Test independently (T017-T019)
6. Complete Phase 7: Edge Cases & Polish → Feature Complete! ✅

### Constitutional Compliance Strategy

After implementation (before polish phase):
1. Count lines in each function (must be ≤20)
2. Verify type hints on all new methods
3. Verify docstrings on all new methods
4. If any function exceeds 20 lines, refactor before proceeding

---

## Notes

- [P] tasks = different files or different methods, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently testable
- Manual testing aligns with constitutional requirements (no automated test framework for hackathon)
- Commit after each logical group (Phase 2, Phase 3 implementation, etc.)
- Stop at any checkpoint to validate independently
- US2, US3, US4 validations are implemented as part of US1 - only testing is separate

## Task Count Summary

- **Phase 2 (Foundational)**: 2 tasks
- **Phase 3 (US1 Implementation)**: 7 tasks
- **Phase 3 (US1 Testing)**: 3 tasks
- **Phase 4 (US2 Testing)**: 2 tasks
- **Phase 5 (US3 Testing)**: 2 tasks
- **Phase 6 (US4 Testing)**: 3 tasks
- **Phase 7 (Polish)**: 7 tasks
- **Total**: 26 tasks

**Code Estimate**: ~55 lines (20 service + 30 handler + 5 main)
