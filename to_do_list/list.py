import streamlit as st

# Title
st.title("📝 To-Do List App")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Function to add task
def add_task():
    task = st.session_state.new_task.strip()
    if task:
        st.session_state.tasks.append({"task": task, "done": False})
        st.session_state.new_task = ""

# Input box
st.text_input("Enter a new task", key="new_task")

# Add button
st.button("Add Task", on_click=add_task)

st.write("---")

# Display tasks
st.subheader("Your Tasks")

if len(st.session_state.tasks) == 0:
    st.info("No tasks added yet.")
else:
    remove_index = None

    for i, task in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([4, 1])

        with col1:
            done = st.checkbox(
                task["task"],
                value=task["done"],
                key=f"task_{i}"
            )
            st.session_state.tasks[i]["done"] = done

        with col2:
            if st.button("Delete", key=f"delete_{i}"):
                remove_index = i

    if remove_index is not None:
        st.session_state.tasks.pop(remove_index)
        st.rerun()