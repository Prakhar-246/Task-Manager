"""
app.py
Streamlit UI for the Task Manager.

Run with:
    streamlit run app.py
"""

import streamlit as st
import pandas as pd

import task_manager as tm
from storage import load_data

DATABASE_FILE = "task_manager.json"

st.set_page_config(page_title="Task Manager", page_icon="✅", layout="wide")


# ----------------------------------------------------------------------
# Data loading (cached in session_state so all tabs see the same state)
# ----------------------------------------------------------------------
def get_data() -> dict:
    if "data" not in st.session_state:
        st.session_state.data = load_data(DATABASE_FILE)
    return st.session_state.data


def refresh_data():
    st.session_state.data = load_data(DATABASE_FILE)


# ----------------------------------------------------------------------
# UI sections
# ----------------------------------------------------------------------
def status_badge(status: str) -> str:
    colors = {
        tm.STATUS_TODO: "🟡",
        tm.STATUS_IN_PROGRESS: "🔵",
        tm.STATUS_COMPLETED: "🟢",
    }
    return f"{colors.get(status, '⚪')} {status}"


def render_dashboard(data: dict):
    st.subheader("Overview")
    tasks = tm.get_all_tasks(data)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Tasks", len(tasks))
    col2.metric("Todo", len(tm.list_tasks_by_status(data, tm.STATUS_TODO)))
    col3.metric("In-Progress", len(tm.list_tasks_by_status(data, tm.STATUS_IN_PROGRESS)))
    col4.metric("Completed", len(tm.list_tasks_by_status(data, tm.STATUS_COMPLETED)))

    if tasks:
        df = pd.DataFrame(tasks)
        df["status"] = df["status"].apply(status_badge)
        st.dataframe(
            df[["id", "name", "description", "status", "creation_time", "updation_time"]],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No tasks yet. Add one from the 'Add Task' tab.")


def render_add_task(data: dict):
    st.subheader("Add a New Task")
    with st.form("add_task_form", clear_on_submit=True):
        task_id = st.text_input("Task ID *", placeholder="e.g. T-001")
        name = st.text_input("Task Name *", placeholder="e.g. Write report")
        description = st.text_area("Description", placeholder="Short description...")
        submitted = st.form_submit_button("Add Task", type="primary")

        if submitted:
            if not task_id or not name:
                st.error("Task ID and Name are required.")
            else:
                try:
                    tm.add_task(data, task_id.strip(), name.strip(), description.strip())
                    st.success(f"Task '{name}' added successfully!")
                    refresh_data()
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))


def render_update_task(data: dict):
    st.subheader("Update a Task")
    tasks = tm.get_all_tasks(data)
    if not tasks:
        st.info("No tasks available to update.")
        return

    options = {f"{t['id']} - {t['name']}": t["id"] for t in tasks}
    selected_label = st.selectbox("Select a task", list(options.keys()))
    task_id = options[selected_label]
    task = tm.find_task(data, task_id)

    with st.form("update_task_form"):
        name = st.text_input("Name", value=task["name"])
        description = st.text_area("Description", value=task["description"])
        status = st.selectbox(
            "Status", tm.ALL_STATUSES, index=tm.ALL_STATUSES.index(task["status"])
        )
        submitted = st.form_submit_button("Save Changes", type="primary")

        if submitted:
            try:
                tm.update_task(
                    data,
                    task_id,
                    name=name.strip(),
                    description=description.strip(),
                    status=status,
                )
                st.success("Task updated successfully!")
                refresh_data()
                st.rerun()
            except ValueError as e:
                st.error(str(e))


def render_delete_task(data: dict):
    st.subheader("Delete a Task")
    tasks = tm.get_all_tasks(data)
    if not tasks:
        st.info("No tasks available to delete.")
        return

    options = {f"{t['id']} - {t['name']}": t["id"] for t in tasks}
    selected_label = st.selectbox("Select a task to delete", list(options.keys()))
    task_id = options[selected_label]

    st.warning(f"This will permanently delete task '{selected_label}'.")
    if st.button("Delete Task", type="primary"):
        try:
            tm.delete_task(data, task_id)
            st.success("Task deleted successfully!")
            refresh_data()
            st.rerun()
        except ValueError as e:
            st.error(str(e))


def render_filter_by_status(data: dict):
    st.subheader("Tasks by Status")
    status = st.radio("Choose a status", tm.ALL_STATUSES, horizontal=True)
    filtered = tm.list_tasks_by_status(data, status)

    if filtered:
        df = pd.DataFrame(filtered)
        st.dataframe(
            df[["id", "name", "description", "creation_time", "updation_time"]],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info(f"No tasks with status '{status}'.")


# ----------------------------------------------------------------------
# Main app layout
# ----------------------------------------------------------------------
def main():
    st.title("✅ Task Manager")
    st.caption("A simple, modular task manager built with Streamlit.")

    data = get_data()

    tabs = st.tabs(
        ["📊 Dashboard", "➕ Add Task", "✏️ Update Task", "🗑️ Delete Task", "🔍 Filter by Status"]
    )

    with tabs[0]:
        render_dashboard(data)
    with tabs[1]:
        render_add_task(data)
    with tabs[2]:
        render_update_task(data)
    with tabs[3]:
        render_delete_task(data)
    with tabs[4]:
        render_filter_by_status(data)


if __name__ == "__main__":
    main()
