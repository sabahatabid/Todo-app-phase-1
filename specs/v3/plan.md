# Implementation Plan v3: Terminal Menu UI

**Document ID**: PLAN-v3  
**Version**: 1.0  
**Status**: APPROVED  
**Date**: 2026-01-22  
**Related**: [Spec v3](spec.md), [Tasks v3](tasks.md)

---

## 1. Overview

This plan details the implementation strategy for Phase I: Terminal Menu UI. Transforms the existing command-line Todo app (v2) from argument-based CLI to an interactive menu-driven interface. 

**Core Philosophy**: Reuse all v2 business logic (services, models, persistence); create thin UI layer in `main.py` with zero modifications to existing `src/` modules.

**Scope**: Single file addition (`main.py` at project root) + integration testing. No refactoring of service layer.

**Timeline**: 1 iteration (straightforward implementation, high code reusability).

---

## 2. Scope and Success Criteria

### In Scope:
- New `main.py` entry point with interactive menu
- Menu loop: display → get input → dispatch → repeat
- All 6 menu actions: Add, List, Update, Complete, Delete, Exit
- Input validation (numeric IDs, non-empty strings, menu choices)
- Error handling with user-friendly messages
- Emoji-enhanced UI for clarity
- Graceful error recovery (no crashes)

### Out of Scope:
- Colors, formatting libraries (colorama, rich, etc.)
- Task filtering, searching, categorization
- Advanced features (priorities, due dates, tags)
- External dependencies (stdlib only)
- Modifications to `src/` modules or v2 API
- Concurrent operations (single-threaded assumed)

### Success Criteria:

**Functional**:
1. User runs `python main.py` → menu appears (no CLI args required)
2. All 6 menu options (1-5, 0) functional and responsive
3. Add/List/Update/Complete/Delete operations persist to tasks.json
4. IDs, titles, completion status all correct after each operation
5. Error paths tested (invalid IDs, empty input, missing tasks)

**Quality**:
6. Code: PEP 8 compliant, type hints, docstrings, 0 syntax errors
7. No crashes on invalid input; all errors caught and displayed
8. Backward compatible: v2 service layer unchanged
9. Cross-platform: Windows/macOS/Linux
10. Startup time: < 1 second

---

## 3. Architecture Overview

### 3.1 Module Separation

#### `main.py` (NEW - UI Layer)
**Purpose**: Terminal UI, user interaction, menu dispatch.

**Responsibilities**:
- Display main menu with 6 options
- Get user input (menu choice, task ID, titles, etc.)
- Validate input (convert to int, check bounds, handle blanks)
- Call service functions from `src/services`
- Format and display results with emojis
- Handle errors gracefully (display message, reprompt)

**Key Functions**:
```python
def main() -> None                          # Entry point, menu loop
def display_menu() -> None                  # Show menu options
def get_user_choice() -> int                # Get & validate menu choice
def handle_add_task() -> None               # Action: Add task
def handle_list_tasks() -> None             # Action: List tasks
def handle_update_task() -> None            # Action: Update task
def handle_complete_task() -> None          # Action: Mark complete
def handle_delete_task() -> None            # Action: Delete task
def get_safe_int(prompt: str) -> int | None # Input validation: integer
def get_safe_string(prompt: str) -> str | None # Input validation: string
def clear_screen() -> None                  # Optional screen clear
```

**Constraints**:
- Zero business logic (no task manipulation, no persistence)
- Only imports from `src.services`, `src.models`
- No global state (all state in tasks.json via services)
- No external dependencies (stdlib only)

#### `src/services/task_service.py` (UNCHANGED - Business Logic)
**Imported by**: `main.py`

**Functions** (all from v2, unchanged):
- `add_task(title: str) -> Task`
- `list_tasks() -> list[Task]`
- `update_task(task_id: int, new_title: str) -> Task`
- `delete_task(task_id: int) -> Task`
- `complete_task(task_id: int) -> Task`
- `_load_tasks() -> list[Task]`
- `_save_tasks(tasks: list[Task]) -> None`

**Persistence**: tasks.json (unchanged from v2)

#### `src/models/task.py` (UNCHANGED - Data Model)
**Class**: `Task` with to_dict(), from_dict()

---

### 3.2 File Structure (After Phase I)

