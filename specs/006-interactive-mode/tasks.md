---
description: "Task list for Interactive Mode feature implementation"
---

# Tasks: Interactive Mode

**Input**: Design documents from `/specs/006-interactive-mode/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md

**Tests**: Manual testing only (per constitutional requirement - no automated test framework)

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

**Purpose**: No new setup required - extends existing Todo CLI infrastructure from features 001-005

✅ **Already Complete**:
- Project structure (src/models, src/services, src/cli, src/main.py)
- UV package manager configured
- Python 3.13+ environment
- Existing command handlers (add, list, update, delete, complete)
- TodoService and Todo dataclass

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core interactive mode functions that BOTH user stories 1 and 2 depend on

**⚠️ CRITICAL**: No user story work can begin until these 4 functions are implemented

- [x] T001 Add imports to src/main.py (shlex, sys from existing import statement)
- [x] T002 Implement show_help() function in src/main.py (8 lines, displays 7 commands)
- [x] T003 Implement _execute_command() helper in src/main.py (19 lines, routes to handlers)
- [x] T004 Implement parse_and_execute() function in src/main.py (14 lines, parses input and calls _execute_command)
- [x] T005 Implement run_interactive() function in src/main.py (11 lines, REPL loop)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Interactive Session Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to start an interactive session where todo data persists across multiple commands without restarting the application

**Independent Test**: Start application without arguments, add 2 todos, list them, complete one, verify both operations persist in the same session and data remains available throughout

### Implementation for User Story 1

- [x] T006 [US1] Modify main() function to detect interactive mode in src/main.py (check len(sys.argv) == 1)
- [x] T007 [US1] Add interactive mode entry point in main() in src/main.py (create TodoService, call run_interactive)
- [x] T008 [US1] Add return statement after run_interactive in main() to prevent command mode execution

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

### Manual Testing for User Story 1

- [x] T009 [US1] Test welcome message displays on startup (run without args, verify "Todo CLI - Interactive Mode")
- [x] T010 [US1] Test prompt displays correctly (verify "todo> " appears)
- [x] T011 [US1] Test data persists across add commands (add 2 todos, list, verify both shown)
- [x] T012 [US1] Test data persists across different operations (add → list → complete → list → delete → list)
- [x] T013 [US1] Test exit command terminates with goodbye (type "exit", verify "Goodbye!" message)
- [x] T014 [US1] Test session persistence across 10+ commands (add/list/update/delete/complete mix)

**User Story 1 Complete** ✅

---

## Phase 4: User Story 2 - Interactive Command Routing (Priority: P1) 🎯 MVP

**Goal**: Enable users to execute all existing CLI commands (add, list, update, delete, complete) within the interactive session using simplified syntax

**Independent Test**: In interactive session, execute each command (add, list, update, delete, complete) and verify they work identically to command-line mode but with persistent state

**⚠️ NOTE**: This story's implementation is already complete via the foundational functions (T002-T005). This phase focuses on testing to verify all commands work correctly.

### Manual Testing for User Story 2

- [x] T015 [US2] Test add command in interactive mode (verify "add \"Title\" \"Desc\"" works)
- [x] T016 [US2] Test list command in interactive mode (verify "list" displays todos with ✓/✗)
- [x] T017 [US2] Test update command in interactive mode (verify "update 1 \"New\" \"Desc\"" works)
- [x] T018 [US2] Test delete command in interactive mode (verify "delete 1" removes todo)
- [x] T019 [US2] Test complete command in interactive mode (verify "complete 1" toggles status with context-aware message)
- [x] T020 [US2] Test all commands produce identical output to command-line mode (compare messages)

**User Story 2 Complete** ✅

---

## Phase 5: User Story 3 - Help and Error Handling (Priority: P2)

**Goal**: Provide users with helpful guidance when they enter invalid commands or need assistance with available operations

**Independent Test**: Type 'help' to see all commands, type invalid command to see error message with usage hint

**⚠️ NOTE**: Help command already implemented in T002 (show_help). This phase focuses on error handling enhancements.

### Implementation for User Story 3

- [x] T021 [US3] Verify show_help() displays all 7 commands (add/list/update/delete/complete/help/exit)
- [x] T022 [US3] Verify invalid command shows error in _execute_command() (already in else clause)
- [x] T023 [US3] Verify error message includes "Type 'help' for available commands" hint

**Checkpoint**: At this point, User Story 3 should be fully functional

### Manual Testing for User Story 3

- [x] T024 [US3] Test help command displays all commands (type "help", verify 7 commands listed)
- [x] T025 [US3] Test invalid command shows error (type "foo", verify error with help hint)
- [x] T026 [US3] Test command with wrong arguments shows error (type "add", verify error message)
- [x] T027 [US3] Test empty input handled gracefully (press Enter, verify prompt redisplays)

**User Story 3 Complete** ✅

---

## Phase 6: User Story 4 - Graceful Exit and Interruption (Priority: P3)

**Goal**: Enable users to exit the session cleanly via 'exit' command or Ctrl+C without seeing error messages

**Independent Test**: Exit via 'exit' command (shows goodbye), exit via Ctrl+C (exits cleanly without traceback)

**⚠️ NOTE**: Exit command already implemented in parse_and_execute (T004). This phase focuses on Ctrl+C/Ctrl+D handling.

### Implementation for User Story 4

- [x] T028 [US4] Verify run_interactive() has try/except for KeyboardInterrupt (already in foundational T005)
- [x] T029 [US4] Verify run_interactive() has try/except for EOFError (already in foundational T005)
- [x] T030 [US4] Verify goodbye message on all exit paths (exit command, Ctrl+C, Ctrl+D)

**Checkpoint**: At this point, User Story 4 should be fully functional

### Manual Testing for User Story 4

- [x] T031 [US4] Test exit command shows goodbye (type "exit", verify "Goodbye!" and clean exit code 0)
- [x] T032 [US4] Test Ctrl+C exits gracefully (press Ctrl+C, verify "\nGoodbye!" and no traceback)
- [x] T033 [US4] Test Ctrl+D exits gracefully (press Ctrl+D, verify "Goodbye!" and no traceback)

**User Story 4 Complete** ✅

---

## Phase 7: Edge Cases & Polish

**Purpose**: Validate edge cases, constitutional compliance, and cross-cutting requirements

- [x] T034 [P] Test backward compatibility - command-line mode still works (run "python src/main.py add \"Test\" \"Desc\"")
- [x] T035 [P] Test empty input handling (press Enter multiple times, verify no errors)
- [x] T036 [P] Test error handling doesn't exit session (trigger "todo not found" error, verify session continues)
- [x] T037 [P] Test quotes in quotes (add "Review Bob's PR", verify quote parsing works)
- [x] T038 [P] Test unclosed quotes (add "Title without closing quote, verify error message)
- [x] T039 [P] Test non-integer ID (complete abc, verify error message)
- [x] T040 Verify show_help() function ≤20 lines (count lines excluding docstring)
- [x] T041 Verify _execute_command() function ≤20 lines (count lines excluding docstring)
- [x] T042 Verify parse_and_execute() function ≤20 lines (count lines excluding docstring)
- [x] T043 Verify run_interactive() function ≤20 lines (count lines excluding docstring)
- [x] T044 Verify main() function still ≤20 lines after modifications (count total lines)
- [x] T045 Verify complete type hints on show_help() (return type: None)
- [x] T046 Verify complete type hints on _execute_command() (args, return type)
- [x] T047 Verify complete type hints on parse_and_execute() (args, return type: bool)
- [x] T048 Verify complete type hints on run_interactive() (args, return type: None)
- [x] T049 Verify docstring on show_help() (complete with description)
- [x] T050 Verify docstring on _execute_command() (complete with Args)
- [x] T051 Verify docstring on parse_and_execute() (complete with Args and Returns)
- [x] T052 Verify docstring on run_interactive() (complete with Args)
- [x] T053 Create manual test script test_interactive_mode.py at repository root
- [x] T054 Run all manual test scenarios from test_interactive_mode.py (10+ scenarios)
- [x] T055 Verify command-line mode still works after changes (run with args, verify executes once and exits)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: ✅ Already complete (from Add/List/Update/Delete/Complete features)
- **Foundational (Phase 2)**: Start immediately - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can proceed in parallel once Phase 2 is complete
  - Or sequentially in priority order (US1 → US2 → US3 → US4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Phase 2 (T001-T005) - No dependencies on other stories
- **User Story 2 (P1)**: Depends on Phase 2 (T001-T005) - Works alongside US1 (testing only)
- **User Story 3 (P2)**: Depends on Phase 2 (T002 show_help, T003 _execute_command error handling)
- **User Story 4 (P3)**: Depends on Phase 2 (T004 exit logic, T005 KeyboardInterrupt handling)

### Within Each User Story

- Foundational functions (Phase 2) before any user story work
- US1 implementation before US1 testing
- US2 is testing-only (implementation complete in Phase 2)
- US3 is verification-only (implementation complete in Phase 2)
- US4 is verification-only (implementation complete in Phase 2)
- Manual testing after implementation within each story

### Parallel Opportunities

- **Phase 2**: Tasks T001-T005 are sequential (same file, building on each other)
- **Phase 3 (US1)**: T006-T008 sequential (same function), testing T009-T014 can run together
- **Phase 4 (US2)**: All tests T015-T020 can run in parallel (independent test scenarios)
- **Phase 5 (US3)**: T021-T023 sequential, testing T024-T027 can run together
- **Phase 6 (US4)**: T028-T030 sequential, testing T031-T033 can run together
- **Phase 7**: T034-T039 can run in parallel (independent edge cases), T040-T055 sequential verification

---

## Parallel Example: Foundational Phase

```bash
# Foundational tasks must run sequentially (same file):
Task: "Add imports to src/main.py"
  → Task: "Implement show_help() function"
    → Task: "Implement _execute_command() helper"
      → Task: "Implement parse_and_execute() function"
        → Task: "Implement run_interactive() function"
