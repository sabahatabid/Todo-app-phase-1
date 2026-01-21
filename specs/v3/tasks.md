# Task Ledger v3: Terminal Menu UI Implementation

**Document ID**: TASKS-v3  
**Version**: 1.0  
**Status**: APPROVED  
**Total Tasks**: 20  
**Phases**: 4 (A–D, sequential)  
**Related**: [Plan v3](plan.md), [Spec v3](spec.md)

---

## Traceability Matrix

| Task ID | Title | Phase | Spec Ref | Plan Ref | Effort | Dependencies |
|---------|-------|-------|----------|----------|--------|---|
| 3.1 | Create main.py skeleton with entry point | A | §2, §6 | §4.1, §5 | 10 min | None |
| 3.2 | Implement display_menu() with 6 options | A | §5.1 | §5.2, §4.1 | 15 min | 3.1 |
| 3.3 | Implement get_user_choice() validation | A | §2, §8.1 | §5.2, §3.1 | 15 min | 3.2 |
| 3.4 | Implement clear_screen() cross-platform | A | §5 | §4.2 | 10 min | 3.1 |
| 3.5 | Implement main menu loop and dispatch | A | §4.3 | §4.2, §5.3 | 15 min | 3.1–3.4 |
| 3.6 | Implement get_safe_int() input validation | B | §6.1 | §5.2 | 10 min | 3.1 |
| 3.7 | Implement get_safe_string() input validation | B | §6.1 | §5.2 | 10 min | 3.1 |
| 3.8 | Implement handle_add_task() | B | §2.2 | §4.3 | 15 min | 3.6, 3.7 |
| 3.9 | Implement handle_list_tasks() | B | §2.3 | §4.3 | 15 min | 3.1 |
| 3.10 | Implement handle_update_task() | B | §2.4 | §4.3 | 15 min | 3.6, 3.7 |
| 3.11 | Implement handle_complete_task() | B | §2.5 | §4.3 | 15 min | 3.6 |
| 3.12 | Implement handle_delete_task() | B | §2.6 | §4.3 | 15 min | 3.6 |
| 3.13 | Wrap all input in try/except blocks | C | §7 | §6 | 15 min | 3.6–3.12 |
| 3.14 | Wrap all service calls in try/except | C | §7 | §6 | 15 min | 3.8–3.12 |
| 3.15 | Test invalid menu choices (6, -1, "abc") | C | §8.1 | §6 | 10 min | 3.13 |
| 3.16 | Test invalid task ID inputs (non-numeric) | C | §7.1 | §6 | 10 min | 3.13 |
| 3.17 | Test empty task title inputs | C | §7.1 | §6 | 10 min | 3.13 |
| 3.18 | Test missing task error paths | C | §7.1 | §6 | 10 min | 3.14 |
| 3.19 | Integration test: Full workflow (add/list/update/complete/delete) | D | §8 | §7 | 20 min | 3.8–3.18 |
| 3.20 | Integration test: Data persistence across menu cycles | D | §8 | §7 | 20 min | 3.19 |

---

## Phase A: Menu Display and Input Handling

### Task 3.1: Create main.py Skeleton with Entry Point
**Priority**: CRITICAL  
**Effort**: 10 min  
**Category**: Initialization

**Description**:
Create main.py file at project root with module docstring, imports, and main() function skeleton. Establish the entry point for the entire application.

**Acceptance Criteria**:
- ✅ File created: `c:\Todo app\main.py`
- ✅ Module docstring present (describes purpose: interactive todo menu)
- ✅ Imports: `import os`, `import sys`, `from typing import Optional`
- ✅ Service imports: `from src.services.task_service import ...` (all 5 functions)
- ✅ `main()` function defined with docstring
- ✅ `if __name__ == "__main__": main()` block present
- ✅ 0 syntax errors
- ✅ File is executable: `python main.py` runs without error (prints nothing initially)

**File**: `main.py`

**Test**:
```bash
cd c:\Todo app
python main.py
# Expected: No output (functions not yet implemented)
# Expected: No error
```

