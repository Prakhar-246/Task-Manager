"""
storage.py
Handles reading from and writing to the JSON database file.
"""

import json
from pathlib import Path

DATABASE_FILE = "task_manager.json"


def load_data(database: str = DATABASE_FILE) -> dict:
    """Load task data from the JSON database file. Returns an empty
    task list structure if the file doesn't exist or is empty."""
    path = Path(database)
    if path.exists():
        content = path.read_text()
        if content:
            return json.loads(content)
    return {"tasks": []}


def save_data(data: dict, database: str = DATABASE_FILE) -> None:
    """Persist task data to the JSON database file."""
    with open(database, "w") as fs:
        json.dump(data, fs, indent=4)
