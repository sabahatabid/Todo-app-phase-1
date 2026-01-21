# Task Ledger v2: Persistent Storage Implementation

**Document ID**: TASKS-v2  
**Version**: 2.0  
**Status**: Definition  
**Total Tasks**: 8  
**Related**: [Plan v2](plan.md), [Spec v2](spec.md)

---

## Traceability Matrix

| Task ID | Title | Spec Ref | Plan Ref | Phase | Acceptance Criteria | Dependencies |
|---------|-------|----------|----------|-------|-------------------|---|
| 2.1 | Add to_dict() method to Task | §3.2 | §6.1 | 1 | Returns dict with id, title, completed keys | None |
| 2.2 | Add from_dict() static method to Task | §3.2 | §6.1 | 1 | Deserializes dict; handles missing completed (default False) | 2.1 |
| 2.3 | Implement _load_tasks() helper | §3.1, §4.2 | §6.2 | 2 | Loads from tasks.json; returns [] if file missing; handles JSONDecodeError | None |
| 2.4 | Implement _save_tasks() helper | §3.1, §4.2 | §6.2 | 2 | Atomic write to tasks.json; serializes all tasks to JSON array | 2.2 |
| 2.5 | Implement _get_next_id() helper | §3.1 | §6.2 | 2 | Calculates max_id + 1; returns 1 if list empty | None |
| 2.6 | Update _get_task_by_id() signature | §3.1 | §6.2 | 2 | Accepts tasks list param; no global access | None |
| 2.7 | Refactor all CRUD functions to load-modify-save | §3.1, §4.2 | §6.2 | 2 | add_task, list_tasks, update_task, delete_task, complete_task all use load-persist pattern | 2.3, 2.4, 2.5, 2.6 |
| 2.8 | Integration test: persistence across invocations | §8, §9 | §6.3 | 3 | Add multiple tasks; verify each persists; IDs increment 1,2,3; separate processes see same state | 2.1–2.7 |

---

## Phase 1: Task Model Enhancement

### Task 2.1: Add to_dict() Method to Task
**Priority**: CRITICAL  
**Effort**: 10 min  
**Category**: Enhancement

**Description**:
Add instance method to Task class that converts Task to JSON-serializable dictionary.

**Acceptance Criteria**:
- ✅ Method name: `to_dict(self) -> dict`
- ✅ Returns dict with keys: `id`, `title`, `completed`
- ✅ Values are Python primitives (int, str, bool) suitable for json.dump()
- ✅ Example: `Task(1, "Buy milk", False).to_dict() == {"id": 1, "title": "Buy milk", "completed": False}`
- ✅ No side effects; pure function
- ✅ Docstring present

**File**: `src/models/task.py`

**Test**:
```python
task = Task(1, "Buy milk", False)
d = task.to_dict()
assert d == {"id": 1, "title": "Buy milk", "completed": False}
assert isinstance(d, dict)
```

---

### Task 2.2: Add from_dict() Static Method to Task
**Priority**: CRITICAL  
**Effort**: 10 min  
**Category**: Enhancement

**Description**:
Add static method to Task class that constructs Task from deserialized dictionary. Inverse of to_dict().

**Acceptance Criteria**:
- ✅ Method name: `from_dict(data: dict) -> Task`
- ✅ Decorated with `@staticmethod`
- ✅ Accepts dict with keys: `id`, `title`, `completed` (completed optional)
- ✅ If `completed` key missing, default to False
- ✅ Returns new Task instance with matching id, title, completed
- ✅ Docstring present

**File**: `src/models/task.py`

**Test**:
```python
# With completed key
d = {"id": 1, "title": "Buy milk", "completed": False}
task = Task.from_dict(d)
assert task.id == 1
assert task.title == "Buy milk"
assert task.completed == False

# Without completed key (default)
d2 = {"id": 2, "title": "Write report"}
task2 = Task.from_dict(d2)
assert task2.completed == False

# Bidirectional
task3 = Task(5, "Call dentist", True)
assert Task.from_dict(task3.to_dict()).to_dict() == task3.to_dict()
```

---

## Phase 2: Service Layer Refactor

### Task 2.3: Implement _load_tasks() Helper
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: Enhancement

**Description**:
Add module-level helper function to load tasks from persistent JSON file. Handles missing file and malformed JSON gracefully.

**Acceptance Criteria**:
- ✅ Function name: `_load_tasks() -> list[Task]`
- ✅ File path: `tasks.json` in project root (use `TASKS_FILE` constant or calculate via `__file__`)
- ✅ If file missing: return empty list `[]` (file created on first write)
- ✅ If file exists: parse JSON, convert each dict to Task using `Task.from_dict()`
- ✅ If JSON corrupt (JSONDecodeError): catch, return empty list
- ✅ File encoding: UTF-8
- ✅ Docstring with returns, error handling noted

**File**: `src/services/task_service.py`

