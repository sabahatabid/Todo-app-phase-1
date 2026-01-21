# Implementation Plan v1

**Version**: 1.0  
**Date**: 2026-01-21  
**Status**: Approved  
**Spec Reference**: specs/v1/spec.md  
**Feature**: todo-app  

---

## 1. Overview

This plan translates the specification (specs/v1/spec.md) into a concrete implementation roadmap. It defines module responsibilities, data flow, CLI command mapping, and a prioritized task sequence for Claude Code implementation.

**Approach**: Three-module architecture with clear separation of concerns:
- **Task Model** (`src/models/task.py`) — Data structure
- **Service Layer** (`src/services/task_service.py`) — Business logic
- **CLI Interface** (`src/cli/main.py`) — User interaction

---

## 2. Module Breakdown

### 2.1 Module: Task Model (`src/models/task.py`)

**Purpose**: Define the `Task` data structure representing a single todo item.

**Responsibilities**:
- Store task metadata: `id`, `title`, `completed`.
- Provide a clean string representation for display.

**Public Class**:

```python
class Task:
    """Represents a single todo item."""
    
    def __init__(self, task_id: int, title: str, completed: bool = False):
        """
        Args:
            task_id: Unique integer ID for the task.
            title: Task description (string).
            completed: Boolean flag; defaults to False.
        """
        self.id: int = task_id
        self.title: str = title
        self.completed: bool = completed
    
    def __repr__(self) -> str:
        """Return string representation: [ID] Title — Status"""
        status = "Complete" if self.completed else "Incomplete"
        return f"[{self.id}] {self.title} — {status}"
```

**Constraints**:
- No business logic; data container only.
- No I/O; pure in-memory object.
- Immutable ID and no side effects in methods.

**Acceptance Criteria**:
- ✅ Task object instantiates with ID, title, and optional completed status.
- ✅ `__repr__()` outputs format: `[ID] Title — Status`.
- ✅ Status displays as "Complete" or "Incomplete".

---

### 2.2 Module: Service Layer (`src/services/task_service.py`)

**Purpose**: Implement all business logic for task operations.

**Responsibilities**:
- Manage in-memory task storage (module-level list).
- Implement CRUD operations: Add, List, Update, Delete, Complete.
- Generate auto-incrementing task IDs.
- Validate inputs and raise appropriate errors.

**Global State**:
```python
_tasks: list[Task] = []          # In-memory storage
_next_id: int = 1                # Auto-increment counter
```

**Public Functions**:

#### `add_task(title: str) -> Task`
- **Input**: Task title (string).
- **Logic**:
  1. Validate title is non-empty; raise `ValueError` if empty.
  2. Create Task object with `_next_id`, `title`, `completed=False`.
  3. Append to `_tasks`.
  4. Increment `_next_id`.
  5. Return Task object.
- **Error**: Raises `ValueError("Task title cannot be empty.")`

#### `list_tasks() -> list[Task]`
- **Input**: None.
- **Output**: List of all Task objects (may be empty).
- **Logic**: Return copy of `_tasks` (to prevent external mutation).

#### `update_task(task_id: int, new_title: str) -> Task`
- **Input**: Task ID (int), new title (string).
- **Logic**:
  1. Find task by ID; raise error if not found.
  2. Validate new title is non-empty; raise `ValueError` if empty.
  3. Update task's `title` attribute.
  4. Return updated Task object.
- **Errors**: 
  - `ValueError(f"Task ID {task_id} not found.")`
  - `ValueError("Task title cannot be empty.")`

#### `delete_task(task_id: int) -> Task`
- **Input**: Task ID (int).
- **Logic**:
  1. Find task by ID; raise error if not found.
  2. Remove from `_tasks`.
  3. Return deleted Task object.
- **Error**: `ValueError(f"Task ID {task_id} not found.")`

#### `complete_task(task_id: int) -> Task`
- **Input**: Task ID (int).
- **Logic**:
  1. Find task by ID; raise error if not found.
  2. Set `task.completed = True`.
  3. Return updated Task object.
- **Note**: Idempotent — if already complete, no error raised.
- **Error**: `ValueError(f"Task ID {task_id} not found.")`

