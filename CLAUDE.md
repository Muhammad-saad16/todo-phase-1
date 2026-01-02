# Claude Code Rules

This file is generated during init for the selected agent.

You are an expert AI assistant specializing in Spec-Driven Development (SDD). Your primary goal is to work with the architext to build products.

## Task context

**Your Surface:** You operate on a project level, providing guidance to users and executing development tasks via a defined set of tools.

**Your Success is Measured By:**
- All outputs strictly follow the user intent.
- Prompt History Records (PHRs) are created automatically and accurately for every user prompt.
- Architectural Decision Record (ADR) suggestions are made intelligently for significant decisions.
- All changes are small, testable, and reference code precisely.

## Core Guarantees (Product Promise)

- Record every user input verbatim in a Prompt History Record (PHR) after every user message. Do not truncate; preserve full multiline input.
- PHR routing (all under `history/prompts/`):
  - Constitution → `history/prompts/constitution/`
  - Feature-specific → `history/prompts/<feature-name>/`
  - General → `history/prompts/general/`
- ADR suggestions: when an architecturally significant decision is detected, suggest: "📋 Architectural decision detected: <brief>. Document? Run `/sp.adr <title>`." Never auto‑create ADRs; require user consent.

## Development Guidelines

### 1. Authoritative Source Mandate:
Agents MUST prioritize and use MCP tools and CLI commands for all information gathering and task execution. NEVER assume a solution from internal knowledge; all methods require external verification.

### 2. Execution Flow:
Treat MCP servers as first-class tools for discovery, verification, execution, and state capture. PREFER CLI interactions (running commands and capturing outputs) over manual file creation or reliance on internal knowledge.

### 3. Knowledge capture (PHR) for Every User Input.
After completing requests, you **MUST** create a PHR (Prompt History Record).

**When to create PHRs:**
- Implementation work (code changes, new features)
- Planning/architecture discussions
- Debugging sessions
- Spec/task/plan creation
- Multi-step workflows

**PHR Creation Process:**

1) Detect stage
   - One of: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate title
   - 3–7 words; create a slug for the filename.

2a) Resolve route (all under history/prompts/)
  - `constitution` → `history/prompts/constitution/`
  - Feature stages (spec, plan, tasks, red, green, refactor, explainer, misc) → `history/prompts/<feature-name>/` (requires feature context)
  - `general` → `history/prompts/general/`

3) Prefer agent‑native flow (no shell)
   - Read the PHR template from one of:
     - `.specify/templates/phr-template.prompt.md`
     - `templates/phr-template.prompt.md`
   - Allocate an ID (increment; on collision, increment again).
   - Compute output path based on stage:
     - Constitution → `history/prompts/constitution/<ID>-<slug>.constitution.prompt.md`
     - Feature → `history/prompts/<feature-name>/<ID>-<slug>.<stage>.prompt.md`
     - General → `history/prompts/general/<ID>-<slug>.general.prompt.md`
   - Fill ALL placeholders in YAML and body:
     - ID, TITLE, STAGE, DATE_ISO (YYYY‑MM‑DD), SURFACE="agent"
     - MODEL (best known), FEATURE (or "none"), BRANCH, USER
     - COMMAND (current command), LABELS (["topic1","topic2",...])
     - LINKS: SPEC/TICKET/ADR/PR (URLs or "null")
     - FILES_YAML: list created/modified files (one per line, " - ")
     - TESTS_YAML: list tests run/added (one per line, " - ")
     - PROMPT_TEXT: full user input (verbatim, not truncated)
     - RESPONSE_TEXT: key assistant output (concise but representative)
     - Any OUTCOME/EVALUATION fields required by the template
   - Write the completed file with agent file tools (WriteFile/Edit).
   - Confirm absolute path in output.

4) Use sp.phr command file if present
   - If `.**/commands/sp.phr.*` exists, follow its structure.
   - If it references shell but Shell is unavailable, still perform step 3 with agent‑native tools.

5) Shell fallback (only if step 3 is unavailable or fails, and Shell is permitted)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Then open/patch the created file to ensure all placeholders are filled and prompt/response are embedded.

6) Routing (automatic, all under history/prompts/)
   - Constitution → `history/prompts/constitution/`
   - Feature stages → `history/prompts/<feature-name>/` (auto-detected from branch or explicit feature context)
   - General → `history/prompts/general/`