**Example Code Structure**:
```python
"""Interactive terminal menu for Todo application."""

import os
import sys
from typing import Optional

from src.services.task_service import (
    add_task,
    list_tasks,
    update_task,
    delete_task,
    complete_task,
)
from src.models.task import Task


def main() -> None:
    """Main entry point. Menu loop to be implemented."""
    pass


if __name__ == "__main__":
    main()
```

---

### Task 3.2: Implement display_menu() with 6 Options
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: UI

**Description**:
Implement display_menu() function to show the main menu with 6 numbered options (1-5 for actions, 0 for exit) with emoji decorations.

**Acceptance Criteria**:
- ✅ Function signature: `def display_menu() -> None`
- ✅ Displays menu header (e.g., "📝 TODO APPLICATION")
- ✅ Displays all 6 options:
  - `1️⃣  Add Task`
  - `2️⃣  List Tasks`
  - `3️⃣  Update Task`
  - `4️⃣  Mark Task Complete`
  - `5️⃣  Delete Task`
  - `0️⃣  Exit`
- ✅ Menu is clear and readable (uses separators or formatting)
- ✅ Menu text is user-friendly and concise
- ✅ Function has docstring with output example
- ✅ No input validation in this function (just display)

**File**: `main.py`

**Test**:
```python
# In REPL or test script
from main import display_menu

display_menu()
# Expected output:
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#     📝 TODO APPLICATION (MENU UI)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 1️⃣  Add Task
# 2️⃣  List Tasks
# 3️⃣  Update Task
# 4️⃣  Mark Task Complete
# 5️⃣  Delete Task
# 0️⃣  Exit
```

---

### Task 3.3: Implement get_user_choice() Validation
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: Input Validation

**Description**:
Implement get_user_choice() function that prompts user for menu selection, validates input is 0-5, and returns the choice. Handles invalid input gracefully by re-prompting.

**Acceptance Criteria**:
- ✅ Function signature: `def get_user_choice() -> int`
- ✅ Prompts: "Select option (0-5): "
- ✅ Attempts to convert input to int
- ✅ If valid (0-5): Return the int
- ✅ If invalid (6, -1, "abc", empty): Display error, re-prompt
- ✅ Error message: `✗ Invalid option. Please enter 0-5.`
- ✅ Loop until valid input received
- ✅ Docstring with Args, Returns, behavior documented

**File**: `main.py`

**Test**:
```python
# Simulate input sequence: "6", "abc", "3"
# Expected: Show error twice, then return 3
```

---

### Task 3.4: Implement clear_screen() Cross-Platform
**Priority**: MEDIUM  
**Effort**: 10 min  
**Category**: UI Enhancement

**Description**:
Implement clear_screen() function that clears terminal/console screen. Must work cross-platform (Windows/macOS/Linux).

**Acceptance Criteria**:
- ✅ Function signature: `def clear_screen() -> None`
- ✅ Detects OS (Windows vs Unix/Linux/macOS)
- ✅ Windows: `os.system("cls")`
- ✅ Unix/Mac: `os.system("clear")`
- ✅ Gracefully handles errors (try/except if command fails)
- ✅ Function is optional (can be called or skipped; menu works either way)
- ✅ Docstring present

**File**: `main.py`

**Test**:
```python
from main import clear_screen

clear_screen()
# Expected: Screen clears (or no error if not supported)
```

---

### Task 3.5: Implement Main Menu Loop and Dispatch
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: Core Logic

**Description**:
Implement the main() function as a continuous loop that displays menu, gets user choice, dispatches to action handlers, and repeats until exit (choice 0).

