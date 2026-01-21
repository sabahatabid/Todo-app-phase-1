# Feature Specification: Terminal Menu UI (Phase I)

**Document ID**: SPEC-v3  
**Version**: 1.0  
**Feature**: Menu-Driven Terminal Interface  
**Status**: APPROVED  
**Date**: 2026-01-22

---

## 1. Executive Summary

Transform the existing command-line Todo app (v2) from argument-based CLI to an interactive menu-driven terminal UI. Users will launch the app with a single command (`python main.py`) and navigate through an interactive menu in a continuous loop. All business logic remains in `src/services` and `src/models`; only presentation layer changes.

**Key Outcome**: User runs `python main.py` → Interactive menu appears → User selects action by number → App executes → Menu reappears (loop until exit).

---

## 2. Functional Requirements

### Core Features:

1. **Main Menu Display** (REQ-3.1)
   - Display numbered menu with 6 options:
     - `1️⃣ Add Task`
     - `2️⃣ List Tasks`
     - `3️⃣ Update Task`
     - `4️⃣ Mark Task Complete`
     - `5️⃣ Delete Task`
     - `0️⃣ Exit`
   - Menu repeats until user selects exit (0)
   - Clear screen before each menu display (optional; UX enhancing)

2. **Add Task Action** (REQ-3.2)
   - Prompt: "Enter task description: "
   - Accept user input (string, any length)
   - Call `src.services.add_task(description)`
   - Display success: `✓ Task added: [ID] Title — Incomplete`
   - On error (empty input): Display `✗ Error: Task description cannot be empty.`
   - Return to main menu

3. **List Tasks Action** (REQ-3.3)
   - Call `src.services.list_tasks()`
   - If no tasks: Display `📭 No tasks yet.`
   - If tasks exist: Display each as `[ID] Title — Status`
     - Status = "Complete" or "Incomplete" based on task.completed
   - Display count: `Found N task(s).`
   - Prompt: `Press Enter to continue...` (pause before menu)
   - Return to main menu

4. **Update Task Action** (REQ-3.4)
   - Prompt: "Enter task ID to update: "
   - Validate input is numeric integer
   - Prompt: "Enter new title: "
   - Call `src.services.update_task(task_id, new_title)`
   - Display success: `✓ Task updated: [ID] New Title — Status`
   - On error (invalid ID): Display `✗ Error: Task ID {id} not found.`
   - On error (empty title): Display `✗ Error: Task title cannot be empty.`
   - On error (non-numeric ID): Display `✗ Error: Task ID must be a number.`
   - Return to main menu

5. **Mark Task Complete Action** (REQ-3.5)
   - Prompt: "Enter task ID to mark complete: "
   - Validate input is numeric integer
   - Call `src.services.complete_task(task_id)`
   - Display success: `✓ Task completed: [ID] Title — Complete`
   - On error (invalid ID): Display `✗ Error: Task ID {id} not found.`
   - On error (non-numeric ID): Display `✗ Error: Task ID must be a number.`
   - Return to main menu

6. **Delete Task Action** (REQ-3.6)
   - Prompt: "Enter task ID to delete: "
   - Validate input is numeric integer
   - Call `src.services.delete_task(task_id)`
   - Display success: `✓ Task deleted: [ID] Title — Status`
   - On error (invalid ID): Display `✗ Error: Task ID {id} not found.`
   - On error (non-numeric ID): Display `✗ Error: Task ID must be a number.`
   - Return to main menu

7. **Exit Application** (REQ-3.7)
   - User selects option `0`
   - Display: `👋 Goodbye!`
   - Exit program cleanly

8. **Invalid Menu Selection** (REQ-3.8)
   - User enters non-existent option (e.g., 7, -1, or non-numeric)
   - Display: `✗ Invalid option. Please enter 0-5.`
   - Return to main menu

---

## 3. Non-Functional Requirements

### User Experience (NFR-3.1)
- **Responsiveness**: Menu display < 100ms (standard Python speed)
- **Clarity**: All prompts and messages must be clear and concise
- **Emoji Usage**: Enhance readability (✓, ✗, 📭, 1️⃣–5️⃣, 0️⃣, 👋)
- **No Crashes**: Graceful error handling for all invalid inputs

### Code Quality (NFR-3.2)
- **Separation of Concerns**: UI logic in `main.py`, business logic in `src/services`
- **Type Hints**: All functions annotated with parameter and return types
- **Docstrings**: Module, class, and function docstrings present
- **PEP 8 Compliance**: Code formatted per Python style guide
- **No External Dependencies**: Standard library only (sys, os, json built-ins)