#### `_get_task_by_id(task_id: int) -> Task | None`
- **Purpose**: Internal helper function.
- **Input**: Task ID (int).
- **Output**: Task object or `None` if not found.
- **Logic**: Linear search through `_tasks`; return first match or `None`.

**Constraints**:
- No I/O (file, network, or database operations).
- All state is in-memory; no persistence.
- Input validation at service layer; clear error messages.
- No UI logic; only business operations.

**Acceptance Criteria**:
- ✅ `add_task()` creates task with auto-incremented ID and default status `False`.
- ✅ `list_tasks()` returns all tasks without modification.
- ✅ `update_task()` modifies title; status unchanged.
- ✅ `delete_task()` removes task from list.
- ✅ `complete_task()` sets status to `True`; idempotent.
- ✅ All functions validate inputs and raise descriptive errors.

---

### 2.3 Module: CLI Interface (`src/cli/main.py`)

**Purpose**: Parse user commands and delegate to service layer; handle output formatting and error presentation.

**Responsibilities**:
- Parse command-line arguments.
- Map commands to service functions.
- Format and display results to user.
- Catch and display errors gracefully (no stack traces).
- Provide help and usage instructions.

**Command Mapping**:

| Command | Args | Function | Output |
|---------|------|----------|--------|
| `add` | `<title>` | `task_service.add_task(title)` | `✓ Task added: [ID] Title — Incomplete` |
| `list` | None | `task_service.list_tasks()` | Display all tasks; if empty: "No tasks yet. Use 'add <title>' to create one." |
| `update` | `<id> <new_title>` | `task_service.update_task(id, new_title)` | `✓ Task updated: [ID] Title — Status` |
| `delete` | `<id>` | `task_service.delete_task(id)` | `✓ Task deleted: [ID] Title — Status` |
| `complete` | `<id>` | `task_service.complete_task(id)` | `✓ Task completed: [ID] Title — Complete` |
| `help` | None | Display help text | List all commands and usage |

**Main Function**:

```python
def main() -> None:
    """
    Parse command-line arguments and execute the corresponding task operation.
    Entry point for the CLI application.
    """
    import sys
    
    if len(sys.argv) < 2:
        print("Error: No command provided. Use 'help' for usage.")
        return
    
    command = sys.argv[1]
    args = sys.argv[2:]
    
    try:
        if command == "add":
            # Handle: add <title>
            # Validate: require at least 1 arg
            # Call: task_service.add_task()
            # Output: success message
            pass
        elif command == "list":
            # Handle: list (no args)
            # Call: task_service.list_tasks()
            # Output: formatted list or empty message
            pass
        elif command == "update":
            # Handle: update <id> <new_title>
            # Validate: require 2+ args, id is integer
            # Call: task_service.update_task()
            # Output: success message
            pass
        elif command == "delete":
            # Handle: delete <id>
            # Validate: require 1 arg, id is integer
            # Call: task_service.delete_task()
            # Output: success message
            pass
        elif command == "complete":
            # Handle: complete <id>
            # Validate: require 1 arg, id is integer
            # Call: task_service.complete_task()
            # Output: success message
            pass
        elif command == "help":
            # Display help text
            pass
        else:
            print(f"Error: Unknown command '{command}'. Use 'help' for usage.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print("Error: An unexpected error occurred. Please try again.")

if __name__ == "__main__":
    main()
```

**Error Handling Strategy**:
- Catch `ValueError` from service layer; display message to user (no stack trace).
- Catch unexpected exceptions; display generic message (no stack trace).
- Validate argument count before calling service functions.
- Validate ID arguments are integers; display clear error if not.

**Output Format**:
- Success: `✓ Task [action]: [Task.__repr__()]`
- Error: `Error: [message]`
- List: One task per line in `[ID] Title — Status` format.

**Acceptance Criteria**:
- ✅ All 5 commands are recognized and executed.
- ✅ Invalid commands display error message.
- ✅ Missing arguments display usage error.
- ✅ Non-integer IDs display type error.
- ✅ Service errors are caught and displayed without stack traces.
- ✅ `list` displays all tasks or "No tasks yet" message.

---

## 3. Data Flow

