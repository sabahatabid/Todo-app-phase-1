# Todo Application Constitution

**Version**: 1.0  
**Date Ratified**: 2026-01-21  
**Status**: Approved  

---

## Project Objective

Build a Python command-line Todo application that stores tasks in memory only.

**Method**: Execute a fully spec-driven, agentic development workflow from inception to delivery.

**Outcome**: A reviewable, reproducible repository meeting all functional, engineering, and deliverable requirements.

---

## Development Rules (Agentic Dev Stack—Mandatory)

### Workflow Order
1. **Write Spec** — Define functional requirements, acceptance criteria, architecture
2. **Generate Plan** — Break spec into architectural design and module responsibilities
3. **Break into Tasks** — Create granular, traceable task ledger with acceptance criteria
4. **Implement via Claude Code** — Generate all source code; no manual coding permitted

### Tooling Exclusivity
All implementation must be produced via Claude Code; no manual coding by the user is permitted.

### Spec Primacy
Every change originates from an approved spec; code generation without a corresponding spec delta is prohibited.

### Phase Reviewability
Each phase must be reviewable via specs, plans, and iteration logs stored under `specs/`.

### Traceability
- Link every commit to a spec version and task ID
- Unlinked commits are rejected
- All PHRs (Prompt History Records) stored under `history/prompts/` with feature-specific or general routing

### Iteration Discipline
Revisions require:
1. New spec version
2. Updated plan
3. Regenerated tasks
4. Before re-implementation

---

## Functional Requirements (Binary Compliance)

Each feature must be implemented, callable from the CLI, and covered by spec-referenced test scenarios.

### Add a Task
- **Input**: Task title (string)
- **Output**: New task with auto-generated ID, title, completion status (default: incomplete)
- **CLI Command**: `add <title>`

### Delete a Task
- **Input**: Task ID
- **Output**: Task removed from memory
- **CLI Command**: `delete <id>`

### Update a Task
- **Input**: Task ID, new title
- **Output**: Task title modified
- **CLI Command**: `update <id> <new_title>`

### View All Tasks
- **Output**: Console display of all tasks with IDs and completion status
- **CLI Command**: `list`

### Mark Complete
- **Input**: Task ID
- **Output**: Task completion status set to complete
- **CLI Command**: `complete <id>`

---

## Engineering Standards

### Clean Code
- Readable naming conventions
- Single-responsibility functions
- Minimal side effects
- Explicit error handling

### Project Structure
- Use proper Python layout under `/src`
- Clear separation: Model, Business Logic, CLI Interface
- No code outside `/src`

### Modularity
- Isolate task model, service layer, and CLI commands
- No cross-layer leakage
- Clear dependency graph

### In-Memory Storage
- No databases, files, or external persistence
- Data lives only for the process lifetime
- Idempotent operations where appropriate

### Error Handling
- Graceful CLI messages
- No stack traces exposed to end users in normal operation
- Clear, actionable error messages

### Documentation in Code
- Concise docstrings for all public functions and modules
- Type hints in function signatures
- Avoid redundant comments

---

## Technology Constraints

| Aspect | Requirement |
|--------|-------------|
| **Language** | Python 3.13+ |
| **Environment** | UV for environment management (setup and execution) |
| **Implementation Engine** | Claude Code for all code generation |
| **Specification System** | Spec-Kit Plus for authoring, versioning, and iteration history |

**Deviation is Non-Compliance**: Any deviation (e.g., different Python version, alternative environment tool, or manual edits) constitutes non-compliance.

---

## Deliverables Enforcement

The final GitHub repository must include:

### 1. Constitution File
- **File**: `CONSTITUTION.md` at root
- **Content**: This document

### 2. Specs History
- **Folder**: `specs/` 
- **Contents**: All spec versions and iteration logs (e.g., `specs/v1/`, `specs/v2/`)
- **Files**: `spec.md`, `plan.md`, `tasks.md` in each version folder
- **Change Summaries**: Documented in version folders

### 3. Source Code
- **Folder**: `/src`
- **Contents**: All Python modules
- **Structure**: Clear separation (models, services, cli)
- **Constraint**: No code outside `/src`

### 4. README
- **File**: `README.md` at root
- **Contents**:
  - Setup instructions (UV)
  - Run instructions
  - CLI usage examples mapped to spec scenarios

