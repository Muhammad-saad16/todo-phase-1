---
id: 0002
title: Interactive Mode planning
stage: plan
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: 006-interactive-mode
branch: 006-interactive-mode
user: claude-code
command: /sp.plan
labels: ["planning", "interactive-mode", "repl", "architecture", "design"]
links:
  spec: /mnt/d/todo-hackathon/specs/006-interactive-mode/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/006-interactive-mode/plan.md
  - specs/006-interactive-mode/research.md
  - specs/006-interactive-mode/data-model.md
  - specs/006-interactive-mode/contracts/interactive-contract.md
  - specs/006-interactive-mode/quickstart.md
  - CLAUDE.md
tests:
  - Constitutional compliance check: PASS (all gates satisfied)
---

## Prompt

The user ran the /sp.plan command for the Interactive Mode feature (006-interactive-mode).

Planning process to produce implementation plan and design documents based on the specification.

## Response snapshot

Successfully completed implementation planning for Interactive Mode feature following SDD-RI workflow.

**Phase 0 - Research (8 Questions Resolved)**:
1. **Mode detection**: Check `len(sys.argv) == 1` for interactive vs command mode
2. **Input parsing**: Use `shlex.split()` for shell-like quote handling
3. **Handler reuse**: Create synthetic `Namespace` objects, call existing handlers unchanged
4. **Error handling**: Catch `SystemExit` to prevent session termination on handler errors
5. **Ctrl+C handling**: Catch `KeyboardInterrupt` around input() loop
6. **Code organization**: 4 functions (show_help, _execute_command, parse_and_execute, run_interactive)
7. **Empty input**: Silent continue (redisplay prompt)
8. **Help display**: 7 commands with one-line descriptions

**Phase 1 - Design**:
- **Data Model**: Zero new entities (reuses existing Todo/TodoService), lifecycle change only (instance persists across commands)
- **Contracts**: 4 functions defined with complete signatures, input/output contracts, error handling
  - `show_help() -> None` (8 lines)
  - `_execute_command(command, parts, service) -> None` (19 lines)
  - `parse_and_execute(user_input, service) -> bool` (14 lines)
  - `run_interactive(service) -> None` (11 lines)
- **Quickstart**: 60-minute implementation guide with step-by-step instructions, code examples, test script template

**Technical Context**:
- Language: Python 3.13+ (existing)
- Dependencies: stdlib only (shlex, signal for Ctrl+C)
- Storage: In-memory (no changes)
- Testing: Manual testing (constitutional requirement)
- Project Type: Single project (src/ at root)
- Performance: <100ms per command, supports 100+ todos
- Constraints: 20-line function limit, stdlib only, backward compatibility

**Constitutional Compliance**:
- ✅ All 6 principles satisfied (Quality Standards, Project Structure, Spec-Driven Dev, Testing, Documentation, Feature Requirements)
- ✅ All functions under 20 lines (8, 19, 14, 11 lines)
- ✅ Complete type hints on all functions
- ✅ Complete docstrings with Args/Returns
- ✅ DRY: Zero modifications to existing handlers
- ✅ No new data models (uses existing Todo/TodoService)

**Agent Context Updated**:
- Added Python stdlib dependencies (shlex, signal) to CLAUDE.md
- Updated with Interactive Mode feature (006)

## Outcome

- ✅ Impact: Complete implementation plan ready for Interactive Mode. Solves data persistence problem with minimal code change (4 functions in src/main.py). Design achieves maximum code reuse (existing handlers unchanged) and constitutional compliance (all functions under 20 lines).
- 🧪 Tests: Constitutional compliance PASS (all 6 principles satisfied). Design validated against 20-line limit (longest function 19 lines). Manual test strategy defined (10+ scenarios).
- 📁 Files: Created plan.md, research.md, data-model.md, contracts/interactive-contract.md, quickstart.md. Updated CLAUDE.md with agent context.
- 🔁 Next prompts: Ready for `/sp.tasks` to generate task breakdown. Implementation requires @python-cli-builder agent (60-minute estimate).
- 🧠 Reflection: Planning phase revealed elegant solution - 4 stateless functions orchestrate existing handlers via synthetic Namespace objects. shlex.split() handles quote parsing (stdlib), SystemExit catching prevents session termination on errors. Design minimizes complexity while meeting all 20 functional requirements.

## Evaluation notes (flywheel)

- Failure modes observed: None. Research resolved all technical questions with stdlib-only solutions. Initial parse_and_execute design exceeded 20 lines - refactored into _execute_command helper to satisfy constitutional limit.
- Graders run and results (PASS/FAIL): Constitutional compliance PASS (all 6 principles), Line count validation PASS (all functions ≤20 lines), Type hint coverage PASS (complete on all functions), DRY principle PASS (zero handler modifications), Function count check PASS (4 new functions, minimal surface area).
- Prompt variant (if applicable): Standard /sp.plan workflow
- Next experiment (smallest change to try): Consider alternative Ctrl+C handling with signal.signal() instead of KeyboardInterrupt catch - rejected as more complex and less cross-platform, but could revisit if issues arise on Windows.