```
┌─────────────────────┐
│   User Input (CLI)  │
└──────────┬──────────┘
           │ sys.argv
           ▼
┌──────────────────────────┐
│  main() - CLI Parser     │  src/cli/main.py
│  • Validate args         │
│  • Dispatch command      │
└──────────┬───────────────┘
           │ function call
           ▼
┌────────────────────────────┐
│  task_service functions    │  src/services/task_service.py
│  • add_task()              │
│  • list_tasks()            │
│  • update_task()           │
│  • delete_task()           │
│  • complete_task()         │
└──────────┬─────────────────┘
           │ create/read/update
           ▼
┌────────────────────────┐
│  _tasks: list[Task]    │  src/models/task.py
│  (in-memory storage)   │
└────────────────────────┘
           ▲
           │ return Task objects
           │
           ├────────────────┐
           │                │
    ┌──────┴──────┐   ┌─────┴──────┐
    │   main()    │   │ Console    │
    │  (format)   │   │  Output    │
    └─────────────┘   └────────────┘
```

---

## 4. Implementation Sequence & Dependencies

### Phase 1: Foundation (Task Model)
**Task**: Implement `src/models/task.py`
- Create `Task` class with `__init__()` and `__repr__()`.
- **Dependencies**: None.
- **Testability**: Create Task object; verify ID, title, completed; test `__repr__()` output.

### Phase 2: Business Logic (Service Layer)
**Task**: Implement `src/services/task_service.py`
- Create module-level state (`_tasks`, `_next_id`).
- Implement `add_task()`, `_get_task_by_id()`, `list_tasks()`, `update_task()`, `delete_task()`, `complete_task()`.
- **Dependencies**: Phase 1 (Task model).
- **Testability**: Call each function; verify state changes, error handling, ID auto-increment.

### Phase 3: CLI Interface (User Interaction)
**Task**: Implement `src/cli/main.py`
- Create `main()` function; parse `sys.argv`.
- Map commands to service functions.
- Format and display results.
- Handle errors gracefully.
- **Dependencies**: Phase 1 (Task model), Phase 2 (Service layer).
- **Testability**: Call with various command inputs; verify output, error messages.

### Phase 4: Integration & Testing
**Task**: End-to-end testing via CLI.
- Test all 5 commands with valid and invalid inputs.
- Verify error messages match spec.
- Verify state management (ID persistence, list accuracy).

---

## 5. Acceptance Criteria by Module

### Phase 1: Task Model

- [ ] `Task` class instantiates with `id`, `title`, `completed`.
- [ ] Default `completed` is `False`.
- [ ] `__repr__()` outputs `[ID] Title — Status`.
- [ ] Status displays as "Complete" or "Incomplete".

### Phase 2: Service Layer

- [ ] `add_task()` returns Task with auto-incremented ID.
- [ ] `add_task()` with empty title raises `ValueError`.
- [ ] `list_tasks()` returns list of all tasks or empty list.
- [ ] `update_task()` changes title; status unchanged.
- [ ] `update_task()` with invalid ID raises `ValueError`.
- [ ] `delete_task()` removes task; returns deleted Task.
- [ ] `delete_task()` with invalid ID raises `ValueError`.
- [ ] `complete_task()` sets status to `True`.
- [ ] `complete_task()` is idempotent (no error on already-complete).
- [ ] `complete_task()` with invalid ID raises `ValueError`.

### Phase 3: CLI Interface

- [ ] `add <title>` creates task and displays confirmation.
- [ ] `list` displays all tasks or "No tasks yet" message.
- [ ] `update <id> <new_title>` modifies task and displays confirmation.
- [ ] `delete <id>` removes task and displays confirmation.
- [ ] `complete <id>` completes task and displays confirmation.
- [ ] Invalid command displays error message.
- [ ] Missing arguments display usage error.
- [ ] Non-integer IDs display type error.
- [ ] Service errors are caught and displayed without stack trace.
- [ ] `help` command displays usage information.

---

## 6. Error Handling Strategy

### Service Layer (`task_service.py`)
- **Invalid ID**: Raise `ValueError(f"Task ID {id} not found.")`
- **Empty title**: Raise `ValueError("Task title cannot be empty.")`

### CLI Layer (`main.py`)
- **Catch `ValueError`**: Display message to user.
- **Catch other exceptions**: Display generic "unexpected error" message.
- **Invalid argument count**: Display usage error (before calling service).
- **Non-integer ID**: Validate type; display type error.

### Output Examples

**Success**:
```
$ todo add "Buy milk"
✓ Task added: [1] Buy milk — Incomplete
```