### 5. Claude Usage Documentation
- **File**: `CLAUDE.md` at root
- **Contents**: 
  - Prompts sent to Claude
  - Code generation runs and iterations
  - Version references
  - Traceability to task IDs

**Enforcement**: Repositories missing any item fail delivery review.

---

## Governance & Review Gates

### Gate A — Spec Approval

**Inputs**:
- Initial spec (Spec-Kit Plus)
- Scope and functional scenarios
- Non-functional constraints

**Checks**:
- ✅ Completeness
- ✅ Testability
- ✅ Alignment with constitution

**Outcome**: Approved spec version (e.g., `specs/v1/spec.md`)

---

### Gate B — Plan Approval

**Inputs**:
- Implementation plan derived from approved spec

**Checks**:
- ✅ Task breakdown
- ✅ Module mapping
- ✅ CLI command list
- ✅ Acceptance criteria per task

**Outcome**: Approved plan (`specs/v1/plan.md`)

---

### Gate C — Task Ledger Approval

**Inputs**:
- Detailed task list with IDs, owners (tool), and acceptance criteria

**Checks**:
- ✅ Traceability to spec sections
- ✅ No orphan tasks
- ✅ Dependencies properly mapped

**Outcome**: Approved tasks (`specs/v1/tasks.md`)

---

### Gate D — Implementation Review

**Inputs**:
- Code generated exclusively via Claude Code
- Commit logs referencing task IDs

**Checks**:
- ✅ Functional parity with spec
- ✅ Engineering standards adherence
- ✅ Technology constraints compliance

**Outcome**: Conditional approval; defects require spec-driven iteration

---

### Gate E — Delivery Review

**Inputs**:
- Final repository structure and documents

**Checks**:
- ✅ Deliverables enforcement
- ✅ Reproducible setup
- ✅ CLI demo scripts aligned to spec scenarios

**Outcome**: Final approval or re-iteration

---

## Governance Rules

### Constitution Primacy
- Constitution supersedes all other practices
- All development must align with constitution
- Amendments require documentation, approval, and migration plan

### Compliance Verification
- All PRs/reviews must verify compliance with constitution
- Complexity must be justified and documented
- Use this constitution and CLAUDE.md for runtime development guidance

### Phase Gate Enforcement
- No phase may proceed without approval of prior phase
- Gate checks are mandatory; all criteria must be satisfied
- Conditional approvals require documented justification

### Spec Versioning
- Each amendment or iteration requires new spec version
- Historical versions retained in `specs/vX/` directories
- Changelog maintained documenting all deltas

---

## Out of Scope (v1)

The following are explicitly out of scope for version 1.0:

- File or database persistence
- Advanced CLI features (tab completion, interactive mode)
- Task metadata (due dates, priorities, tags, descriptions)
- Multi-user support or authentication
- Undo/Redo functionality
- Import/Export in various formats
- Scheduled or recurring tasks
- Task dependencies or relationships
- Cloud synchronization

These features may be considered in future versions with new specs and plans.

---

## Philosophy

### Spec-Driven Development
Specifications are the source of truth. All implementation, testing, and deployment decisions flow from specifications. No code is generated without corresponding spec requirements.

### Agentic Development
Claude Code acts as the implementation agent. Humans provide specifications and decisions; Claude Code executes implementation faithfully according to spec and plan.

### Traceability
Every artifact (code, tests, documentation) is traceable to spec requirements and task IDs. This enables verification, debugging, and audit trails.

### Modularity & Clean Architecture
Clear separation of concerns (Model, Service, CLI) enables independent testing, reusability, and maintainability. Cross-layer leakage is prohibited.

### Radical Simplicity
In-memory storage, no external dependencies, straightforward CLI commands. This simplicity enables focus on clean architecture and spec compliance rather than infrastructure complexity.

---

## Approval & Ratification

**Ratified By**: Project Initiator  
**Ratification Date**: 2026-01-21  
**Version**: 1.0  

This constitution is the foundational governance document for the Todo Application project. All development activities must comply with its principles, requirements, and review gates.

---

## Amendment History

### v1.0 (2026-01-21)
- Initial constitution
- 5 functional requirements defined
- Engineering standards established
- Technology constraints locked
- 5 phase gates defined
- Deliverables enforced