```
c:\Todo app\
├── main.py                              ✨ NEW - Entry point
├── src/
│   ├── __init__.py
│   ├── __main__.py                      (old CLI entry, unchanged)
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py                      (unchanged v2)
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py              (unchanged v2)
│   └── cli/
│       ├── __init__.py
│       └── main.py                      (unchanged v2 CLI)
├── tasks.json                           (unchanged v2, persistent storage)
├── specs/
│   ├── v1/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   ├── v2/
│   │   ├── spec.md
│   │   ├── plan.md
│   │   └── tasks.md
│   └── v3/
│       ├── spec.md
│       ├── plan.md                      (THIS FILE)
│       └── tasks.md                     (TBD)
└── history/prompts/
    └── todo-app/
        ├── 1-8 (prior PHRs, unchanged)
        └── 9-menu-ui-phase-i.red.prompt.md (TBD)
```

---

## 4. Implementation Sequence

### Phase A: Menu Display and Input Handling (35 min)

**Objective**: Establish core menu loop infrastructure.

**Tasks**:
1. Create `main.py` skeleton with `main()` function
2. Implement `display_menu()` - show 6 options with emojis
3. Implement `get_user_choice()` - get & validate menu selection (0-5)
4. Implement `clear_screen()` - optional terminal clear
5. Implement menu loop: repeat display → choice → dispatch until exit

**Deliverable**: Menu appears, loops, responds to input (0-5)

**Acceptance**:
- Menu displays cleanly with all 6 options visible
- Invalid option (6, -1, "abc") shows error
- Valid option (0-5) calls correct handler (stubbed)
- Menu repeats until exit (0)

---

### Phase B: CRUD Action Handlers (60 min)

**Objective**: Implement all 6 action handlers calling v2 services.

**Tasks**:
1. Implement input validation helpers:
   - `get_safe_int(prompt)` → convert input to int or None
   - `get_safe_string(prompt)` → get non-empty string or None
2. Implement `handle_add_task()`:
   - Prompt for title
   - Call `add_task(title)`
   - Display success or error
3. Implement `handle_list_tasks()`:
   - Call `list_tasks()`
   - Format and display each task with ID, title, status
   - Show "No tasks yet" if empty
4. Implement `handle_update_task()`:
   - Prompt for task ID and new title
   - Call `update_task(id, new_title)`
   - Display success or error
5. Implement `handle_complete_task()`:
   - Prompt for task ID
   - Call `complete_task(id)`
   - Display success or error
6. Implement `handle_delete_task()`:
   - Prompt for task ID
   - Call `delete_task(id)`
   - Display success or error

**Deliverable**: All 6 menu options functional, calling v2 services correctly

**Acceptance**:
- Each action prompts for required input
- Each action calls correct service function
- Success messages display result (task ID, title, status)
- Error messages display reason (not found, invalid input, empty string)
- Data persists to tasks.json (v2 persistence unchanged)

---

### Phase C: Error Handling and Edge Cases (30 min)

**Objective**: Ensure no crashes, graceful recovery from invalid input.

**Tasks**:
1. Wrap all user input in try/except blocks
2. Wrap all service calls in try/except blocks
3. Test error paths:
   - Non-numeric menu choice (7, "abc", -1) → error, re-show menu
   - Non-numeric task ID → error, re-prompt
   - Empty task title → error, re-prompt
   - Update/Delete/Complete non-existent task → error, re-prompt
4. Ensure no unhandled exceptions exit program
5. All errors display user-friendly message with ✗ emoji

**Deliverable**: Comprehensive error handling, no crashes

**Acceptance**:
- Invalid menu choice shows error, menu reappears
- Invalid ID input shows error, action re-prompts
- Empty input shows error, re-prompts
- Missing task shows error, re-prompts
- Service exceptions caught and displayed to user
- Program continues running after error (no exit)

---

### Phase D: Integration Testing (30 min)

**Objective**: Verify end-to-end workflow and data persistence.

**Tasks**:
1. Test full workflow in sequence:
   - Add 3 tasks → Verify IDs (1, 2, 3)
   - List → Show all 3
   - Update task 1 → Show updated title
   - Complete task 2 → Show status change
   - Delete task 3 → Show removed from list
   - List → Show 2 remaining
2. Test data persists across menu cycles:
   - Add task → Exit menu → Re-run `python main.py` → Task still visible
3. Test error paths:
   - Update missing task → Error shown
   - Complete missing task → Error shown
   - Delete missing task → Error shown
