"""
task_manager.py
Core task operations as pure functions on the in-memory data structure.
No input()/print() here - this module is UI-agnostic so it can be reused
by the CLI, the Streamlit app, or any other interface.
"""

from datetime import datetime
from typing import Optional

from storage import load_data, save_data

STATUS_TODO = "Todo"
STATUS_IN_PROGRESS = "In-Progress"
STATUS_COMPLETED = "Completed"
ALL_STATUSES = [STATUS_TODO, STATUS_IN_PROGRESS, STATUS_COMPLETED]


def _now() -> str:
    return str(datetime.now())


def get_all_tasks(data: dict) -> list:
    return data.get("tasks", [])


def find_task(data: dict, task_id: str) -> Optional[dict]:
    for task in data["tasks"]:
        if task["id"] == task_id:
            return task
    return None


def task_id_exists(data: dict, task_id: str) -> bool:
    return find_task(data, task_id) is not None


def add_task(data: dict, task_id: str, name: str, description: str) -> dict:
    """Add a new task. Raises ValueError if the id is already in use."""
    if task_id_exists(data, task_id):
        raise ValueError(f"Task id '{task_id}' already exists.")

    task = {
        "id": task_id,
        "description": description,
        "name": name,
        "status": STATUS_TODO,
        "creation_time": _now(),
        "updation_time": 0,
    }
    data["tasks"].append(task)
    save_data(data)
    return task


def update_task(
    data: dict,
    task_id: str,
    name: Optional[str] = None,
    description: Optional[str] = None,
    status: Optional[str] = None,
) -> dict:
    """Update one or more fields of a task. Raises ValueError if not found
    or if status is invalid."""
    task = find_task(data, task_id)
    if task is None:
        raise ValueError(f"Task id '{task_id}' not found.")

    if status is not None and status not in ALL_STATUSES:
        raise ValueError(f"Invalid status '{status}'.")

    changed = False
    if name:
        task["name"] = name
        changed = True
    if description:
        task["description"] = description
        changed = True
    if status:
        task["status"] = status
        changed = True

    if changed:
        task["updation_time"] = _now()
        save_data(data)

    return task


def delete_task(data: dict, task_id: str) -> dict:
    """Delete a task by id. Raises ValueError if not found."""
    task = find_task(data, task_id)
    if task is None:
        raise ValueError(f"Task id '{task_id}' not found.")
    data["tasks"].remove(task)
    save_data(data)
    return task


def list_tasks_by_status(data: dict, status: str) -> list:
    if status not in ALL_STATUSES:
        raise ValueError(f"Invalid status '{status}'.")
    return [t for t in data["tasks"] if t["status"] == status]


def reload(database: str = "task_manager.json") -> dict:
    return load_data(database)