**Acceptance Criteria**:
- ✅ main() function:
  - Loops continuously with `while True`
  - Calls `display_menu()`
  - Calls `get_user_choice()` to get selection (0-5)
  - Dispatches to handler based on choice:
    - 1 → `handle_add_task()` (stub for now)
    - 2 → `handle_list_tasks()` (stub)
    - 3 → `handle_update_task()` (stub)
    - 4 → `handle_complete_task()` (stub)
    - 5 → `handle_delete_task()` (stub)
    - 0 → Call `exit_app()` (stub), then `break`
  - If invalid choice (shouldn't happen, but handle): Show error, continue loop
- ✅ After each action, menu reappears (loop continues)
- ✅ Exits cleanly when user selects 0
- ✅ Docstring documents loop behavior

**File**: `main.py`

**Test**:
```bash
python main.py
# Select: 1, 2, 3, 4, 5, 0 (in sequence, with stubs)
# Expected: Menu appears → choice processed → menu reappears
# After 0: Program exits
```

---

## Phase B: CRUD Action Handlers

### Task 3.6: Implement get_safe_int() Input Validation
**Priority**: HIGH  
**Effort**: 10 min  
**Category**: Input Validation

**Description**:
Implement get_safe_int(prompt) helper function that safely retrieves an integer from user input. Returns int on success, None on failure. Handles non-numeric input gracefully.

**Acceptance Criteria**:
- ✅ Function signature: `def get_safe_int(prompt: str) -> int | None`
- ✅ Displays prompt to user
- ✅ Reads user input
- ✅ Attempts int() conversion
- ✅ If valid int: Return the int
- ✅ If non-numeric (e.g., "abc", empty): 
  - Display error: `✗ Error: Task ID must be a number.`
  - Return None
- ✅ Caller responsible for handling None and re-prompting
- ✅ Docstring with example

**File**: `main.py`

**Test**:
```python
# Input: "abc" → Expected: None, error shown
# Input: "5" → Expected: return 5
# Input: "" → Expected: None, error shown
```

---

### Task 3.7: Implement get_safe_string() Input Validation
**Priority**: HIGH  
**Effort**: 10 min  
**Category**: Input Validation

**Description**:
Implement get_safe_string(prompt) helper function that safely retrieves a non-empty string from user input. Returns string on success, None on failure. Strips whitespace.

**Acceptance Criteria**:
- ✅ Function signature: `def get_safe_string(prompt: str) -> str | None`
- ✅ Displays prompt to user
- ✅ Reads user input
- ✅ Strips leading/trailing whitespace
- ✅ If non-empty after strip: Return the trimmed string
- ✅ If empty or whitespace-only:
  - Display error: `✗ Error: Task description cannot be empty.`
  - Return None
- ✅ Caller responsible for handling None and re-prompting
- ✅ Docstring with example

**File**: `main.py`

**Test**:
```python
# Input: "Buy milk" → Expected: return "Buy milk"
# Input: "  " (spaces) → Expected: None, error shown
# Input: "" (empty) → Expected: None, error shown
```

---

### Task 3.8: Implement handle_add_task()
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: CRUD Handler

**Description**:
Implement handle_add_task() function that adds a new task. Prompts for task title, calls add_task() service, displays result or error.

**Acceptance Criteria**:
- ✅ Function signature: `def handle_add_task() -> None`
- ✅ Prompt: "Enter task description: "
- ✅ Use `get_safe_string()` to get title (handles empty input)
- ✅ If title is None: Re-prompt until valid (loop)
- ✅ Call `add_task(title)` from service
- ✅ On success: Display `✓ Task added: [ID] Title — Incomplete`
- ✅ On error (service raises ValueError): Display `✗ Error: {error message}`
- ✅ Return to calling function (menu loop continues)
- ✅ Docstring present

**File**: `main.py`

**Test**:
```bash
# Run: python main.py, select 1 (Add Task)
# Input: "" (empty) → Error shown, re-prompt
# Input: "Buy milk" → Success message with [1] ID
# Menu reappears
```

---

### Task 3.9: Implement handle_list_tasks()
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: CRUD Handler

**Description**:
Implement handle_list_tasks() function that displays all tasks. Calls list_tasks() service, formats and displays each task or shows "No tasks yet" if empty.

**Acceptance Criteria**:
- ✅ Function signature: `def handle_list_tasks() -> None`
- ✅ Call `list_tasks()` from service
- ✅ If empty list: Display `📭 No tasks yet.`
- ✅ If tasks exist: For each task, display:
  - `[ID] Title — Status`
  - Status = "Complete" if `task.completed == True` else "Incomplete"
  - Example: `[1] Buy milk — Incomplete`
- ✅ After listing: Display count: `Found N task(s).`
- ✅ Prompt: `Press Enter to continue...` (pause before returning to menu)
- ✅ Wait for user input before returning
- ✅ Return to calling function (menu loop continues)
- ✅ Docstring present

**File**: `main.py`

**Test**:
```bash
# Run: python main.py, select 2 (List Tasks)
# If empty: "📭 No tasks yet." shown
# If tasks: All tasks listed with ID, title, status
# Count shown
# "Press Enter..." waits for input
# Menu reappears after Enter
```

---

### Task 3.10: Implement handle_update_task()
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: CRUD Handler

**Description**:
Implement handle_update_task() function that updates a task's title. Prompts for task ID and new title, calls update_task() service, displays result or error.

**Acceptance Criteria**:
- ✅ Function signature: `def handle_update_task() -> None`
- ✅ Prompt: "Enter task ID to update: "
- ✅ Use `get_safe_int()` to get ID (handles non-numeric input)
- ✅ If ID is None: Re-prompt until valid (loop)
- ✅ Prompt: "Enter new title: "
- ✅ Use `get_safe_string()` to get title (handles empty input)
- ✅ If title is None: Re-prompt until valid (loop)
- ✅ Call `update_task(task_id, new_title)` from service
- ✅ On success: Display `✓ Task updated: [ID] New Title — Status`
- ✅ On error (ValueError for missing task): Display `✗ Error: Task ID {id} not found.`
- ✅ Return to calling function (menu loop continues)
- ✅ Docstring present

**File**: `main.py`

**Test**:
```bash
# Run: python main.py, select 3 (Update Task)
# Input: "abc" for ID → Error, re-prompt
# Input: 999 (missing ID) → Error, re-prompt
# Input: 1 (valid ID), "" for title → Error, re-prompt
# Input: 1, "Updated title" → Success, task updated
# Menu reappears
```

---

### Task 3.11: Implement handle_complete_task()
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: CRUD Handler

**Description**:
Implement handle_complete_task() function that marks a task as complete. Prompts for task ID, calls complete_task() service, displays result or error.

**Acceptance Criteria**:
- ✅ Function signature: `def handle_complete_task() -> None`
- ✅ Prompt: "Enter task ID to mark complete: "
- ✅ Use `get_safe_int()` to get ID (handles non-numeric input)
- ✅ If ID is None: Re-prompt until valid (loop)
- ✅ Call `complete_task(task_id)` from service
- ✅ On success: Display `✓ Task completed: [ID] Title — Complete`
- ✅ On error (ValueError for missing task): Display `✗ Error: Task ID {id} not found.`
- ✅ Return to calling function (menu loop continues)
- ✅ Docstring present

**File**: `main.py`

**Test**:
```bash
# Run: python main.py, select 4 (Mark Complete)
# Input: "abc" for ID → Error, re-prompt
# Input: 999 (missing ID) → Error, re-prompt
# Input: 1 (valid ID) → Success, task marked complete
# Menu reappears
```

---

### Task 3.12: Implement handle_delete_task()
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: CRUD Handler

**Description**:
Implement handle_delete_task() function that deletes a task. Prompts for task ID, calls delete_task() service, displays result or error.

**Acceptance Criteria**:
- ✅ Function signature: `def handle_delete_task() -> None`
- ✅ Prompt: "Enter task ID to delete: "
- ✅ Use `get_safe_int()` to get ID (handles non-numeric input)
- ✅ If ID is None: Re-prompt until valid (loop)
- ✅ Call `delete_task(task_id)` from service
- ✅ On success: Display `✓ Task deleted: [ID] Title — Status`
- ✅ On error (ValueError for missing task): Display `✗ Error: Task ID {id} not found.`
- ✅ Return to calling function (menu loop continues)
- ✅ Docstring present

**File**: `main.py`

**Test**:
```bash
# Run: python main.py, select 5 (Delete Task)
# Input: "abc" for ID → Error, re-prompt
# Input: 999 (missing ID) → Error, re-prompt
# Input: 1 (valid ID) → Success, task deleted
# Menu reappears
```

---

## Phase C: Error Handling and Edge Cases

### Task 3.13: Wrap All Input in try/except Blocks
**Priority**: HIGH  
**Effort**: 15 min  
**Category**: Error Handling

**Description**:
Audit all input-related functions (get_user_choice, get_safe_int, get_safe_string) and ensure all input calls are wrapped in try/except. Handle exceptions gracefully without crashing.

**Acceptance Criteria**:
- ✅ `input()` calls wrapped in try/except blocks
- ✅ All exceptions caught (except KeyboardInterrupt, which exits cleanly)
- ✅ Common exceptions handled:
  - `ValueError` (int conversion fails)
  - `EOFError` (end of input stream)
  - Other exceptions logged or ignored
- ✅ On exception: Display error message, re-prompt (no crash)
- ✅ Program never exits due to invalid input
- ✅ Input validation logic remains unchanged (just adds safety)

**File**: `main.py`

**Test**:
```bash
# Simulate Ctrl+Z (Windows EOF) or Ctrl+D (Unix EOF) during input
# Expected: Program handles gracefully or asks for input again
```

---

### Task 3.14: Wrap All Service Calls in try/except
**Priority**: HIGH  
**Effort**: 15 min  
**Category**: Error Handling

**Description**:
Audit all action handlers and ensure all service function calls are wrapped in try/except blocks. Catch ValueError (task not found) and other exceptions.

**Acceptance Criteria**:
- ✅ All `add_task()`, `list_tasks()`, `update_task()`, `delete_task()`, `complete_task()` calls wrapped in try/except
- ✅ `ValueError` exceptions caught (task not found, empty title):
  - Display error: `✗ Error: {exception message}`
- ✅ Other exceptions caught:
  - Display generic error: `✗ Error: An unexpected error occurred.`
- ✅ On error: Action handler returns (menu loop continues)
- ✅ Program never crashes on service error
- ✅ Data integrity maintained (service handles persistence)

**File**: `main.py`

**Test**:
```bash
# Attempt update/delete/complete on missing task ID
# Expected: Error message shown, menu reappears
# Data not corrupted (check tasks.json)
```

---

### Task 3.15: Test Invalid Menu Choices (6, -1, "abc")
**Priority**: MEDIUM  
**Effort**: 10 min  
**Category**: Testing

**Description**:
Manually test that invalid menu choices are handled correctly. Verify error message and menu re-displays.

**Acceptance Criteria**:
- ✅ Menu appears
- ✅ User enters "6" (out of range)
  - Error: `✗ Invalid option. Please enter 0-5.`
  - Menu reappears
- ✅ User enters "-1" (negative)
  - Error: `✗ Invalid option. Please enter 0-5.`
  - Menu reappears
- ✅ User enters "abc" (non-numeric)
  - Error: `✗ Invalid option. Please enter 0-5.`
  - Menu reappears
- ✅ User enters "" (empty)
  - Error: `✗ Invalid option. Please enter 0-5.`
  - Menu reappears

**File**: Manual testing in terminal

**Test**:
```bash
python main.py
# Select: 6
# Expected: ✗ Invalid option. Please enter 0-5.
# Select: -1
# Expected: ✗ Invalid option. Please enter 0-5.
# Select: abc
# Expected: ✗ Invalid option. Please enter 0-5.
# Select: 0
# Expected: Exit
```

---

### Task 3.16: Test Invalid Task ID Inputs (Non-Numeric)
**Priority**: MEDIUM  
**Effort**: 10 min  
**Category**: Testing

**Description**:
Manually test that non-numeric task ID inputs are handled correctly in all CRUD operations (update, complete, delete).

**Acceptance Criteria**:
- ✅ Update action:
  - Prompt: "Enter task ID to update: "
  - Input: "abc"
  - Error: `✗ Error: Task ID must be a number.`
  - Re-prompt: "Enter task ID to update: "
- ✅ Complete action: Same behavior
- ✅ Delete action: Same behavior
- ✅ After valid ID entered, action proceeds normally

**File**: Manual testing in terminal

**Test**:
```bash
python main.py
# Select: 3 (Update)
# Input: "abc"
# Expected: ✗ Error: Task ID must be a number.
# Input: "1" (valid)
# Expected: Proceed to title prompt
```

---

### Task 3.17: Test Empty Task Title Inputs
**Priority**: MEDIUM  
**Effort**: 10 min  
**Category**: Testing

**Description**:
Manually test that empty or whitespace-only task title inputs are rejected. Applies to Add and Update actions.

**Acceptance Criteria**:
- ✅ Add action:
  - Prompt: "Enter task description: "
  - Input: "" (empty)
  - Error: `✗ Error: Task description cannot be empty.`
  - Re-prompt: "Enter task description: "
- ✅ Add action:
  - Input: "   " (spaces only)
  - Error: `✗ Error: Task description cannot be empty.`
  - Re-prompt
- ✅ Update action: Same behavior
- ✅ After valid title entered, action proceeds normally

**File**: Manual testing in terminal

**Test**:
```bash
python main.py
# Select: 1 (Add)
# Input: "" (empty)
# Expected: ✗ Error: Task description cannot be empty.
# Input: "Buy milk"
# Expected: ✓ Task added: [1] Buy milk — Incomplete
```

---

### Task 3.18: Test Missing Task Error Paths
**Priority**: MEDIUM  
**Effort**: 10 min  
**Category**: Testing

**Description**:
Manually test that updating, completing, or deleting non-existent task IDs are handled correctly with appropriate error messages.

**Acceptance Criteria**:
- ✅ Update action:
  - Prompt for valid ID: 999 (doesn't exist)
  - Error: `✗ Error: Task ID 999 not found.`
  - Re-prompt for ID
- ✅ Complete action: Same behavior
- ✅ Delete action: Same behavior
- ✅ After error, action re-prompts for ID (not menu)
- ✅ User can try again with valid ID

**File**: Manual testing in terminal

**Test**:
```bash
python main.py
# Add task: [1] Buy milk
# Select: 3 (Update)
# Input: 999 (missing)
# Expected: ✗ Error: Task ID 999 not found.
# Input: 1 (valid)
# Expected: Proceed to title prompt
```

---

## Phase D: Integration Testing

### Task 3.19: Integration Test – Full Workflow
**Priority**: CRITICAL  
**Effort**: 20 min  
**Category**: Integration Test

**Description**:
Perform end-to-end test simulating a complete user workflow: Add 3 tasks → List → Update task 1 → Complete task 2 → Delete task 1 → List final state.

**Acceptance Criteria**:
- ✅ Start: `python main.py` (menu appears, no CLI args)
- ✅ Add Task 1: "Buy milk" → [1] created with ID=1
- ✅ Add Task 2: "Write report" → [2] created with ID=2 (NOT [1])
- ✅ Add Task 3: "Call dentist" → [3] created with ID=3
- ✅ List Tasks:
  - Shows all 3 tasks
  - [1] Buy milk — Incomplete
  - [2] Write report — Incomplete
  - [3] Call dentist — Incomplete
  - Count: "Found 3 task(s)."
- ✅ Update Task 1: [1] "Buy milk" → [1] "Buy milk and eggs"
- ✅ List Tasks (verify update persisted):
  - [1] Buy milk and eggs — Incomplete
  - [2] Write report — Incomplete
  - [3] Call dentist — Incomplete
- ✅ Complete Task 2: [2] marked as "Complete"
- ✅ List Tasks (verify complete persisted):
  - [1] Buy milk and eggs — Incomplete
  - [2] Write report — Complete
  - [3] Call dentist — Incomplete
- ✅ Delete Task 1: [1] removed
- ✅ List Tasks (verify delete persisted):
  - [2] Write report — Complete
  - [3] Call dentist — Incomplete
  - Count: "Found 2 task(s)."
- ✅ Exit: Select 0 → "👋 Goodbye!" → Program exits

**File**: Manual testing in terminal or automated test script

**Test Procedure**:
```bash
cd c:\Todo app

# Clean start (optional, remove old tasks.json)
# rm tasks.json

# Run app
python main.py

# Follow steps above, capture output
```

**Expected Checklist**:
- [ ] All 3 tasks added with correct IDs (1, 2, 3)
- [ ] Update persists (title changed in list)
- [ ] Complete persists (status changed in list)
- [ ] Delete persists (task removed from list)
- [ ] Counts correct ("Found 3", "Found 2")
- [ ] No errors during workflow
- [ ] Menu responsive (all options work)
- [ ] Exit clean (Ctrl+C or option 0 graceful)

---

### Task 3.20: Integration Test – Data Persistence Across Menu Cycles
**Priority**: CRITICAL  
**Effort**: 20 min  
**Category**: Integration Test

**Description**:
Verify that data persists to tasks.json and is visible in subsequent menu invocations (simulating separate CLI sessions, like v2 testing).

**Acceptance Criteria**:
- ✅ Run 1: `python main.py` → Add task "Buy milk" → Exit
- ✅ Run 2: `python main.py` → List → Task [1] "Buy milk" visible
- ✅ Run 2: Add task "Write report" → Exit
- ✅ Run 3: `python main.py` → List → Both tasks visible with IDs [1] and [2]
- ✅ Run 3: Complete task [1] → Exit
- ✅ Run 4: `python main.py` → List → Task [1] shows "Complete", [2] shows "Incomplete"
- ✅ Run 4: Delete task [1] → Exit
- ✅ Run 5: `python main.py` → List → Only [2] visible
- ✅ Verify tasks.json file:
  - Format is valid JSON (pretty-printed)
  - Contains only remaining task [2]
  - Field values correct (id, title, completed)

**File**: Manual testing in terminal or script

**Test Procedure**:
```bash
cd c:\Todo app

# Run 1: Add task
python main.py
# Select: 1 (Add), Input: "Buy milk", Select: 0 (Exit)

# Run 2: List & Add task
python main.py
# Select: 2 (List) → Expect [1] visible
# Select: 1 (Add), Input: "Write report", Select: 0 (Exit)

# Run 3: List & Complete
python main.py
# Select: 2 (List) → Expect [1] and [2] visible
# Select: 4 (Complete), Input: 1, Select: 0 (Exit)

# Run 4: List & Delete
python main.py
# Select: 2 (List) → Expect [1] complete, [2] incomplete
# Select: 5 (Delete), Input: 1, Select: 0 (Exit)

# Run 5: List & Verify
python main.py
# Select: 2 (List) → Expect only [2] visible
# Select: 0 (Exit)

# Verify file
cat tasks.json
# Expected: [{"id": 2, "title": "Write report", "completed": false}]
```

**Expected Results**:
- [ ] All data persists correctly across menu invocations
- [ ] IDs correct (no duplicates, proper sequencing 1, 2, 3)
- [ ] Titles persist after add/update
- [ ] Status persists after complete/revert
- [ ] Tasks removed correctly after delete
- [ ] tasks.json file format valid JSON
- [ ] No data corruption

---

## Dependency Graph

```
3.1 (skeleton)
  ├─→ 3.2 (display_menu)
  │   └─→ 3.3 (get_user_choice)
  │       └─→ 3.5 (main loop/dispatch)
  ├─→ 3.4 (clear_screen) → 3.5
  │
  ├─→ 3.6 (get_safe_int)
  │   ├─→ 3.10 (update handler)
  │   ├─→ 3.11 (complete handler)
  │   └─→ 3.12 (delete handler)
  │
  ├─→ 3.7 (get_safe_string)
  │   ├─→ 3.8 (add handler)
  │   └─→ 3.10 (update handler)
  │
  └─→ 3.9 (list handler) → 3.5
      └─→ 3.13 (wrap input)
          └─→ 3.14 (wrap service)
              └─→ 3.15–3.18 (error tests)
                  └─→ 3.19–3.20 (integration tests)
```

---

## Summary Table

| Phase | Task Count | Status | Effort | Notes |
|-------|-----------|--------|--------|-------|
| A (Menu) | 5 | Definition | 65 min | Menu infrastructure complete before CRUD |
| B (CRUD) | 7 | Definition | 90 min | All handlers + validation helpers |
| C (Error) | 6 | Definition | 60 min | Wrapping + manual testing |
| D (Test) | 2 | Definition | 40 min | Full workflow + persistence validation |
| **Total** | **20** | **Definition** | **255 min** | ~4 hours (sequential phases) |

---

## Phase Progression

### Phase A → Phase B
- ✅ Prerequisite: Menu loop working (tasks 3.1–3.5)
- ✅ Gate: Can run `python main.py`, see menu, exit cleanly
- ✅ Unlock: Implement handlers (tasks 3.6–3.12)

### Phase B → Phase C
- ✅ Prerequisite: All handlers implemented (tasks 3.6–3.12)
- ✅ Gate: All 6 menu options dispatch to handlers (stubs or full)
- ✅ Unlock: Test error paths (tasks 3.13–3.18)

### Phase C → Phase D
- ✅ Prerequisite: Error handling complete (tasks 3.13–3.18)
- ✅ Gate: No crashes on invalid input; errors displayed
- ✅ Unlock: Full integration testing (tasks 3.19–3.20)

### Phase D → Exit
- ✅ Prerequisite: All tests passing (tasks 3.19–3.20)
- ✅ Gate: Full workflow works, data persists
- ✅ Status: Phase I complete, ready for review (Gate B–E)

---

## Exit Criteria

All 20 tasks complete when:

1. ✅ **Phase A**: Menu loop works, user can select 0-5 and exit
2. ✅ **Phase B**: All 6 actions (add/list/update/complete/delete) functional
3. ✅ **Phase C**: No crashes on invalid input; errors handled gracefully
4. ✅ **Phase D**: Full workflow passes; data persists across menu cycles
5. ✅ **Code Quality**: PEP 8, type hints, docstrings, 0 syntax errors
6. ✅ **Backward Compatible**: v2 unchanged, old CLI still works
7. ✅ **Cross-Platform**: Tested on Windows (and macOS/Linux if available)

---

## Testing Checklist (Manual)

- [ ] Task 3.1: `python main.py` runs without error
- [ ] Task 3.2: Menu displays with 6 options visible
- [ ] Task 3.3: Invalid menu choice (6, "abc") shows error and re-prompts
- [ ] Task 3.4: `clear_screen()` doesn't crash (optional output)
- [ ] Task 3.5: Menu loop repeats until option 0 selected
- [ ] Task 3.6: `get_safe_int("ID: ")` validates numeric input
- [ ] Task 3.7: `get_safe_string("Title: ")` validates non-empty input
- [ ] Task 3.8: Add task works, displays ✓ success message
- [ ] Task 3.9: List displays all tasks or "No tasks yet"
- [ ] Task 3.10: Update task works, re-prompts on error
- [ ] Task 3.11: Complete task works, shows "Complete" status
- [ ] Task 3.12: Delete task works, removes from list
- [ ] Task 3.13: Input errors handled without crash
- [ ] Task 3.14: Service errors displayed with ✗ emoji
- [ ] Task 3.15: Invalid menu choices (6, -1, "abc") tested
- [ ] Task 3.16: Invalid task IDs (non-numeric) tested
- [ ] Task 3.17: Empty task titles rejected
- [ ] Task 3.18: Missing task IDs rejected
- [ ] Task 3.19: Full workflow (add/list/update/complete/delete) passes
- [ ] Task 3.20: Data persists across menu invocations (5 runs)

---

## Appendix: Test Data

### Sample Input Sequence for Task 3.19 (Full Workflow)

```
Select option (0-5): 1
Enter task description: Buy milk
✓ Task added: [1] Buy milk — Incomplete

Select option (0-5): 1
Enter task description: Write report
✓ Task added: [2] Write report — Incomplete

Select option (0-5): 1
Enter task description: Call dentist
✓ Task added: [3] Call dentist — Incomplete

Select option (0-5): 2
[1] Buy milk — Incomplete
[2] Write report — Incomplete
[3] Call dentist — Incomplete
Found 3 task(s).
Press Enter to continue...

Select option (0-5): 3
Enter task ID to update: 1
Enter new title: Buy milk and eggs
✓ Task updated: [1] Buy milk and eggs — Incomplete

Select option (0-5): 2
[1] Buy milk and eggs — Incomplete
[2] Write report — Incomplete
[3] Call dentist — Incomplete
Found 3 task(s).
Press Enter to continue...

Select option (0-5): 4
Enter task ID to mark complete: 2
✓ Task completed: [2] Write report — Complete

Select option (0-5): 2
[1] Buy milk and eggs — Incomplete
[2] Write report — Complete
[3] Call dentist — Incomplete
Found 3 task(s).
Press Enter to continue...

Select option (0-5): 5
Enter task ID to delete: 1
✓ Task deleted: [1] Buy milk and eggs — Incomplete

Select option (0-5): 2
[2] Write report — Complete
[3] Call dentist — Incomplete
Found 2 task(s).
Press Enter to continue...

Select option (0-5): 0
👋 Goodbye!
```

