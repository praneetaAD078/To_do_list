import json
import ipywidgets as widgets
from IPython.display import display, clear_output
from datetime import datetime

# File to store tasks
TASKS_FILE = "tasks.json"

def load_tasks():
    try:
        with open(TASKS_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks():
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def update_task_list():
    clear_output()
    display(task_entry, category_dropdown, due_date_picker, add_button, task_listbox, complete_button, delete_button)
    task_listbox.options = [f"{'✓' if task['completed'] else '✗'} {task['task']} ({task.get('category', 'Uncategorized')}, Due: {task.get('due_date', 'No Due Date')})" for task in tasks]

def add_task(_):
    task_text = task_entry.value.strip()
    category = category_dropdown.value
    due_date = due_date_picker.value.strftime("%Y-%m-%d") if due_date_picker.value else "No Due Date"

    if task_text:
        tasks.append({"task": task_text, "category": category, "due_date": due_date, "completed": False})
        save_tasks()
        task_entry.value = ""
        update_task_list()

def complete_task(_):
    selected_task = task_listbox.value
    if selected_task:
        for task in tasks:
            task_str = f"{'✓' if task['completed'] else '✗'} {task['task']} ({task.get('category', 'Uncategorized')}, Due: {task.get('due_date', 'No Due Date')})"
            if task_str == selected_task:
                task["completed"] = True
                save_tasks()
                update_task_list()
                break

def delete_task(_):
    selected_task = task_listbox.value
    if selected_task:
        for i, task in enumerate(tasks):
            task_str = f"{'✓' if task['completed'] else '✗'} {task['task']} ({task.get('category', 'Uncategorized')}, Due: {task.get('due_date', 'No Due Date')})"
            if task_str == selected_task:
                del tasks[i]
                save_tasks()
                update_task_list()
                break

# Load tasks
tasks = load_tasks()

# Widgets
task_entry = widgets.Text(placeholder="Enter a task")
category_dropdown = widgets.Dropdown(
    options=["Work", "Personal", "Study", "Others"],
    value="Work",
    description="Category:",
)
due_date_picker = widgets.DatePicker(description="Due Date:")
add_button = widgets.Button(description="Add Task")
task_listbox = widgets.Select(options=[], rows=10)
complete_button = widgets.Button(description="Mark Completed")
delete_button = widgets.Button(description="Delete Task")

# Event listeners
add_button.on_click(add_task)
complete_button.on_click(complete_task)
delete_button.on_click(delete_task)

# Display UI
update_task_list()