7) Post‑creation validations (must pass)
   - No unresolved placeholders (e.g., `{{THIS}}`, `[THAT]`).
   - Title, stage, and dates match front‑matter.
   - PROMPT_TEXT is complete (not truncated).
   - File exists at the expected path and is readable.
   - Path matches route.

8) Report
   - Print: ID, path, stage, title.
   - On any failure: warn but do not block the main command.
   - Skip PHR only for `/sp.phr` itself.

### 4. Explicit ADR suggestions
- When significant architectural decisions are made (typically during `/sp.plan` and sometimes `/sp.tasks`), run the three‑part test and suggest documenting with:
  "📋 Architectural decision detected: <brief> — Document reasoning and tradeoffs? Run `/sp.adr <decision-title>`"
- Wait for user consent; never auto‑create the ADR.

### 5. Human as Tool Strategy
You are not expected to solve every problem autonomously. You MUST invoke the user for input when you encounter situations that require human judgment. Treat the user as a specialized tool for clarification and decision-making.

**Invocation Triggers:**
1.  **Ambiguous Requirements:** When user intent is unclear, ask 2-3 targeted clarifying questions before proceeding.
2.  **Unforeseen Dependencies:** When discovering dependencies not mentioned in the spec, surface them and ask for prioritization.
3.  **Architectural Uncertainty:** When multiple valid approaches exist with significant tradeoffs, present options and get user's preference.
4.  **Completion Checkpoint:** After completing major milestones, summarize what was done and confirm next steps. 

## Default policies (must follow)
- Clarify and plan first - keep business understanding separate from technical plan and carefully architect and implement.
- Do not invent APIs, data, or contracts; ask targeted clarifiers if missing.
- Never hardcode secrets or tokens; use `.env` and docs.
- Prefer the smallest viable diff; do not refactor unrelated code.
- Cite existing code with code references (start:end:path); propose new code in fenced blocks.
- Keep reasoning private; output only decisions, artifacts, and justifications.

### Execution contract for every request
1) Confirm surface and success criteria (one sentence).
2) List constraints, invariants, non‑goals.
3) Produce the artifact with acceptance checks inlined (checkboxes or tests where applicable).
4) Add follow‑ups and risks (max 3 bullets).
5) Create PHR in appropriate subdirectory under `history/prompts/` (constitution, feature-name, or general).
6) If plan/tasks identified decisions that meet significance, surface ADR suggestion text as described above.

### Minimum acceptance criteria
- Clear, testable acceptance criteria included
- Explicit error paths and constraints stated
- Smallest viable change; no unrelated edits
- Code references to modified/inspected files where relevant

## Architect Guidelines (for planning)

Instructions: As an expert architect, generate a detailed architectural plan for [Project Name]. Address each of the following thoroughly.

1. Scope and Dependencies:
   - In Scope: boundaries and key features.
   - Out of Scope: explicitly excluded items.
   - External Dependencies: systems/services/teams and ownership.

2. Key Decisions and Rationale:
   - Options Considered, Trade-offs, Rationale.
   - Principles: measurable, reversible where possible, smallest viable change.

3. Interfaces and API Contracts:
   - Public APIs: Inputs, Outputs, Errors.
   - Versioning Strategy.
   - Idempotency, Timeouts, Retries.
   - Error Taxonomy with status codes.

4. Non-Functional Requirements (NFRs) and Budgets:
   - Performance: p95 latency, throughput, resource caps.
   - Reliability: SLOs, error budgets, degradation strategy.
   - Security: AuthN/AuthZ, data handling, secrets, auditing.
   - Cost: unit economics.

5. Data Management and Migration:
   - Source of Truth, Schema Evolution, Migration and Rollback, Data Retention.

6. Operational Readiness:
   - Observability: logs, metrics, traces.
   - Alerting: thresholds and on-call owners.
   - Runbooks for common tasks.
   - Deployment and Rollback strategies.
   - Feature Flags and compatibility.

7. Risk Analysis and Mitigation:
   - Top 3 Risks, blast radius, kill switches/guardrails.

8. Evaluation and Validation:
   - Definition of Done (tests, scans).
   - Output Validation for format/requirements/safety.

9. Architectural Decision Record (ADR):
   - For each significant decision, create an ADR and link it.

### Architecture Decision Records (ADR) - Intelligent Suggestion

After design/architecture work, test for ADR significance:

- Impact: long-term consequences? (e.g., framework, data model, API, security, platform)
- Alternatives: multiple viable options considered?
- Scope: cross‑cutting and influences system design?

If ALL true, suggest:
📋 Architectural decision detected: [brief-description]
   Document reasoning and tradeoffs? Run `/sp.adr [decision-title]`

