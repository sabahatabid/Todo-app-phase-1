# Todo Application Specification v2

**Version**: 2.0  
**Date**: 2026-01-21  
**Status**: Approved  
**Feature**: todo-app  
**Change from v1**: Added persistent file storage to enable task data across multiple CLI invocations

---

## 1. Objective

Build a Python command-line Todo application that manages tasks with **persistent JSON file storage**. Application provides a beginner-friendly interface for creating, viewing, updating, deleting, and marking tasks as complete.

### Constraints
- **Persistent storage**: Tasks stored in `tasks.json` file in project root
- **Single-file persistence**: All tasks in one JSON file
- **In-memory during execution**: Tasks loaded into memory, written back to file on each operation
- **Atomic writes**: Each operation writes complete task list to file
- **Workflow**: Development follows Agentic Dev Stack: Spec → Plan → Tasks → Implementation via Claude Code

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
- Tasks persisted to `tasks.json`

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

**Output**: Console list of all tasks with ID, title, and status (loaded from `tasks.json`).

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

**Output**: Confirmation message with updated task; persisted to `tasks.json`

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
**Purpose**: Remove a task from storage.

**Input**: Task ID (integer)

**Output**: Confirmation message; task removed from `tasks.json`.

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

**Output**: Confirmation message; task status updated and persisted to `tasks.json`.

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
- **Persistent storage**: Tasks stored in `tasks.json` file
- **File format**: JSON array of task objects with `id`, `title`, `completed` fields
- **Load strategy**: Load all tasks from `tasks.json` at start of each operation
- **Save strategy**: Write complete task list to `tasks.json` after each mutation (add, update, delete, complete)
- **Atomicity**: Each write is atomic (complete file rewrite, not partial)
- **Idempotency**: Operations (especially `complete`) do not error on idempotent calls
- **File location**: `tasks.json` in project root directory (`c:\Todo app\tasks.json`)

### 3.2 Code Quality
- **Style**: Clean, modular, readable Python code following PEP 8
- **Naming**: Descriptive variable and function names; no cryptic abbreviations
- **Functions**: Single responsibility; minimal side effects
- **Documentation**: Concise docstrings for all public functions and module-level documentation

### 3.3 CLI Usability
- **Error messages**: Clear, actionable; no stack traces exposed to end users
- **Beginner-friendly**: Commands are intuitive; help messages guide users
- **Feedback**: All operations provide immediate confirmation or error feedback

### 3.4 Separation of Concerns
- **Task Model** (`task.py`): Defines the `Task` class with ID, title, and status
- **Business Logic** (`task_service.py`): Implements CRUD operations; handles file I/O and persistence
- **Storage** (`task_service.py`): Loads/saves tasks to `tasks.json`
- **CLI Interface** (`main.py`): Parses user input; calls service functions; outputs results
- **No cross-layer leakage**: UI logic stays in CLI; business logic isolated in service; file I/O confined to service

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
  __main__.py

