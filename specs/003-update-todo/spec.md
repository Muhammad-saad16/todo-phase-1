# Feature Specification: Update Todo

**Feature Branch**: `003-update-todo`
**Created**: 2025-12-27
**Status**: Draft
**Input**: User description: "Implement Update Todo feature for in-memory Python CLI application"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Update Todo Title and Description (Priority: P1)

A user wants to modify an existing todo's title and description to correct mistakes or update task details, so they can keep their todo list accurate and current.

**Why this priority**: This is the core update functionality. Users frequently need to correct typos, clarify task details, or update requirements as situations change. Without the ability to update todos, users must delete and recreate them, losing the original ID and any associated state (like completion status).

**Independent Test**: Can be fully tested by adding a todo with specific values, running the update command with new values, and verifying the todo displays the updated information when listed.

**Acceptance Scenarios**:

1. **Given** a todo exists with ID 1, title "Buy groceries", description "Get milk", **When** user executes `python src/main.py update 1 "Buy groceries" "Get milk, bread, and eggs"`, **Then** system updates the todo and displays "Todo #1 updated successfully"
2. **Given** a todo exists with ID 2, **When** user executes update command with new title and description, **Then** subsequent list command shows the updated values
3. **Given** multiple todos exist, **When** user updates todo #2, **Then** todos #1 and #3 remain unchanged

---

### User Story 2 - Handle Empty Title Validation (Priority: P1)

A user attempts to update a todo with an empty title, so the system prevents data corruption and provides clear feedback about the validation error.

**Why this priority**: Data integrity is critical. Empty titles would make todos unusable and impossible to identify in the list. This is a fundamental validation rule that must be enforced to maintain data quality.

**Independent Test**: Can be fully tested by attempting to update a todo with an empty string for the title and verifying the error message is displayed and the original values are preserved.

**Acceptance Scenarios**:

1. **Given** a todo exists with ID 1, **When** user executes `python src/main.py update 1 "" "Valid description"`, **Then** system displays "Title cannot be empty" and preserves original todo values
2. **Given** a todo exists, **When** user provides empty title, **Then** the todo list shows original title and description unchanged

---

### User Story 3 - Handle Empty Description Validation (Priority: P1)

A user attempts to update a todo with an empty description, so the system prevents incomplete task information and provides clear feedback about the validation error.

**Why this priority**: Descriptions provide essential context for tasks. Empty descriptions would result in unclear action items. This validation ensures todos remain actionable and well-defined.

**Independent Test**: Can be fully tested by attempting to update a todo with an empty string for the description and verifying the error message is displayed and the original values are preserved.

**Acceptance Scenarios**:

1. **Given** a todo exists with ID 1, **When** user executes `python src/main.py update 1 "Valid title" ""`, **Then** system displays "Description cannot be empty" and preserves original todo values
2. **Given** a todo exists, **When** user provides empty description, **Then** the todo list shows original title and description unchanged

---

### User Story 4 - Handle Non-Existent Todo ID (Priority: P1)

A user attempts to update a todo that doesn't exist (invalid ID), so the system provides clear feedback that the todo cannot be found rather than failing silently or with a generic error.

**Why this priority**: Error handling for invalid IDs is essential for usability. Users may mistype IDs, reference deleted todos, or try IDs that never existed. Clear error messages prevent confusion and help users correct their mistakes quickly.

**Independent Test**: Can be fully tested by attempting to update a todo with an ID that doesn't exist and verifying the appropriate "not found" error message is displayed.

**Acceptance Scenarios**:

1. **Given** no todo exists with ID 99, **When** user executes `python src/main.py update 99 "New title" "New description"`, **Then** system displays "Todo #99 not found"
2. **Given** todos exist with IDs 1 and 2 only, **When** user attempts to update todo #5, **Then** system displays "Todo #5 not found" and existing todos remain unchanged
3. **Given** the system has no todos, **When** user attempts to update todo #1, **Then** system displays "Todo #1 not found"

---

### Edge Cases

- What happens when a todo title or description contains special characters (quotes, apostrophes, ampersands)? System should handle and display them correctly.
- What happens when a user updates a todo with very long title or description text? System should accept full text without truncation (consistent with Add feature behavior).
- What happens when a user updates a completed todo? System should preserve the completion status and only update title/description.
- What happens when a user provides ID as a non-numeric value? System should handle gracefully with an appropriate error message.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST accept a command in the format `python src/main.py update <id> "<new_title>" "<new_description>"`
- **FR-002**: System MUST find the todo by the provided ID
- **FR-003**: System MUST update both the title and description of the found todo
- **FR-004**: System MUST validate that the new title is not empty
- **FR-005**: System MUST validate that the new description is not empty
- **FR-006**: System MUST display "Title cannot be empty" when title validation fails
- **FR-007**: System MUST display "Description cannot be empty" when description validation fails
- **FR-008**: System MUST display "Todo #X not found" when the provided ID does not exist (where X is the provided ID)
- **FR-009**: System MUST display "Todo #X updated successfully" when update succeeds (where X is the updated todo's ID)
- **FR-010**: System MUST preserve original todo values when validation fails
- **FR-011**: System MUST preserve the todo's completion status when updating title and description
- **FR-012**: System MUST use the same validation logic as the Add feature for title and description

### Key Entities

- **Todo**: Previously defined entity with id, title, description, completed attributes (from Add and List features)
- No new entities introduced in this feature

### Assumptions

- The TodoService from the Add Todo feature is already implemented and stores todos in memory with ID-based lookup capability
- Validation logic for title and description already exists from the Add feature and can be reused
- Update command will be accessed via the same CLI entry point (src/main.py) as Add and List
- The update operation modifies an existing todo in place - it does not create a new todo or change the ID
- Only title and description are updatable - ID and completion status are not modified by this command
- In-memory implementation means updates are only visible during the current application session
- Command-line output goes to standard output

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can update an existing todo's title and description with a single command
- **SC-002**: 100% of validation errors (empty title, empty description, invalid ID) result in clear, specific error messages
- **SC-003**: Original todo values are preserved in 100% of validation failure cases
- **SC-004**: Users receive immediate confirmation after successful update operations
- **SC-005**: Updated todos display new values when viewed in the list command
- **SC-006**: Completion status is preserved across all update operations