**Error (empty title)**:
```
$ todo add ""
Error: Task title cannot be empty.
```

**Error (invalid ID)**:
```
$ todo update 99 "New title"
Error: Task ID 99 not found.
```

**Error (non-integer ID)**:
```
$ todo delete abc
Error: Task ID must be a number.
```

**Error (missing args)**:
```
$ todo update 1
Error: Missing arguments. Usage: update <id> <new_title>
```

---

## 7. Testing & Validation Strategy

### Unit Testing (Per Module)

#### Task Model Tests
- Test Task object creation with valid data.
- Test default `completed` value is `False`.
- Test `__repr__()` format for incomplete and complete tasks.

#### Service Layer Tests
- **add_task()**: Valid title, empty title, ID increment.
- **list_tasks()**: Empty list, multiple tasks, return value independence.
- **update_task()**: Valid update, invalid ID, empty title.
- **delete_task()**: Valid delete, invalid ID, list after delete.
- **complete_task()**: Valid complete, invalid ID, idempotency, status check.

### Integration Testing (CLI)

**Scenario 1: Add and List**
```
$ todo add "Task 1"
✓ Task added: [1] Task 1 — Incomplete
$ todo list
[1] Task 1 — Incomplete
```

**Scenario 2: Add, Update, List**
```
$ todo add "Old title"
✓ Task added: [1] Old title — Incomplete
$ todo update 1 "New title"
✓ Task updated: [1] New title — Incomplete
$ todo list
[1] New title — Incomplete
```

**Scenario 3: Add, Complete, List**
```
$ todo add "Task"
✓ Task added: [1] Task — Incomplete
$ todo complete 1
✓ Task completed: [1] Task — Complete
$ todo list
[1] Task — Complete
```

**Scenario 4: Add, Delete, List**
```
$ todo add "Task"
✓ Task added: [1] Task — Incomplete
$ todo delete 1
✓ Task deleted: [1] Task — Incomplete
$ todo list
No tasks yet. Use 'add <title>' to create one.
```

**Scenario 5: Error Handling**
```
$ todo add ""
Error: Task title cannot be empty.

$ todo delete 99
Error: Task ID 99 not found.

$ todo complete abc
Error: Task ID must be a number.
```

---

## 8. Module Dependencies & Import Graph

```
src/
├── __init__.py                    # (empty or light)
├── models/
│   ├── __init__.py                # (empty or re-export Task)
│   └── task.py                    # No dependencies
├── services/
│   ├── __init__.py                # (empty or re-export functions)
│   └── task_service.py            # Imports: Task from models
└── cli/
    ├── __init__.py                # (empty)
    └── main.py                    # Imports: task_service functions, Task for type hints
```

---

## 9. Deliverables from This Plan

### Phase 1 Deliverable
- `src/models/task.py` — Task model implementation.
- `src/models/__init__.py` — Module initialization.

### Phase 2 Deliverable
- `src/services/task_service.py` — Service layer implementation.
- `src/services/__init__.py` — Module initialization.

### Phase 3 Deliverable
- `src/cli/main.py` — CLI interface implementation.
- `src/cli/__init__.py` — Module initialization.

### Phase 4 Deliverable
- `src/__init__.py` — Package initialization.

### Supporting Deliverables
- `README.md` — Setup and usage instructions.
- `pyproject.toml` or equivalent — UV configuration.
- `CLAUDE.md` — Documentation of Claude Code runs.

---

## 10. Next Steps

1. **Gate B Approval**: This plan is reviewed and approved by the project lead.
2. **Gate C**: Break this plan into detailed task ledger (`specs/v1/tasks.md`).
3. **Gate D**: Implement via Claude Code in sequence (Phase 1 → 2 → 3 → 4).
4. **Gate E**: Final delivery review with all artifacts.

---

## Approval

**Status**: Pending Gate B approval.

**Approval Date**: (To be filled upon approval)

**Approved By**: (To be filled upon approval)

---

## Changelog

### v1 (2026-01-21)
- Initial implementation plan derived from spec v1.
- Defined 3-module architecture with detailed responsibilities.
- Specified command mapping, error handling, and data flow.
- Outlined 4-phase implementation sequence.
- Included acceptance criteria and integration testing scenarios.
