# Task Model
# Represents a task with exactly 4 attributes per Constitution Principle I


def create_task(id, title, description="", status=False):
    """
    Create a task dictionary with the required 4 attributes.

    Args:
        id: Auto-incremented integer, unique identifier
        title: Non-empty string describing the task
        description: String providing additional details (defaults to empty)
        status: Boolean where False = incomplete, True = complete

    Returns:
        dict: Task dictionary with id, title, description, status
    """
    return {
        "id": id,
        "title": title,
        "description": description,
        "status": status
    }