```

## Parallel Example: User Story 1 Manual Tests

```bash
# Launch all User Story 1 tests together:
Task: "Test welcome message displays on startup"
Task: "Test prompt displays correctly"
Task: "Test data persists across add commands"
Task: "Test data persists across different operations"
Task: "Test exit command terminates with goodbye"
Task: "Test session persistence across 10+ commands"
```

## Parallel Example: User Story 2 Manual Tests

```bash
# Launch all User Story 2 tests together:
Task: "Test add command in interactive mode"
Task: "Test list command in interactive mode"
Task: "Test update command in interactive mode"
Task: "Test delete command in interactive mode"
Task: "Test complete command in interactive mode"
Task: "Test all commands produce identical output"
```

---

## Implementation Strategy

### MVP First (User Stories 1 and 2 Only)

1. Complete Phase 2: Foundational (T001-T005) - ~45 minutes
2. Complete Phase 3: User Story 1 (T006-T014) - ~15 minutes
3. Complete Phase 4: User Story 2 Testing (T015-T020) - ~10 minutes
4. **STOP and VALIDATE**: Test both User Stories independently
5. Deploy/demo if ready - Users can now use interactive mode! 🎯

### Full Feature Delivery

1. Complete Phase 2: Foundational → Foundation ready
2. Complete Phase 3: User Story 1 → Test independently (T009-T014) → Core MVP Ready! 🎯
3. Complete Phase 4: User Story 2 → Test independently (T015-T020) → All 5 commands working interactively
4. Complete Phase 5: User Story 3 → Test independently (T024-T027) → Help and errors polished
5. Complete Phase 6: User Story 4 → Test independently (T031-T033) → Graceful exit complete
6. Complete Phase 7: Edge Cases & Polish → Feature Complete! ✅

### Constitutional Compliance Strategy

After foundational implementation (Phase 2), before user stories:

1. Count lines in show_help() (must be ≤20)
2. Count lines in _execute_command() (must be ≤20)
3. Count lines in parse_and_execute() (must be ≤20)
4. Count lines in run_interactive() (must be ≤20)
5. Count lines in main() (must be ≤20 including new code)
6. Verify type hints on all 4 new functions
7. Verify docstrings on all 4 new functions
8. If any function exceeds 20 lines, refactor before proceeding

---

## Notes

- [P] tasks = different files or independent test scenarios
- [Story] label maps task to specific user story for traceability
- Each user story should be independently testable
- Manual testing aligns with constitutional requirements (no automated test framework for hackathon)
- Foundational phase (T001-T005) implements ALL core logic - user stories are mostly verification
- Commit after each phase completion
- Stop at any checkpoint to validate independently

## Task Count Summary

- **Phase 2 (Foundational)**: 5 tasks (sequential, ~45 minutes)
- **Phase 3 (US1 Implementation)**: 3 tasks implementation + 6 tasks testing
- **Phase 4 (US2 Testing)**: 6 tasks testing (implementation already in Phase 2)
- **Phase 5 (US3 Verification)**: 3 tasks verification + 4 tasks testing
- **Phase 6 (US4 Verification)**: 3 tasks verification + 3 tasks testing
- **Phase 7 (Polish)**: 22 tasks (6 edge cases + 16 compliance checks)
- **Total**: 55 tasks

**Code Estimate**: ~60 lines application code (4 functions + main modification), ~150 lines test code

---

## Detailed Task Descriptions

### Phase 2: Foundational

**T001 - Add imports to src/main.py**
- Add `import shlex` at top of file
- Verify `import sys` already exists (from existing code)
- Add `from argparse import Namespace` (for creating synthetic args)

**T002 - Implement show_help() function in src/main.py**
- Add function at module level (after existing helper functions, before main)
- Function signature: `def show_help() -> None:`
- Print 7 command descriptions (add, list, update, delete, complete, help, exit)
- Include complete docstring
- Line count: 8 lines (under 20-line limit)

**T003 - Implement _execute_command() helper in src/main.py**
- Add function at module level (before parse_and_execute)
- Function signature: `def _execute_command(command: str, parts: list[str], service: TodoService) -> None:`
- Route based on command string (if/elif for each of 7 commands)
- Create appropriate Namespace for each command
- Wrap handler calls in try/except SystemExit
- Include complete docstring with Args
- Line count: 19 lines (under 20-line limit)

**T004 - Implement parse_and_execute() function in src/main.py**
- Add function at module level (before run_interactive)
- Function signature: `def parse_and_execute(user_input: str, service: TodoService) -> bool:`
- Strip and check for empty input (return False if empty)
- Use shlex.split() with ValueError handling for unclosed quotes
- Check for "exit" command (return True)
- Call _execute_command for other commands
- Include complete docstring with Args and Returns
- Line count: 14 lines (under 20-line limit)

**T005 - Implement run_interactive() function in src/main.py**
- Add function at module level (before main)
- Function signature: `def run_interactive(service: TodoService) -> None:`
- Print welcome message and usage hint
- Enter while True loop with input("todo> ")
- Call parse_and_execute, break if returns True
- Wrap in try/except for KeyboardInterrupt and EOFError
- Print "Goodbye!" on exit
- Include complete docstring with Args
- Line count: 11 lines (under 20-line limit)

### Phase 3: User Story 1 Implementation

**T006 - Modify main() to detect interactive mode**
- At start of main(), add: `if len(sys.argv) == 1:`
- This checks if no command-line arguments provided

**T007 - Add interactive mode entry point in main()**
- Inside the if block from T006, add:
  - `service = TodoService()`
  - `run_interactive(service)`

**T008 - Add return after run_interactive**
- After run_interactive call, add: `return`
- Prevents falling through to command-line mode logic

### Phase 3: User Story 1 Manual Testing

**T009 - Test welcome message**
- Run: `PYTHONPATH=. python3 src/main.py`
- Verify output: "Todo CLI - Interactive Mode"
- Verify output: "Type 'help' for available commands or 'exit' to quit"

**T010 - Test prompt displays**
- Continue from T009
- Verify prompt: "todo> "

**T011 - Test data persists across add commands**
- Type: `add "Task 1" "Desc 1"`
- Type: `add "Task 2" "Desc 2"`
- Type: `list`
- Verify both tasks displayed

**T012 - Test data persists across different operations**
- Add 3 todos
- List (verify 3)
- Complete 1 (verify status change message)
- List (verify status indicator changed)
- Delete 2 (verify deletion message)
- List (verify 2 remain)

**T013 - Test exit command**
- Type: `exit`
- Verify output: "Goodbye!"
- Verify process exits cleanly

**T014 - Test session persistence**
- Run interactive mode
- Execute 10+ mixed commands (add/list/update/delete/complete)
- Verify all state changes persist throughout session

### Phase 4: User Story 2 Manual Testing

**T015 - Test add command**
- In interactive mode, type: `add "Title" "Description"`
- Verify output: "Todo #N added successfully"
- Compare to command-line mode output (should match)

**T016 - Test list command**
- Add some todos first
- Type: `list`
- Verify table format with ✓/✗ status indicators
- Compare to command-line mode output

**T017 - Test update command**
- Add a todo first
- Type: `update 1 "New Title" "New Desc"`
- Verify output: "Todo #1 updated successfully"
- Compare to command-line mode output

**T018 - Test delete command**
- Add a todo first
- Type: `delete 1`
- Verify output: "Todo #1 deleted successfully"
- Compare to command-line mode output

**T019 - Test complete command**
- Add a todo first
- Type: `complete 1`
- Verify output: "Todo #1 marked as complete" (context-aware)
- Type: `complete 1` again
- Verify output: "Todo #1 marked as incomplete"
- Compare to command-line mode output

**T020 - Test identical output**
- For each command, compare interactive mode output to command-line mode
- Verify validation messages identical
- Verify success messages identical
- Verify error messages identical

### Phase 5: User Story 3 Implementation/Verification

**T021 - Verify show_help displays all commands**
- Read show_help() function
- Verify it prints all 7 commands: add, list, update, delete, complete, help, exit
- Verify each has brief description

**T022 - Verify invalid command error in _execute_command**
- Read _execute_command() function
- Verify else clause exists for unknown commands
- Verify error message printed

**T023 - Verify error message includes help hint**
- Verify error message format: "Unknown command: {command}. Type 'help' for available commands."

### Phase 5: User Story 3 Manual Testing

**T024 - Test help command**
- Type: `help`
- Verify all 7 commands listed with descriptions

**T025 - Test invalid command**
- Type: `foo`
- Verify error: "Unknown command: foo. Type 'help' for available commands."
- Verify session continues (prompt redisplays)

**T026 - Test command with wrong arguments**
- Type: `add` (missing title and description)
- Verify error message about arguments
- Verify session continues

**T027 - Test empty input**
- Press Enter without typing anything
- Verify prompt redisplays without error message

### Phase 6: User Story 4 Implementation/Verification

**T028 - Verify KeyboardInterrupt handling**
- Read run_interactive() function
- Verify try/except KeyboardInterrupt exists around while loop

**T029 - Verify EOFError handling**
- Read run_interactive() function
- Verify try/except EOFError exists (or combined with KeyboardInterrupt)

**T030 - Verify goodbye on all exit paths**
- Verify exit command prints "Goodbye!"
- Verify KeyboardInterrupt catch prints "\nGoodbye!"
- Verify EOFError catch prints "Goodbye!"

### Phase 6: User Story 4 Manual Testing

**T031 - Test exit command**
- Type: `exit`
- Verify output: "Goodbye!"
- Verify exit code: 0 (check with `echo $?`)

**T032 - Test Ctrl+C**
- Start interactive mode
- Press Ctrl+C
- Verify output: "\nGoodbye!" (newline because Ctrl+C interrupts current line)
- Verify no Python traceback
- Verify clean exit

**T033 - Test Ctrl+D (EOF)**
- Start interactive mode
- Press Ctrl+D
- Verify output: "Goodbye!"
- Verify no Python traceback
- Verify clean exit

### Phase 7: Edge Cases & Polish

**T034 - Test backward compatibility**
- Run: `PYTHONPATH=. python3 src/main.py add "Test" "Desc"`
- Verify executes command once and exits
- Verify output: "Todo #1 added successfully"
- Verify does NOT enter interactive mode

**T035 - Test empty input**
- In interactive mode, press Enter 5 times
- Verify prompt redisplays each time
- Verify no error messages

**T036 - Test error doesn't exit session**
- Type: `delete 99` (non-existent ID)
- Verify error: "Todo #99 not found"
- Verify session continues (prompt redisplays)
- Verify does NOT exit

**T037 - Test quotes in quotes**
- Type: `add "Review Bob's PR" "Check code"`
- Verify todo added successfully
- List and verify title contains apostrophe

**T038 - Test unclosed quotes**
- Type: `add "Title without closing`
- Verify error about unclosed quotes
- Verify session continues

**T039 - Test non-integer ID**
- Type: `complete abc`
- Verify error about invalid ID
- Verify session continues

**T040-T044 - Verify function line counts**
- For each function, count lines excluding docstring
- show_help: target 8 lines
- _execute_command: target 19 lines
- parse_and_execute: target 14 lines
- run_interactive: target 11 lines
- main: verify total ≤20 lines

**T045-T048 - Verify type hints**
- Check each function signature has complete type hints
- Verify parameter types and return types annotated

**T049-T052 - Verify docstrings**
- Check each function has docstring
- Verify Args section for functions with parameters
- Verify Returns section for functions with return value

**T053 - Create test script**
- Create test_interactive_mode.py at repository root
- Include 10+ test scenarios from quickstart.md
- Follow format of existing test scripts (test_complete_feature.py, etc.)

**T054 - Run test script**
- Execute: `PYTHONPATH=. python3 test_interactive_mode.py`
- Verify all scenarios pass

**T055 - Verify command-line mode**
- Test each of 5 commands in command-line mode
- Verify all still work correctly
- Verify backward compatibility maintained
