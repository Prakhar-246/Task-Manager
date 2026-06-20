# ✅ Task Manager (Streamlit)

A simple, modular task manager with a Streamlit web UI and a JSON file as the data store. Add, update, delete, and filter tasks through a clean tabbed interface.
Project url : https://roadmap.sh/projects/task-tracker
## Features


- 📊 **Dashboard** — overview metrics and a table of all tasks
- ➕ **Add Task** — create tasks with a unique ID, name, and description
- ✏️ **Update Task** — edit name, description, or status (Todo / In-Progress / Completed)
- 🗑️ **Delete Task** — remove a task by selecting it from a dropdown
- 🔍 **Filter by Status** — view tasks grouped by their current status
- Data is persisted locally to `task_manager.json`

## Project Structure

```
task_manager_app/
├── app.py             # Streamlit UI (entry point)
├── task_manager.py     # Core task logic (add/update/delete/list) — UI-agnostic
├── storage.py          # JSON load/save helpers
├── requirements.txt    # Python dependencies
└── task_manager.json   # Auto-created on first run (data store)
```

The app is split into layers so the core logic can be reused or tested independently of the UI:

- **`storage.py`** — reading/writing the JSON database
- **`task_manager.py`** — pure functions implementing task operations (no `input()`/`print()`)
- **`app.py`** — Streamlit pages that call into `task_manager.py`

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

## Data Model

Each task is stored as a JSON object:

```json
{
    "id": "T-001",
    "name": "Write report",
    "description": "Draft the Q3 summary report",
    "status": "Todo",
    "creation_time": "2026-06-20 08:00:00.000000",
    "updation_time": 0
}
```

## Roadmap / Ideas

- [ ] Edit tasks inline in the dashboard table
- [ ] Due dates and reminders
- [ ] Task priority levels
- [ ] Search/sort tasks
- [ ] Switch storage backend to SQLite

## License

MIT — feel free to use and modify.
