# Feature Specification: Interactive Mode

**Feature Branch**: `006-interactive-mode`
**Created**: 2025-12-28
**Status**: Draft
**Input**: User description: "Fix Todo CLI to support Interactive Mode for persistent in-memory storage"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Interactive Session Management (Priority: P1) 🎯 MVP

Users can start an interactive session where todo data persists across multiple commands without restarting the application.

**Why this priority**: Solves the core problem of data loss between commands. This is the MVP - without it, users cannot meaningfully use the todo CLI for managing multiple tasks.

**Independent Test**: Start application without arguments, add 2 todos, list them, complete one, verify both operations persist in the same session and data remains available throughout.

**Acceptance Scenarios**:

1. **Given** application started with no arguments, **When** user sees welcome message and prompt, **Then** interactive session begins with empty todo list
2. **Given** interactive session active, **When** user adds multiple todos, **Then** all todos remain in memory and are visible on subsequent list commands
3. **Given** todos exist in session, **When** user performs update/delete/complete operations, **Then** changes persist within the session
4. **Given** interactive session with data, **When** user types 'exit', **Then** application exits gracefully with goodbye message

---

### User Story 2 - Interactive Command Routing (Priority: P1) 🎯 MVP

Users can execute all existing CLI commands (add, list, update, delete, complete) within the interactive session using simplified syntax.

**Why this priority**: Essential for MVP - users need all core functionality available in interactive mode.

**Independent Test**: In interactive session, execute each command (add, list, update, delete, complete) and verify they work identically to command-line mode but with persistent state.

**Acceptance Scenarios**:

1. **Given** interactive prompt, **When** user types "add 'Title' 'Description'", **Then** todo is added and success message shown
2. **Given** interactive prompt with todos, **When** user types "list", **Then** all current todos are displayed with status indicators
3. **Given** interactive prompt with todos, **When** user types "update 1 'New Title' 'New Desc'", **Then** todo is updated and confirmation shown
4. **Given** interactive prompt with todos, **When** user types "delete 1", **Then** todo is removed and confirmation shown
5. **Given** interactive prompt with todos, **When** user types "complete 1", **Then** completion status toggles with context-aware message

---

### User Story 3 - Help and Error Handling (Priority: P2)

Users receive helpful guidance when they enter invalid commands or need assistance with available operations.

**Why this priority**: Improves user experience but not critical for basic functionality. Can be added after MVP works.

**Independent Test**: Type 'help' to see all commands, type invalid command to see error message with usage hint.

**Acceptance Scenarios**:

1. **Given** interactive prompt, **When** user types "help", **Then** list of available commands with brief descriptions is displayed
2. **Given** interactive prompt, **When** user types invalid command, **Then** error message shows with suggestion to type 'help'
3. **Given** interactive prompt, **When** user types command with wrong arguments, **Then** specific error message explains correct usage

---

### User Story 4 - Graceful Exit and Interruption (Priority: P3)

Users can exit the session cleanly via 'exit' command or Ctrl+C without seeing error messages.

**Why this priority**: Nice-to-have polish. Exit command already works from US1, Ctrl+C handling is enhancement.

**Independent Test**: Exit via 'exit' command (shows goodbye), exit via Ctrl+C (exits cleanly without traceback).

**Acceptance Scenarios**:

1. **Given** interactive session, **When** user types "exit", **Then** goodbye message displays and application exits with code 0
2. **Given** interactive session, **When** user presses Ctrl+C, **Then** application exits gracefully without Python traceback
3. **Given** interactive session, **When** user presses Ctrl+D (EOF), **Then** application exits gracefully

---

### Edge Cases