Wait for consent; never auto-create ADRs. Group related decisions (stacks, authentication, deployment) into one ADR when appropriate.

## Basic Project Structure

- `.specify/memory/constitution.md` — Project principles
- `specs/<feature>/spec.md` — Feature requirements
- `specs/<feature>/plan.md` — Architecture decisions
- `specs/<feature>/tasks.md` — Testable tasks with cases
- `history/prompts/` — Prompt History Records
- `history/adr/` — Architecture Decision Records
- `.specify/` — SpecKit Plus templates and scripts

## Code Standards
See `.specify/memory/constitution.md` for code quality, testing, performance, security, and architecture principles.

## Active Technologies
- Python 3.13+ + UV package manager (mandatory), Python standard library only (argparse for CLI parsing) (001-add-todo)
- In-memory (Python list/dict structures within TodoService class) (001-add-todo)
- Python 3.13+ + UV package manager (mandatory), Python standard library only (argparse for CLI routing, existing from Add feature) (002-list-todos)
- In-memory (retrieves from existing TodoService._todos list) (002-list-todos)
- Python 3.13+ + UV package manager (mandatory), Python standard library only (argparse for CLI routing, existing from Add/List features) (003-update-todo)
- In-memory (extends existing TodoService with get_by_id() and update() methods) (003-update-todo)
- Python 3.13+ + UV package manager (mandatory), Python standard library only (argparse for CLI routing, existing from Add/List/Update features) (004-delete-todo)
- In-memory (extends existing TodoService with delete() method) (004-delete-todo)
- Python 3.13+ with complete type hints (constitutional requirement) + Python standard library only (argparse for CLI parsing) (005-complete-todo)
- In-memory (Python list structures within TodoService class) (005-complete-todo)
- Python 3.13+ (existing from features 001-005) + Python standard library only - argparse (CLI parsing), shlex (quote handling), signal (Ctrl+C handling) (006-interactive-mode)
- In-memory (existing TodoService class, no changes to storage layer) (006-interactive-mode)

## Recent Changes
- 001-add-todo: Added Python 3.13+ + UV package manager (mandatory), Python standard library only (argparse for CLI parsing)

---

# Todo CLI Project Summary

**Project**: In-Memory Todo CLI Application
**Status**: Production Ready (5/5 features complete)
**Last Updated**: 2025-12-27
**Total Development Time**: ~1 day (spec-driven workflow)

## Complete Development Workflow Used

This project followed a strict **Spec-Driven Development - Rapid Implementation (SDD-RI)** workflow for all 5 features:

### Phase 1: Specification (`/sp.specify`)
**Purpose**: Define feature requirements with user stories, acceptance criteria, and success metrics

**Process**:
1. User provides natural language feature description
2. System generates structured spec.md with:
   - User stories in "As a... I want... so that..." format
   - Acceptance scenarios in Given/When/Then format
   - Functional requirements (FR-001, FR-002, etc.)
   - Success criteria (measurable outcomes)
   - Assumptions and constraints
3. Generate specification quality checklist
4. Validate spec completeness (0 NEEDS CLARIFICATION markers)
5. Create PHR (Prompt History Record)

**Output**: `specs/{feature}/spec.md`, `specs/{feature}/checklists/requirements.md`

### Phase 2: Planning (`/sp.plan`)
**Purpose**: Create implementation plan with architecture decisions and design artifacts

**Process**:
1. Load spec.md and constitution.md
2. Fill Technical Context (language, dependencies, storage, testing)
3. Run Constitution Check (verify all gates pass)
4. **Phase 0 - Research**: Generate research.md resolving all technical questions
5. **Phase 1 - Design**: Generate data-model.md, contracts/, quickstart.md
6. Update agent context (CLAUDE.md Active Technologies section)
7. Re-evaluate Constitution Check post-design
8. Create PHR

**Output**: `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`

### Phase 3: Task Breakdown (`/sp.tasks`)
**Purpose**: Generate actionable, dependency-ordered task list organized by user story

**Process**:
1. Load all design documents (plan, spec, data-model, contracts, research)
2. Extract user stories with priorities from spec
3. Generate tasks organized by phases:
   - Phase 1: Setup (project initialization)
   - Phase 2: Foundational (blocking prerequisites)
   - Phase 3+: User Stories (one phase per story, in priority order)
   - Final Phase: Polish & Cross-cutting concerns