**Test**:
```python
# Case 1: File missing
import os
tasks_file = ... # path to tasks.json
if os.path.exists(tasks_file):
    os.remove(tasks_file)
tasks = _load_tasks()
assert tasks == []

# Case 2: File exists with tasks
# (setup: write valid JSON)
tasks = _load_tasks()
assert len(tasks) == 2
assert tasks[0].id == 1

# Case 3: Corrupt JSON
# (setup: write invalid JSON)
tasks = _load_tasks()
assert tasks == []  # graceful fallback
```

---

### Task 2.4: Implement _save_tasks() Helper
**Priority**: CRITICAL  
**Effort**: 15 min  
**Category**: Enhancement

**Description**:
Add module-level helper function to persist tasks to JSON file. Atomic overwrite.

**Acceptance Criteria**:
- ✅ Function name: `_save_tasks(tasks: list[Task]) -> None`
- ✅ Converts each Task to dict using `task.to_dict()`
- ✅ Writes JSON array to `tasks.json` (project root)
- ✅ Uses `json.dump()` with `indent=2` for readability
- ✅ File encoding: UTF-8
- ✅ Overwrites entire file (atomic at app level)
- ✅ Docstring present

**File**: `src/services/task_service.py`

**Test**:
```python
import json
tasks = [Task(1, "Buy milk", False), Task(2, "Write report", True)]
_save_tasks(tasks)

# Verify file contents
with open(tasks_file, 'r') as f:
    data = json.load(f)
    assert len(data) == 2
    assert data[0]["id"] == 1
    assert data[1]["completed"] == True
```

---

### Task 2.5: Implement _get_next_id() Helper
**Priority**: CRITICAL  
**Effort**: 10 min  
**Category**: Enhancement

**Description**:
Add module-level helper to calculate next available task ID from existing tasks.

**Acceptance Criteria**:
- ✅ Function name: `_get_next_id(tasks: list[Task]) -> int`
- ✅ If tasks empty: return 1
- ✅ If tasks present: return max(task.id) + 1
- ✅ Works correctly after deletions (e.g., tasks [1, 3, 5] → next = 6)
- ✅ Docstring present

**File**: `src/services/task_service.py`

**Test**:
```python
assert _get_next_id([]) == 1
assert _get_next_id([Task(1, "...", False)]) == 2
assert _get_next_id([Task(1, "...", False), Task(3, "...", False)]) == 4
assert _get_next_id([Task(5, "...", False)]) == 6
```

---

### Task 2.6: Update _get_task_by_id() Signature
**Priority**: HIGH  
**Effort**: 5 min  
**Category**: Refactor

**Description**:
Change `_get_task_by_id()` to accept tasks list as parameter instead of accessing module-level global.

**Acceptance Criteria**:
- ✅ New signature: `_get_task_by_id(task_id: int, tasks: list[Task]) -> Task | None`
- ✅ Old signature: `_get_task_by_id(task_id: int) -> Task | None` (REMOVED)
- ✅ Function body unchanged: iterate tasks, find by id, return or None
- ✅ Docstring updated

**File**: `src/services/task_service.py`

**Test**:
```python
tasks = [Task(1, "Buy milk", False), Task(2, "Write report", False)]
assert _get_task_by_id(1, tasks).title == "Buy milk"
assert _get_task_by_id(3, tasks) is None
```

---

### Task 2.7: Refactor All CRUD Functions to Load-Modify-Save Pattern
**Priority**: CRITICAL  
**Effort**: 30 min  
**Category**: Refactor

**Description**:
Update all 6 public CRUD functions to follow load-modify-save pattern. Remove module-level globals `_tasks` and `_next_id`. Each function now calls `_load_tasks()` at start, performs operations on loaded list, calls `_save_tasks()` before return.

**Acceptance Criteria**:

**For add_task(title)**:
- ✅ Signature unchanged: `add_task(title: str) -> Task`
- ✅ Load tasks via `_load_tasks()`
- ✅ Get next ID via `_get_next_id(tasks)`
- ✅ Create Task, append to tasks list
- ✅ Save via `_save_tasks(tasks)`
- ✅ Return created task
- ✅ Error handling: ValueError if title empty/whitespace

**For list_tasks()**:
- ✅ Signature unchanged: `list_tasks() -> list[Task]`
- ✅ Load tasks via `_load_tasks()`
- ✅ Return loaded list

**For update_task(task_id, new_title)**:
- ✅ Signature unchanged: `update_task(task_id: int, new_title: str) -> Task`
- ✅ Load tasks via `_load_tasks()`
- ✅ Find task via `_get_task_by_id(task_id, tasks)`
- ✅ If not found: raise ValueError(f"Task ID {task_id} not found.")
- ✅ If found: update title, save via `_save_tasks(tasks)`, return task
- ✅ Error handling: ValueError if new_title empty/whitespace

**For delete_task(task_id)**:
- ✅ Signature unchanged: `delete_task(task_id: int) -> Task`
- ✅ Load tasks via `_load_tasks()`
- ✅ Find task via `_get_task_by_id(task_id, tasks)`
- ✅ If not found: raise ValueError(f"Task ID {task_id} not found.")
- ✅ If found: remove from list, save via `_save_tasks(tasks)`, return deleted task

