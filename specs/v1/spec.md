# Todo Application Specification v1

**Version**: 1.0  
**Date**: 2026-01-21  
**Status**: Approved  
**Feature**: todo-app  

---

## 1. Objective

Build a Python command-line Todo application that manages tasks entirely in memory. The application provides a beginner-friendly interface for creating, viewing, updating, deleting, and marking tasks as complete.

### Constraints
- **No persistence layer**: No files, databases, or external storage.
- **Runtime-only data**: All tasks exist only during application execution.
- **Workflow**: Development follows the Agentic Dev Stack: Spec → Plan → Tasks → Implementation via Claude Code.

### Audience
Beginner to intermediate Python users interacting via CLI.

---

## 2. Functional Requirements

### 2.1 Add Task
**Purpose**: Create a new task with an auto-generated ID.

**Input**: Task title (string)

**Output**: 
- New task object with:
  - Unique ID (auto-increment integer, starting at 1)
  - Title (string)
  - Completion status (boolean, default = `False`)
- Success message displayed to user

**CLI Command**: `add <title>`

**Example**:
```
$ todo add "Buy milk"
✓ Task added: [1] Buy milk — Incomplete
```

**Error Cases**:
- Empty title → "Error: Task title cannot be empty."
- Missing argument → "Error: Missing task title. Usage: add <title>"

---

### 2.2 View Tasks
**Purpose**: Display all tasks in a readable format.

**Output**: Console list of all tasks with ID, title, and status.

**Format**: 
```
[ID] Title — Status
```

**Status values**: "Incomplete" or "Complete"

**CLI Command**: `list`

**Example**:
```
$ todo list
[1] Buy milk — Incomplete
[2] Write report — Complete
[3] Call dentist — Incomplete
```

**Edge Case**: If no tasks exist, display: "No tasks yet. Use 'add <title>' to create one."

---

### 2.3 Update Task
**Purpose**: Modify the title of an existing task.

**Input**: 
- Task ID (integer)
- New title (string)

**Output**: Confirmation message with updated task

**CLI Command**: `update <id> <new_title>`

**Example**:
```
$ todo update 1 "Buy milk and eggs"
✓ Task updated: [1] Buy milk and eggs — Incomplete
```

**Error Cases**:
- Task ID not found → "Error: Task ID [id] not found."
- Missing arguments → "Error: Missing arguments. Usage: update <id> <new_title>"
- Invalid ID (non-integer) → "Error: Task ID must be a number."

---

### 2.4 Delete Task
**Purpose**: Remove a task from the application.

**Input**: Task ID (integer)

**Output**: Confirmation message; task removed from memory.

**CLI Command**: `delete <id>`

**Example**:
```
$ todo delete 2
✓ Task deleted: [2] Write report — Complete
```

**Error Cases**:
- Task ID not found → "Error: Task ID [id] not found."
- Missing argument → "Error: Missing task ID. Usage: delete <id>"
- Invalid ID (non-integer) → "Error: Task ID must be a number."

---

### 2.5 Mark Task as Complete
**Purpose**: Set a task's completion status to `True`.

**Input**: Task ID (integer)

**Output**: Confirmation message; task status updated in memory.

**CLI Command**: `complete <id>`

**Example**:
```
$ todo complete 1
✓ Task completed: [1] Buy milk — Complete
```

**Error Cases**:
- Task ID not found → "Error: Task ID [id] not found."
- Missing argument → "Error: Missing task ID. Usage: complete <id>"
- Invalid ID (non-integer) → "Error: Task ID must be a number."
- Already complete → Display status update regardless (idempotent).

---

## 3. Non-Functional Requirements

### 3.1 Data Handling
- **In-memory only**: All tasks stored in a runtime data structure (e.g., list); no persistence beyond process lifetime.
- **Idempotency**: Operations (especially `complete`) do not error on idempotent calls.

### 3.2 Code Quality
- **Style**: Clean, modular, readable Python code following PEP 8.
- **Naming**: Descriptive variable and function names; no cryptic abbreviations.
- **Functions**: Single responsibility; minimal side effects.
- **Documentation**: Concise docstrings for all public functions and module-level documentation.

