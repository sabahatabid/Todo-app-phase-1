"""Interactive terminal menu for Todo application.

Provides a user-friendly menu-driven interface for managing tasks.
Reuses task service layer from src/ (no business logic in this file).
All data persists to tasks.json via service layer.

Usage:
    python main.py

Dependencies:
    - Standard library only (no external packages)
    - Python 3.13+
"""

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


def clear_screen() -> None:
    """Clear terminal screen (cross-platform).
    
    Attempts to clear terminal on Windows (cls) and Unix/Linux/macOS (clear).
    Fails gracefully if command is not available.
    """
    try:
        os.system("cls" if os.name == "nt" else "clear")
    except Exception:
        pass  # Graceful failure; continue if clear not supported


def display_menu() -> None:
    """Display the main menu with 6 options.
    
    Shows numbered menu items (1-5 for actions, 0 for exit) with emoji icons.
    """
    print("\n" + "━" * 40)
    print("    📝 TODO APPLICATION (MENU UI)")
    print("━" * 40)
    print()
    print("1️⃣  Add Task")
    print("2️⃣  List Tasks")
    print("3️⃣  Update Task")
    print("4️⃣  Mark Task Complete")
    print("5️⃣  Delete Task")
    print("0️⃣  Exit")
    print()


def get_user_choice() -> int:
    """Prompt user to select menu option (0-5).
    
    Validates input is numeric and within valid range.
    Re-prompts on invalid input.
    
    Returns:
        int: Selected option (0-5)
    """
    while True:
        try:
            choice_input = input("Select option (0-5): ").strip()
            choice = int(choice_input)
            
            if 0 <= choice <= 5:
                return choice
            else:
                print("✗ Invalid option. Please enter 0-5.\n")
        except ValueError:
            print("✗ Invalid option. Please enter 0-5.\n")
        except (KeyboardInterrupt, EOFError):
            print("\n👋 Goodbye!")
            sys.exit(0)


def get_safe_int(prompt: str) -> Optional[int]:
    """Safely get integer input from user.
    
    Args:
        prompt: Message to display to user
        
    Returns:
        int if valid integer entered, None otherwise
        
    On invalid input:
        Displays error message and returns None for re-prompting.
    """
    try:
        user_input = input(prompt).strip()
        return int(user_input)
    except ValueError:
        print("✗ Error: Task ID must be a number.\n")
        return None
    except (KeyboardInterrupt, EOFError):
        print("\n👋 Goodbye!")
        sys.exit(0)


def get_safe_string(prompt: str) -> Optional[str]:
    """Safely get non-empty string input from user.
    
    Args:
        prompt: Message to display to user
        
    Returns:
        str (trimmed) if valid string entered, None otherwise
        
    On empty/whitespace input:
        Displays error message and returns None for re-prompting.
    """
    try:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        else:
            print("✗ Error: Task description cannot be empty.\n")
            return None
    except (KeyboardInterrupt, EOFError):
        print("\n👋 Goodbye!")
        sys.exit(0)


def handle_add_task() -> None:
    """Add new task workflow.
    
    Prompts for task title, calls service layer, displays result or error.
    """
    print()
    while True:
        title = get_safe_string("Enter task description: ")
        if title is not None:
            break
    
    try:
        task = add_task(title)
        status = "Complete" if task.completed else "Incomplete"
        print(f"✓ Task added: [{task.id}] {task.title} — {status}\n")
    except ValueError as e:
        print(f"✗ Error: {e}\n")
    except Exception as e:
        print(f"✗ Error: An unexpected error occurred.\n")


def handle_list_tasks() -> None:
    """List all tasks workflow.
    
    Calls service layer, formats and displays each task or shows "No tasks yet".
    """
    print()
    try:
        tasks = list_tasks()
        
        if not tasks:
            print("📭 No tasks yet.\n")
        else:
            for task in tasks:
                status = "Complete" if task.completed else "Incomplete"
                print(f"[{task.id}] {task.title} — {status}")
            print(f"\nFound {len(tasks)} task(s).\n")
        
        input("Press Enter to continue...")
    except Exception as e:
        print(f"✗ Error: An unexpected error occurred.\n")
        input("Press Enter to continue...")


def handle_update_task() -> None:
    """Update task workflow.
    
    Prompts for task ID and new title, calls service layer,
    displays result or error. Re-prompts on validation failure.
    """
    print()
    
    # Get task ID
    while True:
        task_id = get_safe_int("Enter task ID to update: ")
        if task_id is not None:
            break
    
    # Get new title
    while True:
        new_title = get_safe_string("Enter new title: ")
        if new_title is not None:
            break
    
    try:
        task = update_task(task_id, new_title)
        status = "Complete" if task.completed else "Incomplete"
        print(f"✓ Task updated: [{task.id}] {task.title} — {status}\n")
    except ValueError as e:
        print(f"✗ Error: {e}\n")
    except Exception as e:
        print(f"✗ Error: An unexpected error occurred.\n")


def handle_complete_task() -> None:
    """Mark task as complete workflow.
    
    Prompts for task ID, calls service layer, displays result or error.
    Re-prompts on validation failure.
    """
    print()
    
    # Get task ID
    while True:
        task_id = get_safe_int("Enter task ID to mark complete: ")
        if task_id is not None:
            break
    
    try:
        task = complete_task(task_id)
        status = "Complete" if task.completed else "Incomplete"
        print(f"✓ Task completed: [{task.id}] {task.title} — {status}\n")
    except ValueError as e:
        print(f"✗ Error: {e}\n")
    except Exception as e:
        print(f"✗ Error: An unexpected error occurred.\n")


def handle_delete_task() -> None:
    """Delete task workflow.
    
    Prompts for task ID, calls service layer, displays result or error.
    Re-prompts on validation failure.
    """
    print()
    
    # Get task ID
    while True:
        task_id = get_safe_int("Enter task ID to delete: ")
        if task_id is not None:
            break
    
    try:
        task = delete_task(task_id)
        status = "Complete" if task.completed else "Incomplete"
        print(f"✓ Task deleted: [{task.id}] {task.title} — {status}\n")
    except ValueError as e:
        print(f"✗ Error: {e}\n")
    except Exception as e:
        print(f"✗ Error: An unexpected error occurred.\n")


def exit_app() -> None:
    """Display farewell message and exit program cleanly."""
    print("\n👋 Goodbye!\n")
    sys.exit(0)


def main() -> None:
    """Main entry point. Run interactive menu loop until user exits.
    
    Loop:
    1. Display menu
    2. Get user choice (0-5)
    3. Dispatch to action handler
    4. Repeat until user selects exit (0)
    """
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 0:
            exit_app()
        elif choice == 1:
            handle_add_task()
        elif choice == 2:
            handle_list_tasks()
        elif choice == 3:
            handle_update_task()
        elif choice == 4:
            handle_complete_task()
        elif choice == 5:
            handle_delete_task()
        else:
            # Should never reach here (get_user_choice validates 0-5)
            print("✗ Invalid option. Please enter 0-5.\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
