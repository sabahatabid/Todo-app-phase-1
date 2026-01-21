# Todo Application

A beginner-friendly command-line todo application that manages tasks entirely in memory.

## Overview

This todo application provides a simple CLI for creating, viewing, updating, deleting, and marking tasks as complete. All tasks are stored in memory only and exist only for the duration of the application's runtime.

## Installation

### Prerequisites
- Python 3.13 or higher
- UV (modern Python package manager)

### Setup

1. Clone or navigate to the project directory:
```bash
cd c:\Todo app
```

2. Install the application using UV:
```bash
uv sync
```

## Running the Application

Use Python to run the application:

```bash
python -m src <command> [arguments]
```

Or with UV:

```bash
uv run -m src <command> [arguments]
```

## Usage Guide

### Available Commands

#### Add a Task
Create a new task with a title.

```bash
uv run -m src.cli.main add "Buy milk"
```

Output:
```
✓ Task added: [1] Buy milk — Incomplete
```

**Error case** - Empty title:
```bash
uv run -m src.cli.main add ""
Error: Task title cannot be empty.
```

---

#### List All Tasks
Display all tasks with their IDs and completion status.

```bash
uv run -m src.cli.main list
```

Output (with tasks):
```
[1] Buy milk — Incomplete
[2] Write report — Complete
[3] Call dentist — Incomplete
```

Output (no tasks):
```
No tasks yet. Use 'add <title>' to create one.
```

---

#### Update a Task
Change the title of an existing task by ID.

```bash
uv run -m src.cli.main update 1 "Buy milk and eggs"
```

Output:
```
✓ Task updated: [1] Buy milk and eggs — Incomplete
```

**Error cases**:
```bash
uv run -m src.cli.main update 99 "New title"
Error: Task ID 99 not found.

uv run -m src.cli.main update abc "New title"
Error: Task ID must be a number.

uv run -m src.cli.main update 1
Error: Missing arguments. Usage: update <id> <new_title>
```

---

#### Delete a Task
Remove a task by ID.

```bash
uv run -m src.cli.main delete 2
```

Output:
```
✓ Task deleted: [2] Write report — Complete
```

**Error cases**:
```bash
uv run -m src.cli.main delete 99
Error: Task ID 99 not found.

uv run -m src.cli.main delete abc
Error: Task ID must be a number.
```

---

#### Mark a Task as Complete
Set a task's completion status to "Complete" by ID.

```bash
uv run -m src.cli.main complete 1
```

Output:
```
✓ Task completed: [1] Buy milk and eggs — Complete
```

**Error cases**:
```bash
uv run -m src.cli.main complete 99
Error: Task ID 99 not found.

uv run -m src.cli.main complete abc
Error: Task ID must be a number.
```

**Idempotent** - Completing an already-complete task:
```bash
uv run -m src.cli.main complete 1
✓ Task completed: [1] Buy milk and eggs — Complete
```

---

#### Display Help
View all available commands and usage.

```bash
uv run -m src.cli.main help
```

Output:
```
Usage: todo <command> [arguments]

Commands:
  add <title>           Add a new task with the given title
  list                  Display all tasks with their IDs and status
  update <id> <title>   Update the title of a task by ID
  delete <id>           Delete a task by ID
  complete <id>         Mark a task as complete by ID
  help                  Show this help message

Examples:
  todo add "Buy groceries"
  todo list
  todo update 1 "Buy milk and eggs"
  todo complete 1
  todo delete 1
```

## Example Workflow

```bash
# Add some tasks
python -m src add "Buy milk"
python -m src add "Write report"
python -m src add "Call dentist"

# View all tasks
python -m src list

# Update a task
python -m src update 1 "Buy milk and eggs"

# Mark a task as complete
python -m src complete 2

# View updated list
python -m src list

# Delete a task
python -m src delete 3

# View final list
python -m src list
```

## Project Structure

```
src/
├── __init__.py                  Package initialization
├── models/
│   ├── __init__.py             Models package init
│   └── task.py                 Task data model
├── services/
│   ├── __init__.py             Services package init
│   └── task_service.py         Business logic for task operations
└── cli/
    ├── __init__.py             CLI package init
    └── main.py                 Command-line interface entry point

specs/
├── v1/
│   ├── spec.md                 Functional specification
│   ├── plan.md                 Implementation plan
│   └── tasks.md                Task ledger

README.md                        This file
pyproject.toml                   Project configuration
CONSTITUTION.md                  Project governance
CLAUDE.md                        Claude Code documentation
```

## Module Overview

### `src/models/task.py`
Defines the `Task` class with attributes:
- `id`: Unique auto-incremented integer identifier
- `title`: Task description string
- `completed`: Boolean completion status (default: False)

The `Task.__repr__()` method formats output as: `[ID] Title — Status`

### `src/services/task_service.py`
Implements business logic for all task operations:
- `add_task(title)`: Create a new task with auto-generated ID
- `list_tasks()`: Retrieve all tasks
- `update_task(task_id, new_title)`: Modify a task's title
- `delete_task(task_id)`: Remove a task by ID
- `complete_task(task_id)`: Mark a task as complete

All state is in-memory; data exists only during runtime.

### `src/cli/main.py`
Provides the command-line interface:
- Parses user commands from command-line arguments
- Delegates to service functions
- Formats and displays results
- Handles errors gracefully without stack traces

## Requirements

- **Language**: Python 3.13+
- **Environment Manager**: UV
- **External Dependencies**: None (no external packages required)
- **Data Storage**: In-memory only (no files or databases)

## Features

✅ **Add Task**: Create tasks with auto-generated IDs  
✅ **View Tasks**: Display all tasks in a clean format  
✅ **Update Task**: Modify task titles  
✅ **Delete Task**: Remove tasks by ID  
✅ **Mark Complete**: Set task completion status  
✅ **Error Handling**: Clear, user-friendly error messages  
✅ **Help Command**: Built-in usage guide  

## Out of Scope (v1)

- File/database persistence
- Task metadata (due dates, priorities, tags)
- Advanced CLI features (tab completion, interactive mode)
- Multi-user support
- Undo/Redo functionality
- Import/Export formats

## License

MIT

---

**Documentation References**:
- [Specification](specs/v1/spec.md)
- [Implementation Plan](specs/v1/plan.md)
- [Task Ledger](specs/v1/tasks.md)
- [Constitution](CONSTITUTION.md)
- [Claude Code Documentation](CLAUDE.md)