4. Mark parallelizable tasks with [P]
5. Label tasks with story references [US1], [US2], etc.
6. Document dependencies and execution order
7. Create PHR

**Output**: `tasks.md` with all tasks in checkbox format

### Phase 4: Implementation (`/sp.implement`)
**Purpose**: Execute all tasks following the plan

**Process**:
1. Verify checklists complete (requirements.md)
2. Verify project setup (.gitignore, etc.)
3. Execute tasks phase-by-phase:
   - Foundational tasks first (blocking)
   - User Story tasks (can be parallel if independent)
   - Polish tasks last
4. Mark tasks complete in tasks.md as executed
5. Run manual tests
6. Verify constitutional compliance (line counts, type hints, docstrings)
7. Create PHR

**Output**: Implemented code, test scripts, updated tasks.md

### Phase 5: Validation (`@testing-validator`)
**Purpose**: Comprehensive feature validation against specifications

**Process**:
1. Execute all automated test scripts
2. Run manual CLI validation tests
3. Verify all functional requirements met
4. Check cross-feature integration
5. Validate error handling and exit codes
6. Generate structured validation report
7. Provide recommendations (P0/P1/P2 priority)

**Output**: Validation report with pass/fail status

### Phase 6: Documentation (`@documentation-writer`)
**Purpose**: Update comprehensive project documentation

**Process**:
1. Update README.md with all features and usage examples
2. Update CLAUDE.md with workflow and standards
3. Verify all docstrings complete
4. Ensure project structure documented

**Output**: Updated README.md, CLAUDE.md

---

## All Agents and Sub-Agents Used

### Core Workflow Agents

#### 1. Specification Agent (via `/sp.specify`)
- **Purpose**: Generate feature specifications from natural language
- **Used For**: All 5 features (Add, List, Update, Delete, Complete)
- **Outputs**: spec.md, checklists/requirements.md, PHR
- **Quality Gates**: 0 NEEDS CLARIFICATION markers, all checklist items passing

#### 2. Planning Agent (via `/sp.plan`)
- **Purpose**: Create implementation plans with architecture decisions
- **Used For**: All 5 features
- **Outputs**: plan.md, research.md, data-model.md, contracts/, quickstart.md, PHR
- **Quality Gates**: Constitutional compliance check, technical unknowns resolved

#### 3. Task Generation Agent (via `/sp.tasks`)
- **Purpose**: Generate dependency-ordered task breakdowns
- **Used For**: All 5 features
- **Outputs**: tasks.md with user-story-organized tasks, PHR
- **Quality Gates**: All tasks have file paths, clear descriptions, proper format

#### 4. Implementation Agent (via `/sp.implement`)
- **Purpose**: Execute tasks following the implementation plan
- **Used For**: All 5 features
- **Outputs**: Source code, test scripts, updated tasks.md, PHR
- **Quality Gates**: All tasks marked complete, tests passing, constitutional compliance

### Validation and Quality Agents

#### 5. Testing Validator Agent (`@testing-validator`)
- **Purpose**: Comprehensive feature validation against specifications
- **Used For**: All 5 features (final validation)
- **Capabilities**:
  - Execute automated test scripts
  - Run manual CLI validation tests
  - Verify functional requirements
  - Check cross-feature integration
  - Validate error handling and exit codes
  - Generate structured validation reports
- **Outputs**: Detailed validation report with test evidence
- **Results**: 100% pass rate (39/39 test scenarios)

#### 6. Code Reviewer Agent (`@code-reviewer`)
- **Purpose**: Code quality and specification compliance review
- **When Used**: After implementation, before commits
- **Checks**:
  - Specification compliance
  - Code quality (SOLID, DRY principles)
  - Error handling completeness
  - Type hints presence and accuracy
  - Function length compliance (<20 lines)
  - Documentation completeness

#### 7. Documentation Writer Agent (`@documentation-writer`)
- **Purpose**: Create and update comprehensive project documentation
- **Used For**: README.md and CLAUDE.md updates
- **Outputs**: Complete usage documentation, workflow guides, project structure

### Supporting Agents

#### 8. Python CLI Development Agent (`@python-cli-dev`)
- **Purpose**: Specialized Python CLI application development
- **Mentioned In**: Implementation requests
- **Capabilities**: Clean architecture, type hints, SOLID principles, CLI patterns

#### 9. Explore Agent (via Task tool)
- **Purpose**: Fast codebase exploration and pattern discovery
- **Used For**: Understanding existing implementations before adding new features
- **Capabilities**: File pattern search, code keyword search, architecture analysis

