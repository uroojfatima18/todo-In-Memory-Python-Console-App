# src/cli/main.py
"""Main CLI module with box-style menu UI."""

from src.services.task_service import (
    add_task,
    get_all_tasks,
    update_task,
    delete_task,
    toggle_task_status,
    get_task_counts,
    can_add_task,
)
from src.cli.ui.colors import init_colors
from src.cli.ui.menu import render_menu, render_help
from src.cli.ui.table import render_task_table
from src.cli.ui.prompts import (
    get_menu_choice,
    get_input_with_prompt,
    print_success,
    print_error,
)


def handle_add_command_interactive():
    """Handle the Add Task command with boxed prompts."""
    # Check task limit
    if not can_add_task():
        print_error("Maximum task limit (99) reached. Delete a task first.")
        return

    # Get title with boxed prompt
    title = get_input_with_prompt("Enter task title:")
    if title is None:  # EOF/interrupt
        return

    if not title:
        print_error("Title cannot be empty")
        return

    # Get description with boxed prompt
    description = get_input_with_prompt("Enter task description (optional):")
    if description is None:  # EOF/interrupt
        description = ""

    task = add_task(title, description)
    if task:
        print_success(f"Task added: [{task['id']:02d}] {task['title']}")
    else:
        print_error("Failed to add task")


def handle_view_command():
    """Handle the View Tasks command with boxed table."""
    tasks = get_all_tasks()
    print(render_task_table(tasks))


def handle_update_command():
    """Handle the Update Task command with boxed prompts."""
    # Get task ID
    task_id_str = get_input_with_prompt("Enter task ID to update:")
    if task_id_str is None:
        return

    try:
        task_id = int(task_id_str)
    except ValueError:
        print_error("Invalid task ID")
        return

    # Get new title
    title = get_input_with_prompt("Enter new title (leave blank to skip):")
    if title is None:
        title = ""

    # Get new description
    description = get_input_with_prompt("Enter new description (leave blank to skip):")
    if description is None:
        description = ""

    if not title and not description:
        print_error("Nothing to update - both fields empty")
        return

    result = update_task(task_id, title, description)
    if isinstance(result, str):  # Error message
        print_error(result.replace("Error: ", ""))
    else:
        print_success(f"Task [{task_id:02d}] updated successfully")


def handle_delete_command():
    """Handle the Delete Task command with boxed prompts."""
    task_id_str = get_input_with_prompt("Enter task ID to delete:")
    if task_id_str is None:
        return

    try:
        task_id = int(task_id_str)
    except ValueError:
        print_error("Invalid task ID")
        return

    result = delete_task(task_id)
    if isinstance(result, str):  # Error message
        print_error(result.replace("Error: ", ""))
    else:
        print_success(f"Task [{task_id:02d}] deleted successfully")


def handle_complete_command():
    """Handle the Mark Complete command with boxed prompts."""
    task_id_str = get_input_with_prompt("Enter task ID to toggle complete/incomplete:")
    if task_id_str is None:
        return

    try:
        task_id = int(task_id_str)
    except ValueError:
        print_error("Invalid task ID")
        return

    result = toggle_task_status(task_id)
    if isinstance(result, str):  # Error message
        print_error(result.replace("Error: ", ""))
    else:
        status = "complete" if result["status"] else "incomplete"
        print_success(f"Task [{task_id:02d}] marked as {status}")


def handle_help_command():
    """Handle the Help command."""
    print(render_help())


def display_menu():
    """Display the main menu with current task counts."""
    total, done, pending = get_task_counts()
    print(render_menu(total, done, pending))


def main():
    """Main application loop with box-style menu UI."""
    # Initialize ANSI colors for Windows compatibility
    init_colors()

    while True:
        try:
            # Display menu
            display_menu()

            # Get user choice
            choice = get_menu_choice()

            # Process choice
            if choice == 1:
                handle_add_command_interactive()
            elif choice == 2:
                handle_view_command()
            elif choice == 3:
                handle_complete_command()
            elif choice == 4:
                handle_update_command()
            elif choice == 5:
                handle_delete_command()
            elif choice == 6:
                handle_help_command()
            elif choice == 7:
                print_success("Goodbye!")
                break

            # Pause before showing menu again
            print()  # Empty line for spacing

        except EOFError:
            print()
            print_success("Goodbye!")
            break
        except KeyboardInterrupt:
            print()
            print_success("Goodbye!")
            break


if __name__ == "__main__":
    main()
