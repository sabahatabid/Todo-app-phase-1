# Implementation Plan v2: Persistent Storage

**Document ID**: PLAN-v2  
**Version**: 2.0  
**Status**: Complete  
**Related**: [Spec v2](spec.md), [Tasks v2](tasks.md)  
**Change Log**: Updated from v1 to add file-based persistence with JSON storage.

---

## 1. Overview

This plan details the 3-module architecture for v2 with persistent JSON file storage. Addresses data loss issue where tasks disappeared on subsequent CLI invocations. Maintains identical CLI API; only internal implementation changes.

**Key Change from v1**: Replaces in-memory-only storage with load-persist pattern using `tasks.json` file in project root.

---

## 2. Scope and Success Criteria

### In Scope:
- Persistent JSON file storage (tasks.json in project root)
- Updated Task model with serialization/deserialization (to_dict / from_dict)
- Refactored service layer with file I/O helpers and load-modify-save pattern
- Backward compatibility: CLI commands unchanged, service API unchanged
- Atomic writes: each operation loads, modifies, saves complete task list

### Out of Scope:
- Database migration (JSON file sufficient for task scope)
- Concurrent access handling (single-file model, single-process assumption)
- Task history or undo (not in scope)
- Migration utilities from v1 (manual delete tasks.json if exists)

### Success Criteria:
1. Tasks persist to tasks.json after every mutation
2. Multiple sequential CLI invocations see consistent task state
3. Task IDs increment correctly across invocations (1, 2, 3; not 1, 1, 1)
4. File I/O errors handled gracefully (missing file → empty list)
5. Backward compatible: all 5 commands work identically to end-user
6. Code quality: PEP 8, type hints, docstrings, no unused imports

---

## 3. Architecture Overview

### 3.1 Module Responsibilities

#### src/models/task.py (Enhanced)
**Purpose**: Task data model with serialization support.

**Key Changes**:
- Add `to_dict() -> dict`: Converts Task instance to JSON-serializable dictionary
  - Returns: `{"id": int, "title": str, "completed": bool}`
- Add `@staticmethod from_dict(data: dict) -> Task`: Creates Task from deserialized dict
  - Handles missing `completed` field with default `False`

**Backward Compatibility**: Existing `__init__()`, `__repr__()` unchanged.

#### src/services/task_service.py (Refactored)
**Purpose**: Business logic and persistence layer.

**Key Changes**:
- **Remove**: Module-level globals `_tasks: list[Task]` and `_next_id: int`
- **Add**: File I/O helpers:
  - `_load_tasks() -> list[Task]`: Load from tasks.json; return [] if missing
  - `_save_tasks(tasks: list[Task]) -> None`: Atomic write to tasks.json
  - `_get_next_id(tasks: list[Task]) -> int`: Calculate max_id + 1 from tasks
- **Update**: All 6 CRUD functions to load-modify-save pattern:
  - `add_task(title)`: load → create → append → save → return
  - `list_tasks()`: load → return
  - `update_task(id, title)`: load → find → modify → save → return
  - `delete_task(id)`: load → find → remove → save → return
  - `complete_task(id)`: load → find → set completed → save → return
  - `_get_task_by_id(id, tasks)`: Now accepts tasks list as parameter (no global access)

**File Location**: `tasks.json` at project root (`c:\Todo app\tasks.json`)

**JSON Format**:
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

**Error Handling**:
- Missing file: Return empty list (file created on first add_task)
- Corrupt JSON: Catch JSONDecodeError, return empty list, log would be warning (no logging in scope)
- File I/O errors: Raise caught exception or return empty list (graceful degradation)

#### src/cli/main.py (Unchanged)
**Purpose**: CLI interface.

**No Changes**: Service API identical; commands work identically end-to-user.

---

## 4. Data Flow

### Add Task Sequence:
```
CLI: python -m src add "Buy milk"
  ↓
main.py: _handle_add("Buy milk")
  ↓
service.py: add_task("Buy milk")
  1. _load_tasks() → reads tasks.json (or [])
  2. _get_next_id(tasks) → max_id + 1
  3. Task(task_id, "Buy milk", False)
  4. tasks.append(new_task)
  5. _save_tasks(tasks) → writes tasks.json
  ↓
main.py: display "✓ Task added: [1] Buy milk — Incomplete"
  ↓
File System: tasks.json updated with task entry
```