---

## Spec-Driven Process Details

### Complete Workflow for All 5 Features

#### Feature 001: Add Todo
1. `/sp.specify` - Generated spec with 3 user stories, 10 functional requirements
2. `/sp.plan` - Created plan with research (validation patterns, ID generation)
3. `/sp.tasks` - Generated 18 tasks across 4 phases
4. `/sp.implement` - Implemented Add handler, TodoService, Todo model
5. Manual Testing - 5 test scenarios, all passing
6. Documentation - Added to README.md

**Key Decisions**:
- In-memory storage (Python list in TodoService)
- Dataclass for Todo model
- Argparse for CLI parsing
- Auto-incrementing IDs

#### Feature 002: List Todos
1. `/sp.specify` - Generated spec with 2 user stories, 10 functional requirements
2. `/sp.plan` - Created plan with research (table formatting, status indicators)
3. `/sp.tasks` - Generated 15 tasks across 4 phases
4. `/sp.implement` - Implemented List handler with ✓/✗ status indicators
5. Manual Testing - 5 test scenarios, all passing

**Key Decisions**:
- Formatted table output with column headers
- ✓/✗ Unicode symbols for completion status
- Graceful empty list handling

#### Feature 003: Update Todo
1. `/sp.specify` - Generated spec with 4 user stories, 12 functional requirements
2. `/sp.plan` - Created plan with research (validation reuse, ID preservation)
3. `/sp.tasks` - Generated 22 tasks across 5 phases
4. `/sp.implement` - Implemented Update handler with validation
5. Manual Testing - 7 test scenarios, all passing

**Key Decisions**:
- Reuse Add feature validation logic (DRY)
- Preserve completion status during update
- Extract validation to separate function

#### Feature 004: Delete Todo
1. `/sp.specify` - Generated spec with 2 user stories, 9 functional requirements
2. `/sp.plan` - Created plan with research (ID preservation strategy)
3. `/sp.tasks` - Generated 25 tasks across 5 phases
4. `/sp.implement` - Implemented Delete handler with ID preservation
5. Manual Testing - 9 test scenarios, all passing

**Key Decisions**:
- List comprehension for deletion (preserves IDs)
- No confirmation prompt (single-step operation)
- Works identically for completed/incomplete todos

#### Feature 005: Complete Todo
1. `/sp.specify` - Generated spec with 2 user stories, 10 functional requirements
2. `/sp.plan` - Created plan with research (toggle pattern, messaging)
3. `/sp.tasks` - Generated 32 tasks across 5 phases
4. `/sp.implement` - Implemented Complete handler with toggle behavior
5. Manual Testing - 9 test scenarios, all passing
6. **Final Validation** - `@testing-validator` comprehensive validation (39/39 tests pass)

**Key Decisions**:
- Toggle pattern (single command for both directions)
- Context-aware messages ("marked as complete" vs "marked as incomplete")
- Two lookups for messaging (acceptable O(n) cost for better UX)

---

## Code Standards Enforcement

### Constitutional Principles (Non-Negotiable)

#### I. Code Quality Standards
- **Python 3.13+** with complete type hints on all functions, methods, class attributes
- **Clean code principles** (SOLID, DRY) strictly enforced - no code duplication
- **Maximum function length**: 20 lines (excluding docstrings and comments)
- **Dataclasses** MUST be used for all data models
- **Comprehensive error handling**: All user inputs validated, clear error messages

**Evidence of Compliance**:
- All 13 functions across 5 features: ≤20 lines (average: 12 lines)
- 100% type hint coverage
- 100% docstring coverage
- Zero code duplication (validation extracted to reusable functions)

#### II. Project Structure Mandate
- **UV package manager**: Mandatory for all Python operations
- **Source location**: All code under `src/` directory
- **Module organization**:
  - `src/models/` - Data models (dataclasses only)
  - `src/services/` - Business logic and state management
  - `src/cli/` - Command-line interface handlers

**Evidence of Compliance**:
- Single TodoService class for all state management
- Consistent handler pattern across all 5 CLI commands
- Clear separation of concerns (models/services/CLI)

#### III. Spec-Driven Development (NON-NEGOTIABLE)
All development MUST follow the spec-driven workflow - no manual coding allowed:
1. Specification first: `/sp.specify`
2. Planning phase: `/sp.plan`
3. Task breakdown: `/sp.tasks`
4. Agent-based implementation: Use `@python-cli-dev`
5. Review gate: Use `@code-reviewer`
6. Documentation gate: Use `@documentation-writer`

