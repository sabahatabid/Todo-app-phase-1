# Task Ledger v1

**Version**: 1.0  
**Date**: 2026-01-21  
**Status**: Approved  
**Plan Reference**: specs/v1/plan.md  
**Spec Reference**: specs/v1/spec.md  
**Feature**: todo-app  

---

## Overview

This task ledger breaks down the implementation plan into granular, actionable tasks. Each task is:
- **Traceable**: Links back to spec sections and plan phases.
- **Testable**: Includes specific acceptance criteria.
- **Isolated**: Minimal dependencies; can be reviewed independently.
- **Owned**: Assigned to Claude Code as the implementation tool.

---

## Phase 1: Task Model Foundation

### Task 1.1 — Create Task Model File Structure

**ID**: 1.1  
**Title**: Initialize task.py with class skeleton  
**Module**: `src/models/task.py`  
**Phase**: 1 (Foundation)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §4.2 (Task Model)  
**Plan Ref**: Plan v1, §2.1 (Task Model)  

**Description**:
Create the base file structure for the Task data model. Define the `Task` class with constructor and docstrings.

**Acceptance Criteria**:
- [ ] File `src/models/task.py` exists.
- [ ] `Task` class defined with docstring.
- [ ] Constructor accepts `task_id: int`, `title: str`, and optional `completed: bool = False`.
- [ ] All parameters stored as instance attributes: `self.id`, `self.title`, `self.completed`.
- [ ] Attributes are properly typed (type hints in docstring and/or annotations).

**Dependencies**: None

---

### Task 1.2 — Implement Task.__repr__() Method

**ID**: 1.2  
**Title**: Implement Task string representation  
**Module**: `src/models/task.py`  
**Phase**: 1 (Foundation)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.2 (View Tasks Format) and §4.2  
**Plan Ref**: Plan v1, §2.1 (Task Model)  

**Description**:
Implement the `__repr__()` method to return a human-readable string in the format: `[ID] Title — Status`.

**Acceptance Criteria**:
- [ ] `__repr__()` method returns string format `[ID] Title — Status`.
- [ ] Status displays as "Complete" if `completed=True`, else "Incomplete".
- [ ] Example output: `[1] Buy milk — Incomplete` or `[2] Write report — Complete`.
- [ ] Works correctly for all valid Task objects.

**Dependencies**: Task 1.1

---

### Task 1.3 — Create models Package Initialization

**ID**: 1.3  
**Title**: Set up src/models/__init__.py  
**Module**: `src/models/__init__.py`  
**Phase**: 1 (Foundation)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §4 (Architecture)  
**Plan Ref**: Plan v1, §9 (Module Dependencies)  

**Description**:
Create the `__init__.py` file for the models package. Optionally re-export the `Task` class for convenience.

**Acceptance Criteria**:
- [ ] File `src/models/__init__.py` exists.
- [ ] Can import `Task` from `src.models`.
- [ ] Example: `from src.models import Task` works without error.

**Dependencies**: Task 1.1

---

## Phase 2: Service Layer (Business Logic)

### Task 2.1 — Initialize task_service.py with Module State

**ID**: 2.1  
**Title**: Set up service layer state and imports  
**Module**: `src/services/task_service.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §3.4 (Separation of Concerns)  
**Plan Ref**: Plan v1, §2.2 (Service Layer)  

**Description**:
Create the service layer file with module-level state (`_tasks` list and `_next_id` counter). Import the `Task` class.

**Acceptance Criteria**:
- [ ] File `src/services/task_service.py` exists.
- [ ] `_tasks: list[Task] = []` initialized at module level.
- [ ] `_next_id: int = 1` initialized at module level.
- [ ] `Task` class imported from `src.models`.
- [ ] Module has docstring explaining its purpose.

**Dependencies**: Task 1.1

---

### Task 2.2 — Implement add_task() Function

**ID**: 2.2  
**Title**: Implement add_task(title: str) -> Task  
**Module**: `src/services/task_service.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.1 (Add Task)  
**Plan Ref**: Plan v1, §2.2 (add_task function)  

**Description**:
Implement the `add_task()` function to create a new task with auto-generated ID.