**For complete_task(task_id)**:
- ✅ Signature unchanged: `complete_task(task_id: int) -> Task`
- ✅ Load tasks via `_load_tasks()`
- ✅ Find task via `_get_task_by_id(task_id, tasks)`
- ✅ If not found: raise ValueError(f"Task ID {task_id} not found.")
- ✅ If found: set completed=True, save via `_save_tasks(tasks)`, return task
- ✅ Idempotent: no error if already completed

**File**: `src/services/task_service.py`

**Test**:
```python
# Setup: clean tasks.json
os.remove(tasks_file) if os.path.exists(tasks_file) else None

# Test add
task1 = add_task("Buy milk")
assert task1.id == 1

task2 = add_task("Write report")
assert task2.id == 2  # NOT 1 (was bug in v1)

# Verify persisted
tasks = _load_tasks()
assert len(tasks) == 2

# Test update
updated = update_task(1, "Buy milk and eggs")
assert updated.title == "Buy milk and eggs"
tasks = _load_tasks()  # Re-load to verify save
assert tasks[0].title == "Buy milk and eggs"

# Test complete
completed = complete_task(2)
assert completed.completed == True
tasks = _load_tasks()
assert tasks[1].completed == True

# Test delete
deleted = delete_task(1)
assert deleted.id == 1
tasks = _load_tasks()
assert len(tasks) == 1
assert tasks[0].id == 2

# Test error cases
try:
    update_task(999, "Nonexistent")
    assert False, "Should raise ValueError"
except ValueError as e:
    assert "not found" in str(e)
```

---

## Phase 3: Integration Testing

### Task 2.8: Integration Test: Persistence Across Invocations
**Priority**: CRITICAL  
**Effort**: 30 min  
**Category**: Testing

**Description**:
End-to-end test simulating multiple sequential CLI invocations. Verifies tasks persist to disk and are visible in subsequent process invocations.

**Acceptance Criteria**:
- ✅ Add task 1 via Python process 1; task appears in list
- ✅ Add task 2 via Python process 2; task 1 still exists, task 2 gets ID 2 (not 1)
- ✅ Add task 3 via Python process 3; task 1 and 2 still exist, task 3 gets ID 3
- ✅ List tasks via Python process 4; all 3 tasks visible with correct IDs
- ✅ Update task 1 via Python process 5; change persists in next list
- ✅ Delete task 2 via Python process 6; tasks 1 and 3 remain
- ✅ Complete task 3 via Python process 7; task shows completed=True in next list
- ✅ tasks.json file contains valid JSON array with all tasks
- ✅ Error paths: update/delete nonexistent task raises ValueError
- ✅ File creation: first add creates tasks.json if missing

**File**: Integration test script or manual terminal commands

**Test Procedure**:
```bash
# Clean state
rm tasks.json 2>/dev/null || true

# Process 1: Add task
python -m src add "Buy milk"
# Expected: ✓ Task added: [1] Buy milk — Incomplete

# Process 2: Add task
python -m src add "Write report"
# Expected: ✓ Task added: [2] Write report — Incomplete

# Process 3: List
python -m src list
# Expected:
#   [1] Buy milk — Incomplete
#   [2] Write report — Incomplete
# NOT "No tasks yet"

# Process 4: Update
python -m src update 1 "Buy milk and eggs"
# Expected: ✓ Task updated: [1] Buy milk and eggs — Incomplete

# Process 5: List (verify update persisted)
python -m src list
# Expected: [1] Buy milk and eggs — Incomplete

# Process 6: Complete
python -m src complete 1
# Expected: ✓ Task completed: [1] Buy milk and eggs — Complete

# Process 7: Delete
python -m src delete 2
# Expected: ✓ Task deleted: [2] Write report — Incomplete

# Process 8: List (verify final state)
python -m src list
# Expected: [1] Buy milk and eggs — Complete

# Verify file
cat tasks.json
# Expected: valid JSON with 1 task (id=1) with completed=true
```

---

## Dependency Graph

```
2.1 (to_dict)
  ↓
2.2 (from_dict) → 2.4 (_save_tasks)
  ↓
2.3 (_load_tasks) → 2.6 (_get_task_by_id)
  ↓              ↓
2.5 (_get_next_id)
  ↓
2.7 (all CRUD refactor) → 2.8 (integration test)
```

---

## Summary

| Phase | Task Count | Status | Effort | Notes |
|-------|-----------|--------|--------|-------|
| 1 (Model) | 2 | Definition | 20 min | Serialization methods; pure functions |
| 2 (Service) | 5 | Definition | 75 min | Remove globals; add file I/O; refactor CRUD |
| 3 (Testing) | 1 | Definition | 30 min | Simulate multiple invocations; verify persistence |
| **Total** | **8** | **Definition** | **125 min** | All tasks required for v2 completion |

---

## Exit Criteria

All 8 tasks marked complete when:
1. ✅ Spec v2 approved (link to approval document)
2. ✅ All 8 tasks executed and passing
3. ✅ Integration test shows data persists across 8+ sequential invocations
4. ✅ Code quality: PEP 8, type hints, docstrings, 0 syntax errors
5. ✅ Gate E (Delivery Review) passed with persistent storage verified