4. Manual testing: Run through all menu options, verify output matches spec

**Deliverable**: Full integration test pass, data verified

**Acceptance**:
- All 5 CRUD operations work with persistent data
- IDs correct (no duplicates, proper sequencing)
- Titles and statuses correct after each operation
- Data survives menu exit/re-entry
- All error paths behave as expected
- Output matches spec UI mockups

---

## 5. Module Design: main.py

### 5.1 Function Signatures (Reference)

```python
def main() -> None:
    """
    Main entry point. Runs interactive menu loop until user exits.
    
    Loop:
    1. Display menu
    2. Get user choice (0-5)
    3. Dispatch to action handler
    4. Repeat until choice == 0
    """

def display_menu() -> None:
    """
    Display the main menu with 6 options.
    
    Output:
    ━━━━━━━━━━━━━━━━━━━━━
        📝 TODO APPLICATION
    ━━━━━━━━━━━━━━━━━━━━━
    1️⃣  Add Task
    2️⃣  List Tasks
    3️⃣  Update Task
    4️⃣  Mark Task Complete
    5️⃣  Delete Task
    0️⃣  Exit
    """

def get_user_choice() -> int:
    """
    Prompt user to select menu option. Validate input is 0-5.
    
    Returns:
        int: Selected option (0-5)
        
    On invalid input:
        Display error: "✗ Invalid option. Please enter 0-5."
        Re-prompt user
    """

def handle_add_task() -> None:
    """
    Add new task workflow:
    1. Prompt for task description
    2. Call add_task(description)
    3. Display success or error
    """

def handle_list_tasks() -> None:
    """
    List all tasks workflow:
    1. Call list_tasks()
    2. Format and display each task
    3. Display "No tasks yet" if empty
    4. Prompt to continue
    """

def handle_update_task() -> None:
    """
    Update task workflow:
    1. Prompt for task ID (validate int)
    2. Prompt for new title (validate non-empty)
    3. Call update_task(id, title)
    4. Display success or error
    """

def handle_complete_task() -> None:
    """
    Mark task complete workflow:
    1. Prompt for task ID (validate int)
    2. Call complete_task(id)
    3. Display success or error
    """

def handle_delete_task() -> None:
    """
    Delete task workflow:
    1. Prompt for task ID (validate int)
    2. Call delete_task(id)
    3. Display success or error
    """

def get_safe_int(prompt: str) -> int | None:
    """
    Safely get integer input from user.
    
    Args:
        prompt: Message to display to user
        
    Returns:
        int if valid integer entered, None otherwise
        
    On invalid input:
        Display error: "✗ Error: Task ID must be a number."
        Return None
    """

def get_safe_string(prompt: str) -> str | None:
    """
    Safely get non-empty string input from user.
    
    Args:
        prompt: Message to display to user
        
    Returns:
        str (trimmed) if valid string entered, None otherwise
        
    On empty/whitespace input:
        Display error: "✗ Error: Task description cannot be empty."
        Return None
    """

def clear_screen() -> None:
    """
    Clear terminal screen. Cross-platform (Windows/macOS/Linux).
    
    Uses: os.system("clear") on Unix, os.system("cls") on Windows.
    Falls back gracefully if command fails.
    """

def exit_app() -> None:
    """
    Display farewell message and exit program cleanly.
    
    Output: "👋 Goodbye!"
    """

if __name__ == "__main__":
    """
    Entry point. Run: python main.py
    """
    main()
```

### 5.2 Import Strategy

```python
# Standard library (stdlib only)
import os
import sys
from typing import Optional

# Project modules (v2 unchanged)
from src.services.task_service import (
    add_task,
    list_tasks,
    update_task,
    delete_task,
    complete_task,
)
from src.models.task import Task
```

### 5.3 Key Design Patterns

#### Pattern 1: Input Validation Loop
```python
while True:
    user_input = input("Prompt: ")
    if user_input.strip().isdigit():
        return int(user_input)
    else:
        print("✗ Error: Input must be a number.")
        # Loop repeats, re-prompts
```

#### Pattern 2: Service Call with Error Handling
```python
try:
    task = update_task(task_id, new_title)
    print(f"✓ Task updated: [{task.id}] {task.title} — {'Complete' if task.completed else 'Incomplete'}")
except ValueError as e:
    print(f"✗ Error: {e}")
```