**Acceptance Criteria**:
- [ ] Function signature: `add_task(title: str) -> Task`.
- [ ] Validates title is non-empty; raises `ValueError("Task title cannot be empty.")` if empty.
- [ ] Creates Task object with `_next_id`, provided title, `completed=False`.
- [ ] Appends Task to `_tasks` list.
- [ ] Increments `_next_id` before returning.
- [ ] Returns the created Task object.
- [ ] Function has docstring with Args, Returns, Raises.

**Dependencies**: Task 2.1

---

### Task 2.3 — Implement _get_task_by_id() Helper

**ID**: 2.3  
**Title**: Implement _get_task_by_id(task_id: int) internal helper  
**Module**: `src/services/task_service.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §3.4 (Separation of Concerns)  
**Plan Ref**: Plan v1, §2.2 (_get_task_by_id helper)  

**Description**:
Implement the internal helper function to find a task by ID. Used by update, delete, and complete operations.

**Acceptance Criteria**:
- [ ] Function signature: `_get_task_by_id(task_id: int) -> Task | None`.
- [ ] Searches `_tasks` for task with matching ID.
- [ ] Returns Task object if found; returns `None` if not found.
- [ ] Uses linear search (acceptable for in-memory list).
- [ ] Function is private (underscore prefix).
- [ ] Has docstring.

**Dependencies**: Task 2.1

---

### Task 2.4 — Implement list_tasks() Function

**ID**: 2.4  
**Title**: Implement list_tasks() -> list[Task]  
**Module**: `src/services/task_service.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.2 (View Tasks)  
**Plan Ref**: Plan v1, §2.2 (list_tasks function)  

**Description**:
Implement the function to return all tasks.

**Acceptance Criteria**:
- [ ] Function signature: `list_tasks() -> list[Task]`.
- [ ] Returns a list of all Task objects in `_tasks`.
- [ ] Returns empty list if no tasks exist (not `None`).
- [ ] Returns copy or safe reference (prevents external mutation).
- [ ] Has docstring with Returns.

**Dependencies**: Task 2.1

---

### Task 2.5 — Implement update_task() Function

**ID**: 2.5  
**Title**: Implement update_task(task_id: int, new_title: str) -> Task  
**Module**: `src/services/task_service.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.3 (Update Task)  
**Plan Ref**: Plan v1, §2.2 (update_task function)  

**Description**:
Implement the function to update a task's title.

**Acceptance Criteria**:
- [ ] Function signature: `update_task(task_id: int, new_title: str) -> Task`.
- [ ] Uses `_get_task_by_id()` to find task; raises `ValueError(f"Task ID {task_id} not found.")` if not found.
- [ ] Validates new_title is non-empty; raises `ValueError("Task title cannot be empty.")` if empty.
- [ ] Updates task's `title` attribute.
- [ ] Does NOT change completion status.
- [ ] Returns the updated Task object.
- [ ] Has docstring with Args, Returns, Raises.

**Dependencies**: Task 2.3

---

### Task 2.6 — Implement delete_task() Function

**ID**: 2.6  
**Title**: Implement delete_task(task_id: int) -> Task  
**Module**: `src/services/task_service.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.4 (Delete Task)  
**Plan Ref**: Plan v1, §2.2 (delete_task function)  

**Description**:
Implement the function to remove a task from the list.

**Acceptance Criteria**:
- [ ] Function signature: `delete_task(task_id: int) -> Task`.
- [ ] Uses `_get_task_by_id()` to find task; raises `ValueError(f"Task ID {task_id} not found.")` if not found.
- [ ] Removes the task from `_tasks` list.
- [ ] Returns the deleted Task object.
- [ ] Does NOT reassign IDs of remaining tasks.
- [ ] Has docstring with Args, Returns, Raises.

**Dependencies**: Task 2.3

---

### Task 2.7 — Implement complete_task() Function

