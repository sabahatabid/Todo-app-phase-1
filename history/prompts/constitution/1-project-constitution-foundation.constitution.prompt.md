---
id: 1
title: Project Constitution Foundation
stage: constitution
date: 2026-01-21
surface: agent
model: Claude Haiku 4.5
feature: none
branch: main
user: project-initiator
command: /sp.constitution
labels: ["governance", "project-scope", "development-rules", "deliverables"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - CONSTITUTION.md
tests: []
---

## Prompt

/sp.constitution Project objective
Goal: Build a Python command‑line Todo application that stores tasks in memory only.

Method: Execute a fully spec‑driven, agentic development workflow from inception to delivery.

Outcome: A reviewable, reproducible repository meeting all functional, engineering, and deliverable requirements.

Development rules (agentic dev stack—mandatory)
Workflow order: Write Spec → Generate Plan → Break into Tasks → Implement via Claude Code.

Tooling exclusivity: All implementation must be produced via Claude Code; no manual coding by the user is permitted.

Spec primacy: Every change originates from an approved spec; code generation without a corresponding spec delta is prohibited.

Phase reviewability: Each phase must be reviewable via specs, plans, and iteration logs stored under specs/.

Traceability: Link every commit to a spec version and task ID; unlinked commits are rejected.

Iteration discipline: Revisions require a new spec version, updated plan, and regenerated tasks before re‑implementation.

Functional requirements (must enforce)
Add a task: Create a todo item with ID, title, and completion status (default: incomplete).

Delete a task: Remove a todo item by ID.

Update a task: Modify the title of a todo item by ID.

View all tasks: Display all tasks with IDs and completion status in the console.

Mark complete: Set a todo item's completion status to complete by ID.

Compliance is binary—each feature must be implemented, callable from the CLI, and covered by spec‑referenced test scenarios.

Engineering standards
Clean code: Readable naming, single‑responsibility functions, minimal side effects, and explicit errors.

Project structure: Use a proper Python layout under /src with clear separation of model, business logic, and CLI interface.

Modularity: Isolate task model, service layer, and CLI commands; no cross‑layer leakage.

In‑memory storage: No databases, files, or external persistence; data lives only for the process lifetime.

Error handling: Graceful CLI messages; no stack traces exposed to end users in normal operation.

Documentation in code: Concise docstrings for public functions and modules; avoid redundant comments.

Technology constraints
Language: Python 3.13+.

Environment: UV for environment management (setup and execution).

Implementation engine: Claude Code for all code generation.

Specification system: Spec‑Kit Plus for authoring, versioning, and iteration history.

Any deviation (e.g., different Python version, alternative environment tool, or manual edits) constitutes non‑compliance.

Deliverables enforcement
The final GitHub repository must include:

Constitution file: CONSTITUTION.md at the root—this document.

Specs history: specs/ folder containing all spec versions and iteration logs (e.g., specs/v1/, specs/v2/), with change summaries.

Source code: /src folder containing all Python modules; no code outside /src.

README: README.md with setup (UV), run instructions, and CLI usage examples mapped to spec scenarios.

Claude usage: CLAUDE.md detailing prompts, runs, and how Claude Code generated artifacts, including version references.

Repositories missing any item fail delivery review.

Governance and review gates
Phase gates
Gate A — Spec approval:

Inputs: Initial spec (Spec‑Kit Plus), scope, functional scenarios, non‑functional constraints.

Checks: Completeness, testability, alignment with this constitution.

Outcome: Approved spec version (e.g., specs/v1/spec.md).

Gate B — Plan approval:

Inputs: Implementation plan derived from the approved spec.

Checks: Task breakdown, module mapping, CLI command list, acceptance criteria per task.

Outcome: Approved plan (specs/v1/plan.md).

Gate C — Task ledger approval:

Inputs: Task list with IDs, owners (tool), and acceptance criteria.

Checks: Traceability to spec sections; no orphan tasks.

Outcome: Approved tasks (specs/v1/tasks.md).

Gate D — Implementation review:

Inputs: Code generated exclusively via Claude Code, commit logs referencing task IDs.

Checks: Functional parity with spec, engineering standards, technology constraints.

Outcome: Conditional approval; defects require spec‑driven iteration.

Gate E — Delivery review:

Inputs: Final repository structure and documents.

Checks: Deliverables enforcement, reproducible setup, CLI demo scripts aligned to spec scenarios.

## Response snapshot

Constitution recorded as PHR. Establishes:
- Spec-driven, agentic development workflow (Spec → Plan → Tasks → Claude Code implementation)
- 5 functional requirements: Add, Delete, Update, View, Mark Complete
- Engineering standards: Clean code, modularity, in-memory storage, error handling
- Technology stack: Python 3.13+, UV, Claude Code, Spec-Kit Plus
- Deliverables: CONSTITUTION.md, specs/, /src, README.md, CLAUDE.md
- 5 phase gates for governance: Spec → Plan → Tasks → Implementation → Delivery

## Outcome

- ✅ Impact: Constitutional foundation established; ready for Phase A (Spec approval)
- 🧪 Tests: Constitution document serves as testability constraint; all features must map to scenarios
- 📁 Files: PHR recorded at `history/prompts/constitution/1-project-constitution-foundation.constitution.prompt.md`
- 🔁 Next prompts: `/sp.spec v1` to initiate spec-driven workflow
- 🧠 Reflection: Constitution enforces strict governance; all downstream work must reference this document and flow through phase gates

## Evaluation notes (flywheel)

- Failure modes observed: None; constitution is foundational input
- Graders run and results (PASS/FAIL): PASS — Constitution content complete and compliant with Spec-Kit Plus standards
- Prompt variant (if applicable): null
- Next experiment: Execute `/sp.spec v1` to author the initial feature specification