#### Pattern 3: Menu Dispatch
```python
def main() -> None:
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 0:
            exit_app()
            break
        elif choice == 1:
            handle_add_task()
        elif choice == 2:
            handle_list_tasks()
        # ... etc
        else:
            print("✗ Invalid option. Please enter 0-5.")
```

---

## 6. Data Flow: Example Add Task

```
User → python main.py
    ↓
main() starts
    ↓
display_menu()
    ↓
User selects "1" (Add Task)
    ↓
get_user_choice() → returns 1
    ↓
handle_add_task()
    ├── get_safe_string("Enter task description: ")
    │   ├── Validate non-empty
    │   └── Return trimmed string or None
    ├── Call add_task(title) from src.services
    │   └── Service loads tasks.json, appends new task, saves
    ├── Service returns Task object [1, "Buy milk", False]
    ├── Display: "✓ Task added: [1] Buy milk — Incomplete"
    └── Return to loop
    ↓
display_menu() again
    ↓
Loop continues...
```

---

## 7. Error Handling Strategy

### 7.1 Error Categories

| Error | Source | Handling |
|-------|--------|----------|
| Invalid menu choice | User enters 6, "abc", etc. | Re-show menu with error message |
| Non-numeric ID | User enters "abc" for task ID | Re-prompt with error message |
| Empty task title | User enters blank or spaces | Re-prompt with error message |
| Missing task (any operation) | Service raises ValueError | Display error, re-prompt |
| File I/O error | Service encounters corrupt JSON | Service returns [] gracefully; menu shows "No tasks yet" |
| Keyboard interrupt (Ctrl+C) | User presses Ctrl+C | Exit cleanly with message |

### 7.2 Error Message Format
```
✗ Error: [Reason]
```

Examples:
- `✗ Error: Task ID must be a number.`
- `✗ Error: Task description cannot be empty.`
- `✗ Error: Task ID 999 not found.`
- `✗ Invalid option. Please enter 0-5.`

### 7.3 Recovery Strategy
- After any error, user is re-prompted for input (or menu reappears)
- Program never exits due to invalid input
- All exceptions caught and logged as user-friendly messages
- State (tasks.json) always consistent (managed by v2 services)

---

## 8. User Experience Flow

### 8.1 Successful Add Task

```
1️⃣  Add Task
Enter task description: Buy milk

✓ Task added: [1] Buy milk — Incomplete

[MENU REAPPEARS]
```

### 8.2 Failed Add Task (Empty Input)

```
1️⃣  Add Task
Enter task description: 

✗ Error: Task description cannot be empty.

Enter task description: Buy milk

✓ Task added: [1] Buy milk — Incomplete

[MENU REAPPEARS]
```

### 8.3 Failed Update (Missing Task)

```
3️⃣  Update Task
Enter task ID to update: 999

✗ Error: Task ID 999 not found.

Enter task ID to update: 1
Enter new title: Updated title

✓ Task updated: [1] Updated title — Incomplete

[MENU REAPPEARS]
```

---

## 9. Non-Functional Requirements

### Performance
- Menu display: < 50ms (instant feel)
- Service call + display: < 100ms per action
- No memory leaks (services manage lifecycle)
- Cross-platform: Windows/macOS/Linux

### Compatibility
- Python 3.13+ (per constitution)
- stdlib only (no pip dependencies)
- Backward compatible: v2 unchanged, old CLI still works
- Dual-mode: `python main.py` (menu) vs `python -m src add` (old CLI)

### Code Quality
- PEP 8 compliant (checked with autopep8)
- Type hints on all functions
- Docstrings: module + all public functions
- 0 syntax errors
- < 300 lines (focused, readable)

---

## 10. Acceptance Criteria (Detailed)

### Phase A: Menu Display

- [ ] main.py exists at project root
- [ ] Menu displays with 6 options (1-5, 0) and emojis
- [ ] Menu text clear and user-friendly
- [ ] Get user choice prompt clear
- [ ] Invalid option (6, -1, "abc") shows error
- [ ] Valid option (0-5) routes to correct handler (stubbed)
- [ ] Menu repeats until exit (option 0)

### Phase B: CRUD Actions

