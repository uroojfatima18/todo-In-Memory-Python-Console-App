# Task Service
# Business logic for task operations

from src.lib.id_generator import get_next_id, reset_id_generator
from src.models.task import create_task

# In-memory task storage
tasks = []

# Maximum number of tasks allowed (for 2-digit ID format)
MAX_TASKS = 99


def clear_tasks():
    """Clear all tasks (for testing purposes only)."""
    global tasks
    tasks = []
    reset_id_generator()


def get_all_tasks():
    """Return the list of all tasks."""
    return tasks


def find_task_by_id(task_id):
    """
    Find a task by its ID.

    Args:
        task_id: The ID to search for

    Returns:
        dict: The task if found
        None: If no task with that ID exists
    """
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def validate_title(title):
    """
    Validate that a title is non-empty.

    Args:
        title: The title string to validate

    Returns:
        bool: True if title is valid (non-empty, non-whitespace), False otherwise
    """
    if title is None:
        return False
    return bool(title.strip())


def add_task(title, description=""):
    """
    Add a new task to the task list.

    Args:
        title: The task title (required, must be non-empty)
        description: The task description (optional, defaults to empty string)

    Returns:
        dict: The created task if successful
        None: If title validation fails
    """
    global tasks

    # Validate title (US2 requirement)
    if not validate_title(title):
        return None

    # Generate unique ID (US1 requirement)
    task_id = get_next_id()

    # Create and store the task
    task = create_task(
        id=task_id,
        title=title,
        description=description,
        status=False
    )

    tasks.append(task)
    return task



def format_task(task):
    """
    Format a single task dictionary for display.

    Args:
        task: Dictionary with id, title, description, status keys

    Returns:
        str: Formatted string for display
    """
    status_text = "Complete" if task["status"] else "Incomplete"
    return f"[{task['id']}] Title: {task['title']} | Description: {task['description']} | Status: {status_text}"


def format_all_tasks(task_list):
    """
    Format all tasks for display, or return empty message.

    Args:
        task_list: List of task dictionaries

    Returns:
        str: Formatted string with all tasks or empty message
    """
    if not task_list:
        return "No tasks found."
    return "\n".join(format_task(task) for task in task_list)


def update_task(task_id, new_title, new_description):
    """
    Update a task's title and/or description.

    Args:
        task_id: ID of task to update
        new_title: New title, or empty string to skip
        new_description: New description, or empty string to skip

    Returns:
        dict: Updated task on success
        str: Error message on failure
    """
    title_to_update = new_title.strip() if new_title else ""
    desc_to_update = new_description.strip() if new_description else ""

    if not title_to_update and not desc_to_update:
        return "Error: Nothing to update"

    task = find_task_by_id(task_id)
    if task is None:
        return "Error: Task ID not found"

    if title_to_update:
        task["title"] = title_to_update
    if desc_to_update:
        task["description"] = desc_to_update

    return task


def delete_task(task_id):
    """
    Delete a task by ID.

    Args:
        task_id: ID of task to delete

    Returns:
        dict: The deleted task on success
        str: Error message on failure
    """
    global tasks

    task = find_task_by_id(task_id)
    if task is None:
        return "Error: Task ID not found"

    tasks.remove(task)
    return task


def toggle_task_status(task_id):
    """
    Toggle a task's status between Complete and Incomplete.

    Args:
        task_id: ID of task to toggle

    Returns:
        dict: The updated task on success
        str: Error message on failure
    """
    task = find_task_by_id(task_id)
    if task is None:
        return "Error: Task ID not found"

    task["status"] = not task["status"]
    return task


def get_task_counts():
    """
    Return task count statistics.

    Returns:
        tuple: (total, done, pending) counts
    """
    total = len(tasks)
    done = sum(1 for t in tasks if t["status"])
    pending = total - done
    return (total, done, pending)


def can_add_task():
    """
    Check if a new task can be added (task count < MAX_TASKS).

    Returns:
        bool: True if task count is below MAX_TASKS, False otherwise
    """
    return len(tasks) < MAX_TASKS