### 3.3 CLI Usability
- **Error messages**: Clear, actionable; no stack traces exposed to end users.
- **Beginner-friendly**: Commands are intuitive; help messages guide users.
- **Feedback**: All operations provide immediate confirmation or error feedback.

### 3.4 Separation of Concerns
- **Task Model** (`task.py`): Defines the `Task` class with ID, title, and status.
- **Business Logic** (`task_service.py`): Implements add, update, delete, list, and complete operations.
- **CLI Interface** (`main.py`): Parses user input; calls service functions; outputs results.
- **No cross-layer leakage**: UI logic stays in CLI; business logic isolated in service; data structures confined to models.

---

## 4. Architecture & Structure

### 4.1 Project Layout
```
/src
  /models
    task.py
  /services
    task_service.py
  /cli
    main.py
  __init__.py
```

### 4.2 Module Definitions

#### `task.py`
- **Purpose**: Data model for tasks.
- **Class `Task`**:
  - Attributes: `id` (int), `title` (str), `completed` (bool, default False)
  - Methods: `__repr__()` for clean string representation.
  - No business logic in this class.

#### `task_service.py`
- **Purpose**: Core business logic for task operations.
- **Functions**:
  - `add_task(title: str) -> Task`: Create and store a task; return Task object.
  - `list_tasks() -> list[Task]`: Return all tasks.
  - `update_task(task_id: int, new_title: str) -> Task`: Update title; return updated task.
  - `delete_task(task_id: int) -> Task`: Remove task; return deleted task.
  - `complete_task(task_id: int) -> Task`: Set completion status; return updated task.
  - `_get_task_by_id(task_id: int) -> Task | None`: Internal helper; raise error if not found.
  - Global state: Maintain a list of tasks and a counter for auto-incrementing IDs.

#### `main.py`
- **Purpose**: CLI entry point and command dispatcher.
- **Function `main()`**:
  - Accepts command-line arguments (e.g., `sys.argv[1:]`).
  - Parses command and arguments.
  - Calls appropriate service function.
  - Handles errors gracefully; displays user-friendly messages.
  - Outputs results to stdout.
- **Supported Commands**: `add`, `list`, `update`, `delete`, `complete`, `help`.

### 4.3 Data Flow
```
User Input (CLI)
    ↓
main.py (parse command & args)
    ↓
task_service (execute business logic)
    ↓
Task objects (in-memory list)
    ↓
Output to Console
```

---

## 5. Technology Stack & Constraints

| Aspect | Requirement |
|--------|-------------|
| **Language** | Python 3.13+ |
| **Environment** | UV for environment management |
| **Implementation** | Claude Code (all code generated, no manual coding) |
| **Specification** | Spec-Kit Plus for authoring and iteration history |
| **Version Control** | Git; commits must reference spec version and task IDs |

**Compliance**: Any deviation (e.g., Python 3.12, pip instead of UV, manual edits) constitutes non-compliance.

---

## 6. Deliverables

The final GitHub repository **must** contain:

1. **CONSTITUTION.md** — Project constitution and governance rules.
2. **specs/** — History folder with all spec versions and iteration logs.
   - `specs/v1/spec.md` (this file)
   - `specs/v1/plan.md` (implementation plan, generated from this spec)
   - `specs/v1/tasks.md` (task ledger, generated from the plan)
3. **/src** — Python source code implementing the application.
   - `src/models/task.py`
   - `src/services/task_service.py`
   - `src/cli/main.py`
   - `src/__init__.py`
4. **README.md** — Setup and usage instructions.
   - UV environment setup
   - Run commands
   - CLI usage examples mapped to spec scenarios
5. **CLAUDE.md** — Documentation of Claude Code usage.
   - Prompts sent to Claude
   - Code generation runs and iterations
   - Version references

**Governance**: Repositories missing any deliverable fail the delivery review (Gate E).

---

## 7. Testability & Acceptance Criteria

### 7.1 Per-Feature Acceptance Tests

#### Add Task
- **Scenario 1**: Adding a task with a valid title displays confirmation and task appears in list with auto-generated ID.
- **Scenario 2**: Adding a task with an empty title displays an error message; task is not added.
- **Scenario 3**: Adding multiple tasks increments IDs sequentially (1, 2, 3, ...).

