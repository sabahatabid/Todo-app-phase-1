"""CLI interface for the todo application.

Provides command-line interface for interacting with tasks.
Parses user commands and delegates to service layer.
"""

import sys
from src.services import add_task, list_tasks, update_task, delete_task, complete_task


def _display_help() -> None:
    """Display help message with all available commands."""
    help_text = """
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
"""
    print(help_text.strip())


def _handle_add(args: list[str]) -> None:
    """Handle 'add' command.
    
    Args:
        args: Command arguments (remaining args after 'add').
    """
    if len(args) < 1:
        print("Error: Missing task title. Usage: add <title>")
        return
    
    title = " ".join(args)
    try:
        task = add_task(title)
        print(f"✓ Task added: {task}")
    except ValueError as e:
        print(f"Error: {e}")


def _handle_list(args: list[str]) -> None:
    """Handle 'list' command.
    
    Args:
        args: Command arguments (should be empty).
    """
    tasks = list_tasks()
    if not tasks:
        print("No tasks yet. Use 'add <title>' to create one.")
    else:
        for task in tasks:
            print(task)


def _handle_update(args: list[str]) -> None:
    """Handle 'update' command.
    
    Args:
        args: Command arguments (ID and new title).
    """
    if len(args) < 2:
        print("Error: Missing arguments. Usage: update <id> <new_title>")
        return
    
    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Task ID must be a number.")
        return
    
    new_title = " ".join(args[1:])
    try:
        task = update_task(task_id, new_title)
        print(f"✓ Task updated: {task}")
    except ValueError as e:
        print(f"Error: {e}")


def _handle_delete(args: list[str]) -> None:
    """Handle 'delete' command.
    
    Args:
        args: Command arguments (task ID).
    """
    if len(args) < 1:
        print("Error: Missing task ID. Usage: delete <id>")
        return
    
    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Task ID must be a number.")
        return
    
    try:
        task = delete_task(task_id)
        print(f"✓ Task deleted: {task}")
    except ValueError as e:
        print(f"Error: {e}")


def _handle_complete(args: list[str]) -> None:
    """Handle 'complete' command.
    
    Args:
        args: Command arguments (task ID).
    """
    if len(args) < 1:
        print("Error: Missing task ID. Usage: complete <id>")
        return
    
    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Task ID must be a number.")
        return
    
    try:
        task = complete_task(task_id)
        print(f"✓ Task completed: {task}")
    except ValueError as e:
        print(f"Error: {e}")


def main() -> None:
    """Parse command-line arguments and execute the corresponding task operation.
    
    Entry point for the CLI application.
    """
    if len(sys.argv) < 2:
        print("Error: No command provided. Use 'help' for usage.")
        return
    
    command = sys.argv[1]
    args = sys.argv[2:]
    
    try:
        if command == "add":
            _handle_add(args)
        elif command == "list":
            _handle_list(args)
        elif command == "update":
            _handle_update(args)
        elif command == "delete":
            _handle_delete(args)
        elif command == "complete":
            _handle_complete(args)
        elif command == "help":
            _display_help()
        else:
            print(f"Error: Unknown command '{command}'. Use 'help' for usage.")
    except Exception as e:
        print("Error: An unexpected error occurred. Please try again.")


if __name__ == "__main__":
    main()
