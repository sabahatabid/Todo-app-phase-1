"""Service layer for task operations.

Provides business logic for creating, reading, updating, and deleting tasks.
Tasks are persisted to tasks.json file in the project root.
"""

import json
import os
from src.models.task import Task

# File path for persistent storage
TASKS_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "tasks.json")


def _load_tasks() -> list[Task]:
    """Load all tasks from tasks.json file.
    
    Returns:
        List of Task objects. Returns empty list if file doesn't exist.
    """
    if not os.path.exists(TASKS_FILE):
        return []
    
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [Task.from_dict(task_dict) for task_dict in data]
    except (json.JSONDecodeError, IOError):
        return []


def _save_tasks(tasks: list[Task]) -> None:
    """Save all tasks to tasks.json file.
    
    Args:
        tasks: List of Task objects to persist.
    """
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        task_dicts = [task.to_dict() for task in tasks]
        json.dump(task_dicts, f, indent=2, ensure_ascii=False)


def _get_next_id(tasks: list[Task]) -> int:
    """Calculate next task ID from existing tasks.
    
    Args:
        tasks: List of existing Task objects.
    
    Returns:
        Next ID (max ID + 1, or 1 if no tasks exist).
    """
    if not tasks:
        return 1
    return max(task.id for task in tasks) + 1


def add_task(title: str) -> Task:
    """Create and add a new task.
    
    Args:
        title: Task description (string).
    
    Returns:
        Task object created with auto-generated ID and default completed=False.
    
    Raises:
        ValueError: If title is empty.
    """
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty.")
    
    tasks = _load_tasks()
    next_id = _get_next_id(tasks)
    task = Task(task_id=next_id, title=title.strip(), completed=False)
    tasks.append(task)
    _save_tasks(tasks)
    
    return task


def list_tasks() -> list[Task]:
    """Retrieve all tasks from persistent storage.
    
    Returns:
        List of all Task objects. Returns empty list if no tasks exist.
    """
    return _load_tasks()


def _get_task_by_id(task_id: int, tasks: list[Task]) -> Task | None:
    """Find a task by ID (internal helper).
    
    Args:
        task_id: Task ID to search for.
        tasks: List of tasks to search in.
    
    Returns:
        Task object if found; None if not found.
    """
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def update_task(task_id: int, new_title: str) -> Task:
    """Update a task's title and persist to storage.
    
    Args:
        task_id: ID of task to update.
        new_title: New title for the task.
    
    Returns:
        Updated Task object.
    
    Raises:
        ValueError: If task ID not found or title is empty.
    """
    tasks = _load_tasks()
    task = _get_task_by_id(task_id, tasks)
    
    if task is None:
        raise ValueError(f"Task ID {task_id} not found.")
    
    if not new_title or not new_title.strip():
        raise ValueError("Task title cannot be empty.")
    
    task.title = new_title.strip()
    _save_tasks(tasks)
    return task


def delete_task(task_id: int) -> Task:
    """Delete a task by ID and persist to storage.
    
    Args:
        task_id: ID of task to delete.
    
    Returns:
        Deleted Task object.
    
    Raises:
        ValueError: If task ID not found.
    """
    tasks = _load_tasks()
    task = _get_task_by_id(task_id, tasks)
    
    if task is None:
        raise ValueError(f"Task ID {task_id} not found.")
    
    tasks.remove(task)
    _save_tasks(tasks)
    return task


def complete_task(task_id: int) -> Task:
    """Mark a task as complete and persist to storage.
    
    Args:
        task_id: ID of task to mark complete.
    
    Returns:
        Updated Task object.
    
    Raises:
        ValueError: If task ID not found.
    
    Note:
        Idempotent: if task is already complete, no error raised.
    """
    tasks = _load_tasks()
    task = _get_task_by_id(task_id, tasks)
    
    if task is None:
        raise ValueError(f"Task ID {task_id} not found.")
    
    task.completed = True
    _save_tasks(tasks)
    return task