**ID**: 2.7  
**Title**: Implement complete_task(task_id: int) -> Task  
**Module**: `src/services/task_service.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.5 (Mark Complete)  
**Plan Ref**: Plan v1, §2.2 (complete_task function)  

**Description**:
Implement the function to mark a task as complete.

**Acceptance Criteria**:
- [ ] Function signature: `complete_task(task_id: int) -> Task`.
- [ ] Uses `_get_task_by_id()` to find task; raises `ValueError(f"Task ID {task_id} not found.")` if not found.
- [ ] Sets task's `completed` attribute to `True`.
- [ ] Idempotent: if already complete, no error raised; just returns task.
- [ ] Does NOT change task's title.
- [ ] Returns the updated Task object.
- [ ] Has docstring with Args, Returns, Raises.

**Dependencies**: Task 2.3

---

### Task 2.8 — Create services Package Initialization

**ID**: 2.8  
**Title**: Set up src/services/__init__.py  
**Module**: `src/services/__init__.py`  
**Phase**: 2 (Business Logic)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §4 (Architecture)  
**Plan Ref**: Plan v1, §9 (Module Dependencies)  

**Description**:
Create the `__init__.py` file for the services package. Optionally re-export service functions.

**Acceptance Criteria**:
- [ ] File `src/services/__init__.py` exists.
- [ ] Can import service functions from `src.services`.
- [ ] Example: `from src.services import add_task, list_tasks` works without error.

**Dependencies**: Task 2.7

---

## Phase 3: CLI Interface (User Interaction)

### Task 3.1 — Initialize main.py with Entry Point

**ID**: 3.1  
**Title**: Create src/cli/main.py with main() skeleton  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2 (Functional Requirements)  
**Plan Ref**: Plan v1, §2.3 (CLI Interface)  

**Description**:
Create the CLI entry point file with imports and `main()` function structure.

**Acceptance Criteria**:
- [ ] File `src/cli/main.py` exists.
- [ ] Imports necessary modules: `sys`, service functions, `Task` class.
- [ ] `main()` function defined with docstring.
- [ ] `if __name__ == "__main__": main()` entry point at end of file.
- [ ] `main()` reads `sys.argv` and has placeholder for command parsing.

**Dependencies**: Task 2.8

---

### Task 3.2 — Implement Command Parsing and Dispatch

**ID**: 3.2  
**Title**: Implement command parsing and dispatcher logic  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2 (All commands)  
**Plan Ref**: Plan v1, §2.3 (Command Mapping, Main Function)  

**Description**:
Implement the main command dispatcher. Parse `sys.argv` and route to appropriate handlers.

**Acceptance Criteria**:
- [ ] `main()` checks if `sys.argv` has at least 2 elements (program name + command).
- [ ] Extracts command from `sys.argv[1]`.
- [ ] Extracts remaining args from `sys.argv[2:]`.
- [ ] Dispatches to command-specific handlers (add, list, update, delete, complete, help).
- [ ] Displays error if no command provided or unknown command.
- [ ] All service calls wrapped in try-except for `ValueError`.
- [ ] No stack traces exposed; caught errors displayed as "Error: <message>".

**Dependencies**: Task 3.1

---

### Task 3.3 — Implement 'add' Command Handler

**ID**: 3.3  
**Title**: Implement 'add <title>' command handler  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.1 (Add Task)  
**Plan Ref**: Plan v1, §2.3 (Command Mapping)  

**Description**:
Implement handler for the `add` command to create a new task.

**Acceptance Criteria**:
- [ ] Command: `add <title>`.
- [ ] Validates at least 1 argument provided; displays "Error: Missing task title. Usage: add <title>" if missing.
- [ ] Joins all args as title (handles multi-word titles).
- [ ] Calls `task_service.add_task(title)`.
- [ ] Displays: `✓ Task added: [ID] Title — Incomplete`.
- [ ] Catches `ValueError` and displays error message.

**Dependencies**: Task 3.2

---

### Task 3.4 — Implement 'list' Command Handler

**ID**: 3.4  
**Title**: Implement 'list' command handler  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.2 (View Tasks)  
**Plan Ref**: Plan v1, §2.3 (Command Mapping)  

**Description**:
Implement handler for the `list` command to display all tasks.

**Acceptance Criteria**:
- [ ] Command: `list` (no args).
- [ ] Calls `task_service.list_tasks()`.
- [ ] If empty list, displays: "No tasks yet. Use 'add <title>' to create one."
- [ ] If tasks exist, displays each task on separate line using `Task.__repr__()`.
- [ ] Example output:
  ```
  [1] Buy milk — Incomplete
  [2] Write report — Complete
  ```

**Dependencies**: Task 3.2

---

### Task 3.5 — Implement 'update' Command Handler

**ID**: 3.5  
**Title**: Implement 'update <id> <new_title>' command handler  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.3 (Update Task)  
**Plan Ref**: Plan v1, §2.3 (Command Mapping)  

**Description**:
Implement handler for the `update` command to modify a task's title.

**Acceptance Criteria**:
- [ ] Command: `update <id> <new_title>`.
- [ ] Validates at least 2 arguments provided; displays "Error: Missing arguments. Usage: update <id> <new_title>" if missing.
- [ ] Validates first arg is integer; displays "Error: Task ID must be a number." if not.
- [ ] Joins remaining args as new_title (handles multi-word titles).
- [ ] Calls `task_service.update_task(task_id, new_title)`.
- [ ] Displays: `✓ Task updated: [ID] Title — Status`.
- [ ] Catches `ValueError` and displays error message.

**Dependencies**: Task 3.2

---

### Task 3.6 — Implement 'delete' Command Handler

**ID**: 3.6  
**Title**: Implement 'delete <id>' command handler  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.4 (Delete Task)  
**Plan Ref**: Plan v1, §2.3 (Command Mapping)  

**Description**:
Implement handler for the `delete` command to remove a task.

**Acceptance Criteria**:
- [ ] Command: `delete <id>`.
- [ ] Validates 1 argument provided; displays "Error: Missing task ID. Usage: delete <id>" if missing.
- [ ] Validates argument is integer; displays "Error: Task ID must be a number." if not.
- [ ] Calls `task_service.delete_task(task_id)`.
- [ ] Displays: `✓ Task deleted: [ID] Title — Status`.
- [ ] Catches `ValueError` and displays error message.

**Dependencies**: Task 3.2

---

### Task 3.7 — Implement 'complete' Command Handler

**ID**: 3.7  
**Title**: Implement 'complete <id>' command handler  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2.5 (Mark Complete)  
**Plan Ref**: Plan v1, §2.3 (Command Mapping)  

**Description**:
Implement handler for the `complete` command to mark a task as complete.

**Acceptance Criteria**:
- [ ] Command: `complete <id>`.
- [ ] Validates 1 argument provided; displays "Error: Missing task ID. Usage: complete <id>" if missing.
- [ ] Validates argument is integer; displays "Error: Task ID must be a number." if not.
- [ ] Calls `task_service.complete_task(task_id)`.
- [ ] Displays: `✓ Task completed: [ID] Title — Complete`.
- [ ] Catches `ValueError` and displays error message.
- [ ] Idempotent: completing an already-complete task does not error.

**Dependencies**: Task 3.2

---

### Task 3.8 — Implement 'help' Command Handler

**ID**: 3.8  
**Title**: Implement 'help' command handler  
**Module**: `src/cli/main.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §2 (Functional Requirements)  
**Plan Ref**: Plan v1, §2.3 (Command Mapping)  