#### View Tasks
- **Scenario 1**: `list` displays all tasks with correct IDs, titles, and statuses.
- **Scenario 2**: If no tasks exist, a friendly message is displayed.
- **Scenario 3**: Completed and incomplete tasks are distinguished clearly.

#### Update Task
- **Scenario 1**: Updating a task changes its title; status remains unchanged.
- **Scenario 2**: Updating a non-existent task displays an error message; no task is modified.
- **Scenario 3**: Updated task appears correctly in the list.

#### Delete Task
- **Scenario 1**: Deleting a task removes it from the list.
- **Scenario 2**: Deleting a non-existent task displays an error message; list is unchanged.
- **Scenario 3**: IDs of remaining tasks are not reassigned.

#### Mark Complete
- **Scenario 1**: Completing a task changes its status to "Complete"; title remains unchanged.
- **Scenario 2**: Completing a non-existent task displays an error message.
- **Scenario 3**: Completing an already-complete task does not error (idempotent).

#### Error Handling
- **Scenario 1**: Invalid command displays helpful error message and usage hints.
- **Scenario 2**: Missing required arguments display usage instructions.
- **Scenario 3**: Non-integer IDs display a clear type error message.
- **Scenario 4**: No stack traces are exposed to end users in normal operation.

---

## 8. Iteration & Spec Governance

### 8.1 Versioning
- Each spec revision is stored under `specs/vX/`.
- Version bumps occur when requirements change or clarifications are made.
- Change logs are documented in iteration logs.

### 8.2 Traceability
- **Spec → Plan**: Implementation plan references spec sections by number (e.g., "2.1 Add Task").
- **Plan → Tasks**: Each task ledger entry links to a plan section and includes acceptance criteria from the spec.
- **Tasks → Commits**: Git commits reference task IDs (e.g., "Task #1.2.1: Implement Task model").

### 8.3 Review Gates

#### Gate A: Spec Approval (Current)
- **Input**: This spec document.
- **Checks**:
  - ✅ Completeness: All 5 functional requirements defined.
  - ✅ Testability: Acceptance criteria for each feature.
  - ✅ Alignment: Complies with CONSTITUTION.md.
- **Outcome**: Approved spec v1 (this document).

#### Gate B: Plan Approval (Next)
- **Input**: Implementation plan derived from this spec.
- **Checks**: Task breakdown, module mapping, CLI command list, acceptance criteria per task.
- **Outcome**: Approved plan (`specs/v1/plan.md`).

#### Gate C: Task Ledger Approval
- **Input**: Detailed task list with IDs, acceptance criteria.
- **Checks**: Traceability to spec sections; no orphan tasks.
- **Outcome**: Approved tasks (`specs/v1/tasks.md`).

#### Gate D: Implementation Review
- **Input**: Code generated via Claude Code; commit logs.
- **Checks**: Functional parity with spec, engineering standards adherence, technology constraints.
- **Outcome**: Conditional approval; defects trigger spec-driven iteration.

#### Gate E: Delivery Review
- **Input**: Final repository with all deliverables.
- **Checks**: Completeness, reproducible setup, CLI demo aligned to spec scenarios.
- **Outcome**: Approval or re-iteration.

---

## 9. Out-of-Scope

The following features are **explicitly out of scope** for v1:

- **Persistence**: File storage, databases, or cloud backends.
- **Advanced CLI**: Tab completion, interactive REPL, or rich formatting libraries.
- **Multi-user**: Shared state, authentication, or role-based access.
- **Task metadata**: Due dates, priorities, tags, or descriptions.
- **Undo/Redo**: Rollback of operations.
- **Import/Export**: CSV, JSON, or other data formats.

These features may be considered in future versions.

---

## Approval

**Status**: Pending Gate A approval.

**Approval Date**: (To be filled upon approval)

**Approved By**: (To be filled upon approval)

---

## Changelog

### v1 (2026-01-21)
- Initial specification for todo application.
- Defined 5 core functional requirements.
- Specified architecture and module layout.
- Established acceptance criteria for all features.
- Linked to CONSTITUTION.md governance model.