- [ ] Add Task: Prompts for title, calls add_task(), displays result
- [ ] List Tasks: Calls list_tasks(), formats output, shows count
- [ ] Update Task: Prompts for ID & title, calls update_task(), displays result
- [ ] Complete Task: Prompts for ID, calls complete_task(), displays result
- [ ] Delete Task: Prompts for ID, calls delete_task(), displays result
- [ ] Each action displays with ✓ emoji on success
- [ ] Each action includes task details (ID, title, status) in output

### Phase C: Error Handling

- [ ] Non-numeric menu choice: Error, menu reappears
- [ ] Non-numeric task ID: Error, re-prompt for ID
- [ ] Empty task title: Error, re-prompt for title
- [ ] Missing task (update/delete/complete): Error, re-prompt for ID
- [ ] All errors display ✗ emoji
- [ ] All errors clear and specific
- [ ] No unhandled exceptions (program continues)
- [ ] Invalid input does not corrupt data

### Phase D: Integration

- [ ] User runs `python main.py` → menu appears (no CLI args)
- [ ] Full workflow: Add 3 → List → Update 1 → Complete 2 → Delete 1 → List 2
- [ ] IDs correct (1, 2, 3; no duplicates)
- [ ] Titles persist (update shows new title)
- [ ] Statuses persist (complete shows "Complete")
- [ ] Data persists to tasks.json
- [ ] Re-run `python main.py` → Previous data visible
- [ ] All error paths tested
- [ ] Code quality: PEP 8, type hints, docstrings
- [ ] 0 syntax errors
- [ ] Cross-platform works (tested on target OS)

---

## 11. Risk Analysis and Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| Input validation miss (crash on invalid input) | Medium | High | Comprehensive try/except; test all edge cases |
| Service function API changed | Low | High | Verify v2 API unchanged; no modifications to src/ |
| File I/O error (corrupt tasks.json) | Low | Medium | Services handle gracefully; UI shows "No tasks yet" |
| User confusion (unclear prompts) | Medium | Low | Test UX; use emoji + clear language; spec UI mockups |
| Cross-platform compatibility | Low | Medium | Use os.system() with fallback; test on Windows/Unix |

---

## 12. Key Decisions and Rationale

| Decision | Rationale | Alternative Considered |
|----------|-----------|------------------------|
| Single main.py at root | Direct entry point; no argument parsing | Subdir (src/ui/main.py) — less discoverable |
| Reuse v2 services unchanged | Avoid regressions; maximize code reuse | Rewrite service layer — risk, duplication |
| stdlib only | Minimize dependencies; easy deployment | colorama/rich — adds color but complexity |
| Simple input validation (int/string) | Sufficient for scope; keep code simple | Regex or complex parsing — overkill |
| Emoji in output | Enhance UX clarity; visual feedback | ANSI codes — requires library; plain text — less engaging |
| Load-on-demand (no caching) | Stateless design; always consistent | Cache tasks in memory — risk of stale data |

---

## 13. Implementation Order (Recommended)

1. **Start**: Phase A (Menu loop infrastructure)
2. **Then**: Phase B (CRUD handlers)
3. **Then**: Phase C (Error handling)
4. **Finally**: Phase D (Integration testing)

**Rationale**: Sequential dependency; can't test actions without menu; can't validate without error handling; can't ship without integration test.

---

## 14. Testing Strategy

### Unit Testing (Informal)
- Test each function independently in REPL
- Verify input validation (empty, non-numeric, valid)
- Verify service calls (correct params passed)
- Verify output formatting (emoji, message, data)

### Integration Testing
- Run through full workflow in sequence
- Test all error paths (invalid ID, empty input, missing task)
- Verify data persists to tasks.json
- Verify menu loop (multiple cycles, exit)

### Manual Testing
- User persona: First-time user, basic input skills
- Test on target platform (Windows, macOS, Linux)
- Verify UX clarity (prompts, messages, errors)
- Verify no crashes on stress (rapid input, edge cases)

---

## 15. Deployment and Rollout

### Pre-Deployment:
- [ ] Spec v3 approved
- [ ] Plan v3 (this doc) approved
- [ ] Tasks v3 defined and approved
- [ ] Code review: main.py style, quality, logic
- [ ] Integration test: 100% pass rate
- [ ] Code quality: PEP 8, type hints, docstrings

### Deployment:
1. Copy main.py to project root
2. No changes to src/, tasks.json, or environment
3. No migration needed (v2 data fully compatible)