**Description**:
Implement handler for the `help` command to display usage information.

**Acceptance Criteria**:
- [ ] Command: `help` (no args).
- [ ] Displays comprehensive usage guide with all commands and examples.
- [ ] Example:
  ```
  Usage: todo <command> [arguments]
  
  Commands:
    add <title>           Add a new task
    list                  List all tasks
    update <id> <title>   Update task title
    delete <id>           Delete a task
    complete <id>         Mark task as complete
    help                  Show this help message
  ```

**Dependencies**: Task 3.2

---

### Task 3.9 — Create CLI Package Initialization

**ID**: 3.9  
**Title**: Set up src/cli/__init__.py  
**Module**: `src/cli/__init__.py`  
**Phase**: 3 (CLI Interface)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §4 (Architecture)  
**Plan Ref**: Plan v1, §9 (Module Dependencies)  

**Description**:
Create the `__init__.py` file for the CLI package.

**Acceptance Criteria**:
- [ ] File `src/cli/__init__.py` exists.
- [ ] Module is importable without errors.

**Dependencies**: Task 3.8

---

## Phase 4: Integration and Environment

### Task 4.1 — Create src Package Initialization

**ID**: 4.1  
**Title**: Set up src/__init__.py  
**Module**: `src/__init__.py`  
**Phase**: 4 (Integration)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §4 (Architecture)  
**Plan Ref**: Plan v1, §9 (Module Dependencies)  

**Description**:
Create the main package initialization file for the src directory.

**Acceptance Criteria**:
- [ ] File `src/__init__.py` exists.
- [ ] Can import from src package: `from src.models import Task`, `from src.services import add_task`.

**Dependencies**: All Phase 1, 2, 3 tasks

---

### Task 4.2 — Create pyproject.toml for UV Environment

