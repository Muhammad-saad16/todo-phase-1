# Feature Specification: Mark Complete Todo

**Feature Branch**: `005-complete-todo`
**Created**: 2025-12-27
**Status**: Draft
**Input**: User description: "Implement Mark Complete feature for in-memory Python CLI application"

## User Scenarios & Testing

### User Story 1 - Toggle Todo Completion Status (Priority: P1)

As a user, I want to toggle a todo's completion status by its ID so that I can mark tasks as done or revert them back to incomplete if needed.

**Why this priority**: This is the core completion functionality - the primary value proposition of the feature. Completing todos is essential for task management and tracking progress.

**Independent Test**: Can be fully tested by adding a todo, marking it complete, verifying status in list, then toggling back to incomplete. Delivers immediate value by allowing users to track task completion.

**Acceptance Scenarios**:

1. **Given** I have an incomplete todo with ID 1, **When** I mark it complete, **Then** the system confirms "Todo #1 marked as complete" and list shows ✓ next to it
2. **Given** I have a complete todo with ID 2, **When** I toggle it incomplete, **Then** the system confirms "Todo #2 marked as incomplete" and list shows ✗ next to it
3. **Given** I have 3 todos with mixed completion status, **When** I toggle todo #2, **Then** only todo #2's status changes and other todos remain unchanged

---

### User Story 2 - Handle Non-Existent Todo (Priority: P1)

As a user, I want to receive clear feedback when attempting to mark a non-existent todo as complete so that I understand why the operation failed.

**Why this priority**: Error handling is critical for user experience. Users need to know when they've made a mistake (wrong ID) vs when the system has failed.

**Independent Test**: Attempt to complete a todo with an ID that doesn't exist (e.g., ID 99 when only IDs 1-3 exist) and verify the system shows "Todo #99 not found" error message.

**Acceptance Scenarios**:

1. **Given** I have todos with IDs 1, 2, 3, **When** I attempt to complete todo #99, **Then** the system displays "Todo #99 not found" and exits with error status
2. **Given** I have an empty todo list, **When** I attempt to complete any todo, **Then** the system displays "Todo #X not found" error
3. **Given** I previously deleted todo #2, **When** I attempt to complete todo #2, **Then** the system displays "Todo #2 not found" error

---

### Edge Cases

- What happens when toggling completion status of a todo that was just added (default incomplete)?
- How does the system display completion status in the list command (visual indicators)?
- What happens if the user provides a non-numeric ID (handled by argument parser)?
- How does completion status affect update and delete operations (should work identically)?
- What happens when repeatedly toggling the same todo between complete and incomplete?

## Requirements

### Functional Requirements

- **FR-001**: System MUST accept a todo ID as a command-line argument for marking complete
- **FR-002**: System MUST locate the todo by its unique ID in the in-memory storage
- **FR-003**: System MUST toggle the todo's completion status (incomplete → complete, complete → incomplete)
- **FR-004**: System MUST display "Todo #X marked as complete" when status changes from incomplete to complete (where X is the todo ID)
- **FR-005**: System MUST display "Todo #X marked as incomplete" when status changes from complete to incomplete
- **FR-006**: System MUST display "Todo #X not found" when the todo ID does not exist
- **FR-007**: System MUST exit with status code 0 on successful toggle
- **FR-008**: System MUST exit with status code 1 when todo is not found
- **FR-009**: System MUST reject non-integer ID values via argument parser with appropriate error message
- **FR-010**: List command MUST display completion status with visual indicators (✓ for complete, ✗ for incomplete)

### Key Entities

- **Todo**: A task item with a unique ID, title, description, and completion status (boolean field). The complete operation toggles the completion status field between true and false.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can toggle any existing todo's completion status using a single command with immediate confirmation
- **SC-002**: 100% of toggle attempts on non-existent IDs result in clear "not found" error messages
- **SC-003**: All todos can be toggled between complete and incomplete states multiple times
- **SC-004**: Users receive immediate feedback (success or error) for every completion attempt
- **SC-005**: Completion operations complete instantly (under 10ms) for lists with fewer than 100 todos
- **SC-006**: List command clearly displays completion status with visual indicators for 100% of todos

## Assumptions

- This feature extends the existing Add, List, Update, and Delete features
- In-memory storage means completion status persists only during application session
- The command interface follows the established pattern: `python src/main.py complete <id>`
- ID validation (integer type) is handled by the argparse framework
- Completion status is a boolean field already present in the Todo model
- No confirmation prompt is required before toggling status (single-step operation)
- The list command must be updated to display completion status with ✓/✗ indicators
- Toggle behavior means the command works the same way for both complete and incomplete todos
- Completion status does not affect update or delete operations (todos can be modified regardless of status)