### List Tasks Sequence:
```
CLI: python -m src list
  ↓
main.py: _handle_list()
  ↓
service.py: list_tasks()
  1. _load_tasks() → reads tasks.json
  ↓
main.py: display all tasks or "No tasks yet"
```

### Update/Delete/Complete Sequence:
Similar to Add; load → find → modify → save → return.

---

## 5. Key Decisions and Rationale

| Decision | Rationale | Trade-off |
|----------|-----------|-----------|
| JSON file (not database) | Simplicity for beginner app; no dependency overhead | Limited to single process; no concurrent writes |
| Load-modify-save pattern | Atomic at application level; simple error handling | Inefficient for large datasets (not concern for todo app) |
| No global state | Stateless pattern; easier testing; avoids process-lifetime bugs | Slightly more parameter passing in functions |
| File at project root | Predictable location; no config files needed | Requires project structure assumption |

---

## 6. Implementation Sequence

### Phase 1: Task Model Enhancement (1 task)
- [ ] Add `to_dict()` and `from_dict()` methods to Task class
  - Accept Criteria: Both methods reverse each other; `from_dict(to_dict(task)) == task`

### Phase 2: Service Layer Refactor (3 tasks)
- [ ] Add file I/O helpers: `_load_tasks()`, `_save_tasks()`, `_get_next_id()`
- [ ] Update `_get_task_by_id()` signature to accept tasks list
- [ ] Refactor all 6 CRUD functions to load-modify-save pattern
  - Accept Criteria: Each function calls _load_tasks, _save_tasks; all tests pass

### Phase 3: Testing (1 task)
- [ ] Integration test: add → save → separate process load → verify persistence
- [ ] Verify task IDs increment correctly (1, 2, 3; not 1, 1, 1)
- [ ] Test error paths: update/delete missing task → ValueError raised
- [ ] Test file creation: add task with empty tasks.json → file created

### Phase 4: Validation (1 task)
- [ ] Code quality: PEP 8 compliance, type hints, docstrings
- [ ] Gate E review: all deliverables present, tests passing

---

## 7. Non-Functional Requirements (NFRs)

### Performance:
- Task I/O: < 100ms per operation (JSON parse/serialize for small lists)
- No optimization required for scope (< 100 tasks expected)

### Reliability:
- File corruption recovery: Gracefully return empty list; user can restart
- Atomic writes: Full task list persisted after every mutation (no partial writes)

### Security:
- No secrets in tasks.json
- File permissions: Standard OS defaults (no explicit mode set)

### Compatibility:
- Python 3.13+ (per constitution)
- Cross-platform: pathlib or os.path for file handling
- Backward compatible: CLI and service API unchanged

---

## 8. Risk Analysis

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| File corruption during write | Low | High: data loss | Atomic overwrite; minimal data surface |
| Concurrent writes (shared tasks.json) | Very Low | High: inconsistency | Not in scope; assume single-process |
| File permissions (read-only dir) | Very Low | Medium: failure | Fail fast with ValueError; user moves project |

---

## 9. Acceptance Criteria

### Module-Level:
- ✅ Task model: `to_dict()` and `from_dict()` work bidirectionally
- ✅ Service layer: All functions load before operate, save after mutate
- ✅ CLI layer: Commands produce identical user experience to v1

### Integration-Level:
- ✅ Add task persists to tasks.json; appears in list on next invocation
- ✅ Multiple adds increment IDs correctly (1, 2, 3; not 1, 1, 1)
- ✅ Update/delete/complete operations persist across invocations
- ✅ Empty project root with no tasks.json: first add creates file
- ✅ Error handling: update/delete missing task raises ValueError
- ✅ Code quality: PEP 8, type hints on all functions, docstrings present

### System-Level:
- ✅ All 5 commands functional (no API changes)
- ✅ Syntax validation: 0 errors in all modules
- ✅ Tests: 100% pass rate for integration scenarios

---

## 10. Follow-ups

1. **Backup Strategy**: User could manually copy tasks.json for backup (not in v2)
2. **Export Feature**: Future enhancement to export tasks as CSV (not in v2)
3. **Data Validation**: Add schema validation for tasks.json (v3 candidate)

---

## 11. Out-of-Scope Explicitly

- Database migration tools
- Concurrent write handling
- Task history or undo
- Scheduled backups
- Cloud sync
- User accounts or permissions