**ID**: 4.2  
**Title**: Set up UV environment configuration  
**Module**: `pyproject.toml`  
**Phase**: 4 (Integration)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §5 (Tech Stack)  
**Plan Ref**: Plan v1, §9 (Deliverables)  

**Description**:
Create the project configuration file for UV environment management.

**Acceptance Criteria**:
- [ ] File `pyproject.toml` exists at project root.
- [ ] Specifies Python 3.13+ requirement.
- [ ] Defines project metadata: name, version, description.
- [ ] Lists dependencies (if any; note: todo app has no external dependencies).
- [ ] Supports `uv run` command execution.

**Dependencies**: Task 4.1

---

### Task 4.3 — Create README.md with Setup Instructions

**ID**: 4.3  
**Title**: Author README with setup and usage guide  
**Module**: `README.md`  
**Phase**: 4 (Integration)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §6 (Deliverables)  
**Plan Ref**: Plan v1, §9 (Deliverables)  

**Description**:
Create comprehensive README documenting setup, installation, and usage.

**Acceptance Criteria**:
- [ ] File `README.md` exists at project root.
- [ ] Includes **Project Overview** section.
- [ ] Includes **Installation** with UV setup instructions.
- [ ] Includes **Running the Application** with `uv run` command.
- [ ] Includes **Usage Guide** with all CLI commands and examples.
- [ ] Maps examples to spec scenarios (add, list, update, delete, complete).
- [ ] Includes **Project Structure** describing src/ layout.
- [ ] Includes **Requirements** (Python 3.13+, UV).

**Dependencies**: Task 4.2

---

### Task 4.4 — Create CLAUDE.md Documentation

**ID**: 4.4  
**Title**: Document Claude Code usage and iterations  
**Module**: `CLAUDE.md`  
**Phase**: 4 (Integration)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §6 (Deliverables)  
**Plan Ref**: Plan v1, §9 (Deliverables)  

**Description**:
Create documentation detailing Claude Code runs, prompts sent, and iterations.

**Acceptance Criteria**:
- [ ] File `CLAUDE.md` exists at project root.
- [ ] Documents all Claude Code runs and task IDs executed.
- [ ] References spec version (v1) and plan version (v1).
- [ ] Summarizes key implementation decisions.
- [ ] Lists any iterations or corrections made during implementation.
- [ ] Provides traceability from code to task IDs.

**Dependencies**: All Phase 1, 2, 3, 4 tasks

---

### Task 4.5 — Create CONSTITUTION.md at Root

**ID**: 4.5  
**Title**: Copy constitution to root directory  
**Module**: `CONSTITUTION.md`  
**Phase**: 4 (Integration)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §6 (Deliverables)  
**Plan Ref**: Plan v1, §9 (Deliverables)  

**Description**:
Copy/create the project constitution document at the repository root.

**Acceptance Criteria**:
- [ ] File `CONSTITUTION.md` exists at project root (c:\Todo app\CONSTITUTION.md).
- [ ] Contains full project constitution as defined in initial PHR.
- [ ] Includes all governance rules and phase gates.

**Dependencies**: None (independent, based on prior constitution PHR)

---

### Task 4.6 — End-to-End Integration Testing

**ID**: 4.6  
**Title**: Perform manual CLI testing of all commands  
**Module**: All (Integration)  
**Phase**: 4 (Integration)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §7 (Testability)  
**Plan Ref**: Plan v1, §7 (Testing Strategy)  

**Description**:
Execute all CLI commands and verify correct behavior and output.

**Acceptance Criteria**:
- [ ] `add <title>` creates task with auto-incremented ID; displays confirmation.
- [ ] `list` displays all tasks or "No tasks yet" message.
- [ ] `update <id> <title>` modifies title; displays confirmation.
- [ ] `delete <id>` removes task; displays confirmation.
- [ ] `complete <id>` marks task complete; displays confirmation.
- [ ] `help` displays usage guide.
- [ ] Invalid commands display error message.
- [ ] Missing arguments display usage error.
- [ ] Non-integer IDs display type error.
- [ ] Service errors are caught and displayed without stack traces.
- [ ] All integration test scenarios pass (Spec v1, §7; Plan v1, §7).

**Dependencies**: All Phase 1, 2, 3, 4 tasks

---

### Task 4.7 — Verify Code Quality and Standards