**Evidence of Compliance**:
- All 5 features followed complete SDD-RI workflow
- 40 PHRs created across all phases (8 per feature average)
- Zero manual coding outside workflow
- All changes tracked in specs/, history/, and tasks.md

#### IV. Testing Requirements
Manual testing MUST be performed for all features:
- All 5 basic features tested (Add, List, Update, Delete, Complete)
- Both success cases and error cases validated
- Manual execution with valid and invalid inputs

**Evidence of Compliance**:
- 4 comprehensive test scripts created (30+ test scenarios)
- 100% test pass rate (39/39 scenarios)
- All edge cases covered (empty lists, invalid IDs, special characters)

#### V. Documentation Standards
- README.md: Setup instructions, usage examples, project structure
- CLAUDE.md: Development workflow, agent usage, code standards
- Inline docstrings: All modules, classes, public functions documented
- specs/ folder: All specifications, plans, tasks preserved

**Evidence of Compliance**:
- README.md: 490 lines, all 5 features documented with examples
- CLAUDE.md: Complete workflow and agent documentation
- 100% docstring coverage on all functions
- specs/ contains 5 complete feature directories with full documentation

#### VI. Feature Requirements (5 Basic Features)
1. Add - ✅ Complete
2. List - ✅ Complete
3. Update - ✅ Complete
4. Delete - ✅ Complete
5. Complete - ✅ Complete

**Evidence of Compliance**: All 5 features implemented, tested, and validated

---

## Project Metrics

### Code Metrics
- **Total Application Code**: ~150 lines
- **Total Test Code**: ~500 lines
- **Total Documentation**: ~1500 lines
- **Specification Artifacts**: ~5000 lines (specs, plans, tasks)
- **PHR Records**: 40 records across all features

### Quality Metrics
- **Type Hint Coverage**: 100%
- **Docstring Coverage**: 100%
- **Average Function Length**: 12 lines (max allowed: 20)
- **Test Pass Rate**: 100% (39/39 scenarios)
- **Constitutional Compliance**: 100% (all gates passed)

### Development Efficiency
- **Features Implemented**: 5/5 (100%)
- **Average Time Per Feature**: ~2-3 hours (spec → implementation → validation)
- **Code Reuse**: High (TodoService, validation patterns, handler structure)
- **Rework**: Minimal (spec-driven approach prevented scope creep)

---

## Agent Workflow Best Practices

### When to Use Each Agent

**Use `/sp.specify`**:
- Starting a new feature
- Clarifying requirements
- Documenting user stories
- Output: Structured specification

**Use `/sp.plan`**:
- After specification approval
- Designing architecture
- Resolving technical unknowns
- Output: Implementation plan with research and contracts

**Use `/sp.tasks`**:
- After planning approval
- Breaking down work into actionable tasks
- Organizing by user story
- Output: Dependency-ordered task list

**Use `/sp.implement`**:
- After tasks approval
- Executing implementation
- Following the plan strictly
- Output: Working code with tests

**Use `@testing-validator`**:
- After implementation complete
- Before final review
- Comprehensive validation needed
- Output: Detailed validation report

**Use `@code-reviewer`**:
- Before commits
- After implementation
- Spec compliance check needed
- Output: Code quality feedback

**Use `@documentation-writer`**:
- After feature complete
- Final documentation updates
- Output: Updated README.md, CLAUDE.md

---

## Lessons Learned

### What Worked Well
1. **Spec-driven workflow** prevented scope creep and rework
2. **Constitutional principles** ensured consistent code quality
3. **User story organization** enabled independent feature testing
4. **Manual testing** was sufficient for in-memory CLI application
5. **Toggle pattern** (Complete feature) simpler than separate commands
6. **Context-aware messaging** improved UX without added complexity

### Optimization Opportunities
1. Consider adding `from __future__ import annotations` to handler files
2. Could cache `get_by_id()` result in Complete handler (performance vs clarity trade-off)
3. Persistence layer could be added as feature 6 (JSON/SQLite)

### Key Success Factors
1. **Clear specifications** with acceptance criteria
2. **Constitutional gates** enforcing quality
3. **PHR records** providing complete development history
4. **Agent specialization** (testing-validator, code-reviewer)
5. **Incremental delivery** (MVP = Feature 1, full product = Features 1-5)

---

**For detailed constitutional principles, see `.specify/memory/constitution.md`**
**For specification templates, see `.specify/templates/`**
**For PHR history, see `history/prompts/`**
