---
id: 0001
title: Interactive Mode specification
stage: spec
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: 006-interactive-mode
branch: 006-interactive-mode
user: claude-code
command: /sp.specify
labels: ["specification", "interactive-mode", "repl", "session-persistence"]
links:
  spec: /mnt/d/todo-hackathon/specs/006-interactive-mode/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/006-interactive-mode/spec.md
  - specs/006-interactive-mode/checklists/requirements.md
tests:
  - Specification quality checklist: 16/16 items PASS
---

## Prompt

Enhance Todo CLI to support Interactive Mode for persistent in-memory storage.

**Problem:**
The current implementation loses data between command executions because each command runs in a separate Python process. In-memory storage doesn't persist across processes.

**Solution:**
Build Interactive Mode where the TodoService instance persists throughout the session.

**Specifications:**

1. **Interactive Mode (Primary)**:
   - CLI syntax: python src/main.py (no arguments)
   - Launches interactive REPL with prompt: "todo> "
   - Single TodoService instance shared across all commands in session
   - Commands available:
     * add <title> <description>
     * list
     * update <id> <title> <description>
     * delete <id>
     * complete <id>
     * help (show available commands)
     * exit (quit application)
   - Data persists within the session
   - Friendly prompts and error messages

2. **Command Mode (Secondary - Optional)**:
   - Single command execution: python src/main.py add "Title" "Desc"
   - Executes once and exits
   - Works but doesn't persist data (acceptable for single operations)

3. **User Experience**:
   - Welcome message on startup
   - Clear prompt "todo> "
   - Helpful error messages with usage hints
   - Graceful exit with goodbye message
   - Handle Ctrl+C gracefully

**Code Organization:**

Update src/main.py:
- Check if sys.argv has arguments (command mode) vs no arguments (interactive mode)
- In interactive mode: create TodoService once, use input() loop
- Parse user input and route to appropriate command functions
- Handle invalid input gracefully
- Commands take service instance as first parameter

Example Interactive Session:
$ uv run python src/main.py
Todo CLI - Interactive Mode
Type 'help' for available commands or 'exit' to quit
todo> add "Buy groceries" "Milk, bread, eggs"
Todo #1 added successfully
todo> add "Complete project" "Finish CLI"
Todo #2 added successfully
todo> list
ID | Title           | Description        | Status
1  | Buy groceries   | Milk, bread, eggs  | ✗
2  | Complete project| Finish CLI         | ✗
todo> complete 1
Todo #1 marked as complete
todo> list
ID | Title           | Description        | Status
1  | Buy groceries   | Milk, bread, eggs  | ✓
2  | Complete project| Finish CLI         | ✗
todo> exit
Goodbye!

**Success Conditions:**
- Interactive mode starts with no arguments
- Single TodoService instance persists in session
- All 5 commands work in interactive mode
- Data persists within session
- Clean exit with 'exit' command
- Helpful error messages for invalid input
- 'help' command shows usage

**Implementation agent: @python-cli-builder**

## Response snapshot

Successfully created comprehensive specification for Interactive Mode feature following SDD-RI workflow.

**Specification Structure:**
- **4 User Stories** prioritized (2 P1 MVP, 1 P2, 1 P3):
  - US1: Interactive Session Management (P1) - Core persistence across commands
  - US2: Interactive Command Routing (P1) - All 5 commands working in interactive mode
  - US3: Help and Error Handling (P2) - UX improvements
  - US4: Graceful Exit and Interruption (P3) - Polish features
- **20 Functional Requirements** (FR-001 through FR-020) covering mode detection, commands, error handling, backward compatibility
- **8 Success Criteria** (SC-001 through SC-008) all measurable and technology-agnostic
- **16 Acceptance Scenarios** in Given/When/Then format across all user stories
- **5 Edge Cases** identified (backward compatibility, empty input, errors, quote parsing, scale)
- **9 Assumptions** documented (parsing, quotes, prompt, help format, errors, termination, compatibility, persistence)
- **11 Out of Scope** items explicitly excluded (command history, auto-completion, colorization, persistence to disk, etc.)

**Quality Validation:**
Created specification quality checklist with 16 validation items across 3 categories:
- Content Quality: 4/4 passing (no implementation details, user-focused, stakeholder-friendly, all sections complete)
- Requirement Completeness: 8/8 passing (no clarifications needed, testable requirements, measurable criteria, defined scenarios, identified edge cases, bounded scope, documented assumptions)
- Feature Readiness: 4/4 passing (clear acceptance criteria, primary flows covered, measurable outcomes, no implementation leakage)

**Zero [NEEDS CLARIFICATION] markers** - all decisions made with reasonable defaults documented in Assumptions section. Examples:
- Input parsing: Simple space-based with quote support (standard shell-like)
- Quote handling: Both single and double quotes supported
- Help format: Simple list with one-line descriptions
- Session termination: Only 'exit' and Ctrl+C (not individual errors)
- Backward compatibility: Command-line mode preserved exactly

## Outcome

- ✅ Impact: Complete, ready-for-planning specification created for Interactive Mode. Solves core problem of data loss between commands by introducing persistent REPL session. 4 user stories with clear prioritization enable incremental delivery (MVP with US1+US2).
- 🧪 Tests: Specification quality checklist 16/16 PASS. Zero blocking issues. All requirements testable and unambiguous.
- 📁 Files: Created spec.md (155 lines) and checklists/requirements.md (comprehensive validation). Branch 006-interactive-mode created and checked out.
- 🔁 Next prompts: Ready for `/sp.plan` (no clarifications needed). Consider `/sp.clarify` if user wants to explore alternatives for quote parsing or help format, but current defaults are reasonable.
- 🧠 Reflection: Specification achieves excellent balance between completeness and simplicity. Interactive mode is natural solution to in-memory persistence problem. Clear MVP definition (US1+US2) enables focused implementation. Out of Scope section important to prevent scope creep (no readline features, no persistence to disk).

## Evaluation notes (flywheel)

- Failure modes observed: None. Specification generation smooth with no clarifications needed.
- Graders run and results (PASS/FAIL): Specification quality checklist PASS (16/16 items). Content quality PASS (4/4), Requirement completeness PASS (8/8), Feature readiness PASS (4/4).
- Prompt variant (if applicable): Standard /sp.specify workflow with comprehensive user description
- Next experiment (smallest change to try): Consider alternative for US3 priority - could argue help/errors should be P1 for better first-time user experience, but current P2 is acceptable for MVP-first approach.