**ID**: 4.7  
**Title**: Validate code quality against engineering standards  
**Module**: All  
**Phase**: 4 (Integration)  
**Owner**: Claude Code  
**Spec Ref**: Spec v1, §3.2 (Code Quality)  
**Plan Ref**: Plan v1, §8 (Code Standards)  

**Description**:
Review all generated code for compliance with engineering standards.

**Acceptance Criteria**:
- [ ] All code follows PEP 8 style guide.
- [ ] Functions have descriptive names (not cryptic abbreviations).
- [ ] All public functions have docstrings with Args, Returns, Raises.
- [ ] Modules have docstrings explaining purpose.
- [ ] No hardcoded values except defaults.
- [ ] Error messages are clear and actionable.
- [ ] No stack traces exposed to end users.
- [ ] Code is readable and maintainable.
- [ ] Single responsibility: functions do one thing well.
- [ ] Type hints present in function signatures and docstrings.

**Dependencies**: All Phase 1, 2, 3, 4 tasks

---

## Task Summary

### Phase 1: Foundation (3 tasks)
- 1.1 Create Task Model File Structure
- 1.2 Implement Task.__repr__() Method
- 1.3 Create models Package Initialization

### Phase 2: Business Logic (6 tasks)
- 2.1 Initialize task_service.py with Module State
- 2.2 Implement add_task() Function
- 2.3 Implement _get_task_by_id() Helper
- 2.4 Implement list_tasks() Function
- 2.5 Implement update_task() Function
- 2.6 Implement delete_task() Function
- 2.7 Implement complete_task() Function
- 2.8 Create services Package Initialization

### Phase 3: CLI Interface (9 tasks)
- 3.1 Initialize main.py with Entry Point
- 3.2 Implement Command Parsing and Dispatch
- 3.3 Implement 'add' Command Handler
- 3.4 Implement 'list' Command Handler
- 3.5 Implement 'update' Command Handler
- 3.6 Implement 'delete' Command Handler
- 3.7 Implement 'complete' Command Handler
- 3.8 Implement 'help' Command Handler
- 3.9 Create CLI Package Initialization

### Phase 4: Integration (7 tasks)
- 4.1 Create src Package Initialization
- 4.2 Create pyproject.toml for UV Environment
- 4.3 Create README.md with Setup Instructions
- 4.4 Create CLAUDE.md Documentation
- 4.5 Create CONSTITUTION.md at Root
- 4.6 End-to-End Integration Testing
- 4.7 Verify Code Quality and Standards

**Total**: 25 tasks

---

## Execution Priority

**Order**: Execute in task ID sequence (1.1 → 1.2 → 1.3 → 2.1 → ... → 4.7).

**Parallel Execution**: Tasks without dependencies in the same phase can run in parallel if desired, but sequential execution ensures clarity.

**Gate Dependencies**:
- Tasks 1.1–1.3: Gate C approval required before start.
- Tasks 2.1–2.8: Requires completion of Phase 1.
- Tasks 3.1–3.9: Requires completion of Phase 2.
- Tasks 4.1–4.7: Requires completion of Phases 1–3.

---

## Review Gates

### Gate C: Task Ledger Approval (Current)
- **Input**: This task ledger.
- **Checks**:
  - ✅ 25 tasks defined with clear IDs.
  - ✅ All tasks traceable to spec and plan sections.
  - ✅ Acceptance criteria are specific and testable.
  - ✅ Dependencies properly mapped.
  - ✅ No orphan tasks.
- **Outcome**: Approved task ledger v1.

### Gate D: Implementation Review (Next)
- **Input**: Code generated via Claude Code; commits referencing task IDs.
- **Checks**: Functional parity with spec, acceptance criteria met, code quality standards.
- **Outcome**: Conditional approval; defects trigger iteration.

### Gate E: Delivery Review (Final)
- **Input**: Final repository with all deliverables.
- **Checks**: All files present, reproducible setup, CLI demo aligned to spec.
- **Outcome**: Approval or re-iteration.

---

## Approval

**Status**: Pending Gate C approval.

**Approval Date**: (To be filled upon approval)

**Approved By**: (To be filled upon approval)

---

## Changelog

### v1 (2026-01-21)
- Initial task ledger derived from plan v1.
- 25 tasks organized into 4 phases with clear dependencies.
- All tasks traceable to spec and plan sections.
- Detailed acceptance criteria for each task.
- Ready for implementation via Claude Code.