/tasks.json (created at runtime if missing)
```

### 4.2 Module Definitions

#### `task.py`
- **Purpose**: Data model for tasks
- **Class `Task`**:
  - Attributes: `id` (int), `title` (str), `completed` (bool, default False)
  - Methods: `__repr__()` for clean string representation
  - Methods: `to_dict()` → converts Task to dict for JSON serialization
  - Methods: `from_dict(data)` → static method to create Task from dict
  - No business logic in this class

#### `task_service.py`
- **Purpose**: Core business logic and persistence
- **Functions**:
  - `_load_tasks() -> list[Task]`: Load tasks from `tasks.json`; return empty list if file doesn't exist
  - `_save_tasks(tasks: list[Task]) -> None`: Write tasks to `tasks.json` (overwrites)
  - `_get_next_id(tasks: list[Task]) -> int`: Calculate next task ID from existing tasks
  - `add_task(title: str) -> Task`: Create and store a task
  - `list_tasks() -> list[Task]`: Return all tasks
  - `update_task(task_id: int, new_title: str) -> Task`: Update title and persist
  - `delete_task(task_id: int) -> Task`: Remove task and persist
  - `complete_task(task_id: int) -> Task`: Set completion status and persist
  - `_get_task_by_id(task_id: int, tasks: list[Task]) -> Task | None`: Internal helper
- **State**: No global state; all data read from/written to `tasks.json`

#### `main.py`
- **Purpose**: CLI entry point and command dispatcher
- **Same structure as v1** but uses updated service functions that handle persistence automatically

---

## 5. Technology Stack & Constraints

| Aspect | Requirement |
|--------|-------------|
| **Language** | Python 3.13+ |
| **Environment** | UV for environment management |
| **Implementation** | Claude Code (all code generated, no manual coding) |
| **Specification** | Spec-Kit Plus for authoring and iteration history |
| **File Format** | JSON for `tasks.json` persistence |

---

## 6. JSON File Format (`tasks.json`)

```json
[
  {
    "id": 1,
    "title": "Buy milk",
    "completed": false
  },
  {
    "id": 2,
    "title": "Write report",
    "completed": true
  }
]
```

**Initial state**: File does not exist; created on first `add` operation
**Structure**: Array of task objects with `id`, `title`, `completed`

---

## 7. Deliverables

The final GitHub repository must contain:

1. **CONSTITUTION.md** — Project constitution and governance rules
2. **specs/** — History folder with all spec versions
   - `specs/v1/spec.md` (original in-memory version)
   - `specs/v2/spec.md` (this file with persistence)
   - `specs/v2/plan.md`
   - `specs/v2/tasks.md`
3. **/src** — Python source code
4. **README.md** — Setup and usage instructions (updated for v2)
5. **CLAUDE.md** — Documentation of Claude Code usage
6. **tasks.json** — Generated at runtime; contains persisted task data

---

## 8. Testability & Acceptance Criteria

### Add Task
- **Scenario 1**: Adding a task persists it to `tasks.json`; task appears in list on next invocation
- **Scenario 2**: Adding multiple tasks increments IDs sequentially
- **Scenario 3**: Empty title displays error; task not added

### List Tasks
- **Scenario 1**: `list` displays all tasks from `tasks.json`
- **Scenario 2**: Tasks persist across multiple CLI invocations
- **Scenario 3**: If no tasks, friendly message displayed

### Update Task
- **Scenario 1**: Updated task persists to `tasks.json`; changes reflected on next invocation
- **Scenario 2**: Updating non-existent task displays error

### Delete Task
- **Scenario 1**: Deleted task removed from `tasks.json`
- **Scenario 2**: Deleting non-existent task displays error

### Mark Complete
- **Scenario 1**: Completed task persisted to `tasks.json`
- **Scenario 2**: Idempotent; completing already-complete task does not error
- **Scenario 3**: Status change persists across invocations

---

## 9. Iteration & Spec Governance

### Versioning
- **v1 (2026-01-21)**: Initial in-memory specification
- **v2 (2026-01-21)**: Persistent JSON file storage added

### Review Gates

#### Gate A: Spec v2 Approval (Current)
- **Input**: This spec document
- **Checks**: Persistence requirement, file format, acceptance criteria
- **Outcome**: Approved spec v2

#### Gate B: Plan v2 Approval (Next)
- **Input**: Updated plan with persistence layer
- **Checks**: JSON I/O functions, persistence strategy

#### Gate C: Task Ledger v2 Approval
- **Input**: Updated task list with persistence tasks

#### Gate D: Implementation Review
- **Input**: Code generated via Claude Code for persistence

#### Gate E: Delivery Review
- **Input**: Final repository with v2 implementation

---

## 10. Out-of-Scope

- Database backends (SQLite, PostgreSQL, etc.)
- Cloud storage or synchronization
- Advanced encryption (stored as plain JSON)
- Task metadata beyond ID, title, completion status
- Version control of task history
- Concurrent access handling
- Task undo/redo

---

## Approval

**Status**: Approved (Gate A)

**Approval Date**: 2026-01-21

---

## Changelog

### v2 (2026-01-21)
- Added persistent JSON file storage (`tasks.json`)
- Tasks now persist across multiple CLI invocations
- Updated module design to include `to_dict()`, `from_dict()` methods in Task model
- Updated service layer to load/save from `tasks.json`
- Removed global state from service layer; all data loaded fresh each invocation
- Enhanced acceptance criteria to test persistence across invocations
- Maintains full backward compatibility with v1 API

### v1 (2026-01-21)
- Initial in-memory specification