### Post-Deployment:
- [ ] User runs `python main.py` successfully
- [ ] Menu displays correctly
- [ ] All 6 options functional
- [ ] Data persists across menu cycles
- [ ] Error messages clear and helpful

### Rollback (if needed):
- Delete main.py
- Old CLI still works: `python -m src add ...`
- No data loss (tasks.json untouched)

---

## 16. Out of Scope (Phase I)

The following are **explicitly deferred** to Phase II or later:

- ❌ Colors, syntax highlighting (colorama, rich)
- ❌ Advanced UI (tables, borders, columns)
- ❌ Task filtering, searching, categorization
- ❌ Keyboard shortcuts or mouse support
- ❌ Task priorities, due dates, tags
- ❌ Data export (CSV, JSON, PDF)
- ❌ Undo/redo functionality
- ❌ Multi-user or authentication
- ❌ Database (JSON file sufficient)
- ❌ Web or GUI interface

---

## 17. Success Definition

**Phase I (Terminal Menu UI) is COMPLETE when:**

1. ✅ `main.py` exists at project root with menu loop
2. ✅ User runs `python main.py` → menu appears (no CLI args)
3. ✅ All 6 menu options (1-5, 0) functional and responsive
4. ✅ All 5 CRUD operations persist data to tasks.json
5. ✅ Error handling: No crashes; clear error messages
6. ✅ Code quality: PEP 8, type hints, docstrings, 0 syntax errors
7. ✅ Integration test: 100% pass rate on full workflow
8. ✅ Backward compatible: v2 unchanged, old CLI still works
9. ✅ Cross-platform: Tested on target OS(es)
10. ✅ Gate B (Plan) approved, Gate C (Tasks) approved, Gate D (Implementation) approved

---

## 18. Timeline and Effort Estimate

| Phase | Task Count | Effort | Duration | Dependency |
|-------|-----------|--------|----------|-----------|
| A (Menu) | 5 | 35 min | 1 hour | None |
| B (CRUD) | 6 | 60 min | 1.5 hours | Phase A |
| C (Error) | 5 | 30 min | 45 min | Phase B |
| D (Test) | 4 | 30 min | 1 hour | Phase C |
| **Total** | **20** | **155 min** | **~4 hours** | Sequential |

**Overall Timeline**: 1 day (assuming continuous work, straightforward implementation)

---

## 19. Dependencies and Traceability

### Upstream (Required):
- ✅ Spec v2 (task model, service layer, persistence) — COMPLETE
- ✅ Python 3.13+ environment with .venv — READY

### Downstream (Enables):
- 📋 Tasks v3 (detailed implementation tasks)
- 📋 Implementation v3 (main.py code generation)
- 📋 Testing v3 (integration test scenarios)

### Related Documents:
- [Spec v3: Terminal Menu UI](spec.md)
- [Constitution](../../CONSTITUTION.md)
- [README.md](../../README.md)
- [CLAUDE.md](../../CLAUDE.md)

---

## 20. Appendix: Architecture Diagram

```
User
  │
  └─→ python main.py
      │
      ├─→ main()
      │   └─→ Menu Loop
      │       ├─→ display_menu()
      │       ├─→ get_user_choice()
      │       └─→ Dispatch (choice 0-5)
      │           ├─→ handle_add_task()
      │           ├─→ handle_list_tasks()
      │           ├─→ handle_update_task()
      │           ├─→ handle_complete_task()
      │           ├─→ handle_delete_task()
      │           └─→ exit_app()
      │
      └─→ src/services/task_service.py
          ├─→ add_task(title)
          ├─→ list_tasks()
          ├─→ update_task(id, title)
          ├─→ delete_task(id)
          ├─→ complete_task(id)
          └─→ (File I/O) ↔ tasks.json
```

---

## 21. Change Log

### v3 (Terminal Menu UI - Phase I)
- **Status**: APPROVED
- **Date**: 2026-01-22
- **Focus**: Menu-driven UI, single entry point
- **New Files**: main.py
- **Unchanged**: src/, tasks.json, v2 API

### v2 (Persistent Storage)
- **Status**: APPROVED
- **Date**: 2026-01-06
- **Focus**: JSON file persistence, load-modify-save pattern

### v1 (Initial Implementation)
- **Status**: APPROVED
- **Date**: 2025-12-20
- **Focus**: In-memory task management