### Compatibility (NFR-3.3)
- **Python Version**: Python 3.13+ (per constitution)
- **Cross-Platform**: Works on Windows, macOS, Linux (uses os.system("clear") with fallback)
- **Backward Compatibility**: Existing `src/` modules unchanged; v2 API preserved

### Performance (NFR-3.4)
- **Memory**: No memory leaks; tasks.json loaded once per action
- **File I/O**: Asynchronous not required; single-threaded operation sufficient
- **Startup Time**: App launches within 1 second

---

## 4. Architecture and Design

### 4.1 File Structure
```
c:\Todo app\
├── main.py                    (NEW - entry point, menu UI)
├── src/
│   ├── __init__.py
│   ├── __main__.py
│   ├── models/
│   │   ├── task.py
│   │   └── __init__.py
│   ├── services/
│   │   ├── task_service.py    (UNCHANGED - business logic)
│   │   └── __init__.py
│   └── cli/
│       ├── main.py            (UNCHANGED - old CLI)
│       └── __init__.py
├── tasks.json                  (UNCHANGED - persistent storage)
└── specs/v3/
    ├── spec.md                (THIS FILE)
    ├── plan.md                (TBD)
    └── tasks.md               (TBD)
```

### 4.2 Module Responsibilities

**main.py (NEW)**:
- Entry point: `if __name__ == "__main__": main()`
- Responsibility: Menu display, user input, action dispatch
- Does NOT: Contain business logic, file I/O, task manipulation
- Imports: Only `from src.services import *`

**src/services/task_service.py (UNCHANGED)**:
- Functions: `add_task()`, `list_tasks()`, `update_task()`, `delete_task()`, `complete_task()`
- Handles: File I/O, persistence, data validation
- Imported by: `main.py`

**src/models/task.py (UNCHANGED)**:
- Class: `Task` with serialization methods
- Used by: `task_service.py`

### 4.3 Data Flow

```
main.py
  ├── Display Menu
  ├── Get User Choice (0-5)
  ├── Route to Action
  │   ├── Add Task
  │   │   └── Prompt for title
  │   │   └── Call add_task(title)
  │   │   └── Display result
  │   │
  │   ├── List Tasks
  │   │   └── Call list_tasks()
  │   │   └── Format & display
  │   │
  │   ├── Update Task
  │   │   └── Prompt for ID & new title
  │   │   └── Validate inputs
  │   │   └── Call update_task(id, title)
  │   │   └── Display result
  │   │
  │   ├── Complete Task
  │   │   └── Prompt for ID
  │   │   └── Validate input
  │   │   └── Call complete_task(id)
  │   │   └── Display result
  │   │
  │   ├── Delete Task
  │   │   └── Prompt for ID
  │   │   └── Validate input
  │   │   └── Call delete_task(id)
  │   │   └── Display result
  │   │
  │   └── Exit
  │       └── Display goodbye
  │       └── Exit program
  │
  └── Loop until Exit (option 0)
```

### 4.4 Input Validation Strategy

| Input | Validation | Action on Fail |
|-------|-----------|----------------|
| Menu choice | Must be 0, 1, 2, 3, 4, or 5 | Display error, re-show menu |
| Task title | Non-empty string after strip() | Display error, re-prompt |
| Task ID | Integer ≥ 1 | Display error, re-prompt |
| Non-numeric input | Try int() conversion | Display error, re-prompt |

**Validation Approach**: Try/except blocks; convert input → validate → proceed or display error.

---

## 5. User Interface Specification

### 5.1 Main Menu Display
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📝 TODO APPLICATION (MENU UI)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1️⃣  Add Task
2️⃣  List Tasks
3️⃣  Update Task
4️⃣  Mark Task Complete
5️⃣  Delete Task
0️⃣  Exit

Select option (0-5): 
```

### 5.2 Add Task Flow
```
Select option (0-5): 1
Enter task description: Buy milk

✓ Task added: [1] Buy milk — Incomplete

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📝 TODO APPLICATION (MENU UI)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1️⃣  Add Task
...
```

### 5.3 List Tasks Flow
```
Select option (0-5): 2

[1] Buy milk — Incomplete
[2] Write report — Complete

Found 2 task(s).

Press Enter to continue...
```

### 5.4 Update Task Flow
```
Select option (0-5): 3
Enter task ID to update: 1
Enter new title: Buy milk and eggs

✓ Task updated: [1] Buy milk and eggs — Incomplete
```

### 5.5 Error Handling Example
```
Select option (0-5): 3
Enter task ID to update: abc

✗ Error: Task ID must be a number.