- What happens when user runs application with command arguments (backward compatibility)? System should execute command once and exit (existing behavior preserved)
- What happens when interactive prompt receives empty input (just Enter)? Display prompt again without error
- What happens when todo command fails in interactive mode (e.g., todo not found)? Show error but remain in interactive session (don't exit)
- What happens when user enters command with quotes in quotes (e.g., "Review Bob's PR")? Parser handles quotes correctly (standard shell-like parsing)
- What happens when session has 100+ todos? List command still works (no pagination needed per constitutional scope of <100 todos)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Application MUST detect when started with no command-line arguments and enter interactive mode
- **FR-002**: Interactive mode MUST display welcome message ("Todo CLI - Interactive Mode") on startup
- **FR-003**: Interactive mode MUST display usage hint ("Type 'help' for available commands or 'exit' to quit") on startup
- **FR-004**: Interactive mode MUST show prompt ("todo> ") before each command
- **FR-005**: Interactive mode MUST create single TodoService instance that persists for entire session
- **FR-006**: Interactive mode MUST support 'add' command with syntax: `add "title" "description"`
- **FR-007**: Interactive mode MUST support 'list' command with syntax: `list`
- **FR-008**: Interactive mode MUST support 'update' command with syntax: `update <id> "title" "description"`
- **FR-009**: Interactive mode MUST support 'delete' command with syntax: `delete <id>`
- **FR-010**: Interactive mode MUST support 'complete' command with syntax: `complete <id>`
- **FR-011**: Interactive mode MUST support 'help' command that displays available commands
- **FR-012**: Interactive mode MUST support 'exit' command that terminates session with goodbye message
- **FR-013**: All todo operations (add/list/update/delete/complete) MUST work identically in interactive mode as in command mode (same validation, same output messages)
- **FR-014**: Interactive mode MUST continue running after successful command execution (not exit)
- **FR-015**: Interactive mode MUST continue running after command errors (show error, remain in session)
- **FR-016**: Interactive mode MUST handle empty input gracefully (show prompt again)
- **FR-017**: Application MUST preserve existing command-line mode (single command execution when arguments provided)
- **FR-018**: Interactive mode MUST handle Ctrl+C gracefully (exit without Python traceback)
- **FR-019**: Interactive mode MUST parse quoted strings correctly (supporting quotes within text)
- **FR-020**: Interactive mode MUST show specific error message for invalid commands with hint to use 'help'

### Key Entities

No new entities required. Feature extends existing entities:

- **TodoService**: Existing in-memory service now persists across interactive session (instead of single command execution)
- **Todo**: Existing dataclass, no changes needed

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add multiple todos in single session and see all of them persist via list command
- **SC-002**: Users can execute at least 10 consecutive commands in interactive mode without application exit or data loss
- **SC-003**: All 5 existing commands (add, list, update, delete, complete) work in interactive mode with identical behavior to command mode
- **SC-004**: Interactive mode supports seamless workflow: add 3 todos → list → complete 1 → list (verify status change) → delete 1 → list (verify count) all in single session
- **SC-005**: Users can exit interactive mode via 'exit' command and via Ctrl+C without seeing error messages
- **SC-006**: Help command displays all 7 available commands (add, list, update, delete, complete, help, exit)
- **SC-007**: Invalid commands show helpful error message directing users to type 'help'
- **SC-008**: Command-line mode continues to work (single command execution when arguments provided)

## Assumptions

- **Input Parsing**: Interactive mode uses simple space-based parsing with quote support (similar to shell behavior). No complex shell features like pipes, redirects, or environment variables needed.
- **Quote Handling**: Standard quote handling supports both single and double quotes for arguments with spaces. Escaped quotes handled via standard Python string escaping.
- **Prompt Display**: Prompt "todo> " appears before each command, no colorization or fancy formatting (plain text REPL).
- **Welcome Message**: Displayed once on startup, not repeated during session.
- **Help Format**: Simple list of commands with one-line descriptions, no detailed usage per command (users can try commands to see errors if syntax wrong).
- **Error Messages**: Reuse existing error messages from command handlers, no new error types needed.
- **Session Termination**: Only 'exit' command and Ctrl+C terminate session. Individual command errors do not exit.
- **Backward Compatibility**: Command-line mode (with arguments) must continue working exactly as before for users/scripts that depend on it.
- **No Persistence**: Interactive mode still uses in-memory storage (no file/database saving). Data lost when session exits.

## Out of Scope

- Command history (up/down arrow to recall previous commands)
- Auto-completion (tab completion of commands)
- Command editing (readline features like Ctrl+A, Ctrl+E)
- Colorized output or rich formatting
- Session save/load functionality
- Configuration files for interactive mode
- Scripting or batch command execution from file
- Multiple concurrent interactive sessions
- Undo/redo functionality
- Command aliases or shortcuts
- Persistence to disk (still in-memory only)
