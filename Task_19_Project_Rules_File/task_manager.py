"""Core task management functions for the Student Task Manager."""


def validate_task_title(title):
    """Validate and trim a task title, rejecting empty or non-string inputs."""
    if not isinstance(title, str):
        raise ValueError("Task title must be text.")

    cleaned_title = title.strip()
    if not cleaned_title:
        raise ValueError("Task title cannot be empty.")

    return cleaned_title


def validate_search_query(query):
    """Validate and trim a search term, rejecting empty or non-string inputs."""
    if not isinstance(query, str):
        raise ValueError("Search term must be text.")

    cleaned_query = query.strip()
    if not cleaned_query:
        raise ValueError("Search term cannot be empty.")

    return cleaned_query


def add_task(tasks, title):
    """Validate title and append a new pending task dictionary to tasks."""
    cleaned_title = validate_task_title(title)
    next_id = max((task["id"] for task in tasks), default=0) + 1
    new_task = {
        "id": next_id,
        "title": cleaned_title,
        "completed": False,
    }
    tasks.append(new_task)
    return new_task


def get_all_tasks(tasks):
    """Return a shallow copy of all tasks."""
    return list(tasks)


def complete_task(tasks, task_id):
    """Mark the task matching task_id as completed."""
    if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id < 1:
        raise ValueError("Task ID must be a positive whole number.")

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task

    raise ValueError(f"Task with ID {task_id} was not found.")


def search_tasks(tasks, query):
    """Return tasks whose title contains the case-insensitive search term."""
    cleaned_query = validate_search_query(query).lower()
    return [task for task in tasks if cleaned_query in task["title"].lower()]


def format_tasks(tasks, empty_message="No tasks available yet."):
    """Format a list of tasks as readable lines or return a friendly empty message."""
    if not tasks:
        return empty_message

    lines = []
    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        lines.append(f"{task['id']}. [{status}] {task['title']}")
    return "\n".join(lines)