Enter task ID to update: 999

✗ Error: Task ID 999 not found.

Enter task ID to update: 1
Enter new title: 

✗ Error: Task title cannot be empty.

Enter new title: Updated title

✓ Task updated: [1] Updated title — Incomplete
```

---

## 6. Implementation Approach

### 6.1 Entry Point Strategy
- Remove dependency on CLI arguments (`sys.argv`)
- Create `main.py` at project root (same level as `specs/`, `src/`)
- Launch app: `python main.py` (no arguments)
- Function structure:
  ```python
  def main() -> None:
      """Main menu loop."""
      while True:
          display_menu()
          choice = get_user_choice()
          if choice == 0:
              exit_app()
              break
          handle_choice(choice)
  ```

### 6.2 Reusability of Existing Code
- **Import Strategy**: 
  ```python
  from src.services.task_service import (
      add_task, list_tasks, update_task, delete_task, complete_task
  )
  from src.models.task import Task
  ```
- **API Compatibility**: All v2 service functions work unchanged
- **No Modifications**: `src/` remains untouched

### 6.3 Helper Functions (in main.py)
```python
def display_menu() -> None
def get_user_choice() -> int
def handle_add_task() -> None
def handle_list_tasks() -> None
def handle_update_task() -> None
def handle_complete_task() -> None
def handle_delete_task() -> None
def exit_app() -> None
def get_safe_int(prompt: str) -> int | None
def get_safe_string(prompt: str) -> str | None
def clear_screen() -> None
```

---

## 7. Error Handling Strategy

### 7.1 Error Categories and Responses

| Error Type | Trigger | Response |
|-----------|---------|----------|
| Invalid Menu Choice | User enters 6, -1, "abc", etc. | `✗ Invalid option. Please enter 0-5.` → Re-show menu |
| Empty Task Title | User enters blank or spaces | `✗ Error: Task title cannot be empty.` → Re-prompt |
| Non-Numeric ID | User enters "abc" for task ID | `✗ Error: Task ID must be a number.` → Re-prompt |
| Missing Task (Update) | Task ID doesn't exist | `✗ Error: Task ID {id} not found.` → Re-prompt |
| Missing Task (Delete) | Task ID doesn't exist | `✗ Error: Task ID {id} not found.` → Re-prompt |
| Missing Task (Complete) | Task ID doesn't exist | `✗ Error: Task ID {id} not found.` → Re-prompt |
| File I/O Error | tasks.json corruption | Handled by `src.services` (returns [] gracefully) |

### 7.2 No-Crash Guarantee
- All user input wrapped in try/except
- All service calls wrapped in try/except
- Invalid input → Clear error message → Re-prompt or re-show menu
- No unhandled exceptions exit program

---

## 8. Acceptance Criteria

### Module-Level Tests:

✅ **main.py**:
- [ ] Menu displays with 6 options (1-5, 0)
- [ ] User can select any option (0-5)
- [ ] Invalid option (6, -1, "abc") shows error
- [ ] Each action calls correct service function
- [ ] Menu repeats until option 0 selected
- [ ] No unhandled exceptions on invalid input

✅ **Add Task Action**:
- [ ] Prompts for task description
- [ ] Calls `add_task(description)`
- [ ] Displays success with task ID
- [ ] Rejects empty/whitespace input with error
- [ ] Returns to menu after action

✅ **List Tasks Action**:
- [ ] Displays all tasks with ID, title, status
- [ ] Shows "No tasks yet" if empty
- [ ] Shows count of tasks
- [ ] Waits for user input before returning to menu

✅ **Update Task Action**:
- [ ] Prompts for task ID and new title
- [ ] Validates ID is numeric
- [ ] Calls `update_task(id, title)`
- [ ] Rejects empty title with error
- [ ] Rejects non-existent ID with error
- [ ] Displays success with updated task

✅ **Complete Task Action**:
- [ ] Prompts for task ID
- [ ] Validates ID is numeric
- [ ] Calls `complete_task(id)`
- [ ] Rejects non-existent ID with error
- [ ] Displays success with "Complete" status

✅ **Delete Task Action**:
- [ ] Prompts for task ID
- [ ] Validates ID is numeric
- [ ] Calls `delete_task(id)`
- [ ] Rejects non-existent ID with error
- [ ] Displays success with deleted task info

✅ **Exit Action**:
- [ ] Option 0 exits cleanly
- [ ] Displays farewell message
- [ ] No errors on exit

### Integration-Level Tests:

✅ **Full Workflow**:
- [ ] User runs `python main.py` with no args
- [ ] Menu appears immediately
- [ ] Add task → list → update → complete → delete → list (empty)
- [ ] All data persists (uses tasks.json from v2)
- [ ] All error paths tested (invalid ID, empty input, etc.)
- [ ] App exits cleanly with option 0

### System-Level Tests:

✅ **Code Quality**:
- [ ] PEP 8 compliant (autopep8 check)
- [ ] Type hints on all functions
- [ ] Docstrings on module and functions
- [ ] 0 syntax errors
- [ ] Imports organized, no unused imports

✅ **Compatibility**:
- [ ] Works with Python 3.13+
- [ ] Works on Windows (tested with cmd/powershell)
- [ ] Works on macOS/Linux (tested with bash)
- [ ] Uses only stdlib (no pip dependencies)

✅ **Reusability**:
- [ ] `src/` modules unchanged from v2
- [ ] Service API fully compatible
- [ ] Old CLI (`src/cli/main.py`) still works
- [ ] Can coexist: `python main.py` (menu) and `python -m src add` (old CLI)

---

## 9. Technical Constraints

### Must-Have:
- Entry point: `main.py` at project root
- Execution: `python main.py` (no arguments)
- Menu loop: Continuous until user selects exit
- Standard library only: No external packages (pip)
- Reuse v2 logic: No rewriting service/model layer

### Must NOT Have:
- Rich library, colorama, or other terminal formatting libraries
- Subprocess calls or shell commands (except os.system() for optional clear)
- Database connections
- Async/await (single-threaded sufficient)
- GUI or web interface

### Best Practices:
- Functions < 20 lines (readability)
- Single responsibility per function
- Clear variable names (no single-letter except `i`, `x` in obvious contexts)
- Comments for complex logic only (code should be self-documenting)

---

## 10. Out of Scope (Phase I)

The following features are **explicitly deferred** to Phase II or later:

- ❌ Colors or syntax highlighting (no colorama, no ANSI codes)
- ❌ Rich terminal formatting (no rich library)
- ❌ Task categories or tags
- ❌ Task priorities
- ❌ Task due dates
- ❌ Search or filter tasks
- ❌ Undo/redo functionality
- ❌ Keyboard shortcuts (only number input)
- ❌ Multi-user support
- ❌ Data export (CSV, JSON)

---

## 11. Success Definition

**Phase I is complete when:**

1. ✅ User runs `python main.py` → Menu appears (no CLI args)
2. ✅ All 6 menu options functional and responsive
3. ✅ Add/List/Update/Complete/Delete all persist data via tasks.json
4. ✅ Error handling: No crashes on invalid input; clear error messages
5. ✅ Code quality: PEP 8, type hints, docstrings, 0 syntax errors
6. ✅ Compatibility: Python 3.13+, cross-platform, stdlib-only
7. ✅ Integration: Menu UI coexists with old CLI; both work unchanged

**Timeline**: Single iteration (1 day) assuming straightforward implementation.

---

## 12. Dependencies and Traceability

### Feature Dependencies:
- ✅ Existing v2 implementation (Task model, service layer, persistent storage)
- ✅ Python 3.13+ environment with .venv activated

### Related Specifications:
- [Spec v2: Persistent Storage](../v2/spec.md) (foundation)
- [Plan v1: Initial Architecture](../v1/plan.md) (reference)

### Related Documents:
- [Constitution](../../CONSTITUTION.md) (governance)
- [README.md](../../README.md) (setup guide)

---

## 13. Change Log

### v3 (Menu UI Phase I)
- **Status**: APPROVED
- **Date**: 2026-01-22
- **Changes**: 
  - New feature: Interactive menu-driven terminal UI
  - Entry point: `main.py` (no CLI args)
  - Reuse existing v2 service layer
  - Standard library only
  - Phase I scope (no colors, rich lib, advanced features)

### v2 (Persistent Storage)
- **Status**: APPROVED
- **Date**: 2026-01-06
- **Changes**: JSON file persistence, serialization methods

### v1 (Initial Implementation)
- **Status**: APPROVED
- **Date**: 2025-12-20
- **Changes**: In-memory task management, CLI argument-based

---

## 14. Appendix: Glossary

| Term | Definition |
|------|-----------|
| **Menu Loop** | Continuous display of menu options until user selects exit |
| **Input Validation** | Checking user input for correctness before processing |
| **Graceful Degradation** | Handling errors without crashing; showing user-friendly messages |
| **Separation of Concerns** | UI logic in main.py, business logic in src/services |
| **Atomic Operation** | Action completes fully or not at all (no partial updates) |
| **Idempotent** | Operation with same inputs produces same result every time |

