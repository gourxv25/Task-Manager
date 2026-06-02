import json, os
from datetime import datetime
import sys

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return {}

    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_tasks(description):
    tasks = load_tasks()
    new_id = str(max((int (k) for k in tasks), default=0) + 1)
    now = datetime.now().isoformat()
    tasks[new_id] = {
        "id": int(new_id),
        "description": description, 
        "status" : "todo",
        "created_at": now,
        "updated_at": now
    }
    save_tasks(tasks)
    print(f"Task added with ID: {new_id}")

def update_task(task_id, description=None):
    tasks = load_tasks()
    if task_id not in tasks:
        print(f"Task with ID {task_id} not found.")
        return
    tasks[task_id]["description"] = description 
    tasks[task_id]["updated_at"] = datetime.now().isoformat()
    save_tasks(tasks)
    print("Task updated successfully.")

def delete_task(task_id):
    tasks = load_tasks()
    if task_id not in tasks:
        print(f"Task with ID {task_id} not found.")
        return
    del tasks[task_id]
    save_tasks(tasks)
    print("Task deleted successfully.")

def mark_task(task_id, status):
    tasks = load_tasks()
    if task_id not in tasks:
        print(f"Task with ID {task_id} not found.")
        return
    tasks[task_id]["status"] = status
    tasks[task_id]["updated_at"] = datetime.now().isoformat()
    save_tasks(tasks)
    print(f"Task marked as {status}.")

    
def list_tasks(filter_status=None):
    tasks = load_tasks()

    filtered_tasks = [
        t for t in tasks.values()
        if filter_status is None or t["status"] == filter_status
    ]

    if not filtered_tasks:
        print("No tasks found.")
        return

    id_width = max(len(str(t["id"])) for t in filtered_tasks)
    desc_width = max(len(t["description"]) for t in filtered_tasks)
    status_width = max(len(t["status"]) for t in filtered_tasks)

    print(
        f"+-{'-'*id_width}-+-{'-'*desc_width}-+-{'-'*status_width}-+"
    )

    print(
        f"| {'ID':<{id_width}} | "
        f"{'Description':<{desc_width}} | "
        f"{'Status':<{status_width}} |"
    )

    print(
        f"+-{'-'*id_width}-+-{'-'*desc_width}-+-{'-'*status_width}-+"
    )

    for task in filtered_tasks:
        print(
            f"| {task['id']:<{id_width}} | "
            f"{task['description']:<{desc_width}} | "
            f"{task['status']:<{status_width}} |"
        )

    print(
        f"+-{'-'*id_width}-+-{'-'*desc_width}-+-{'-'*status_width}-+"
    )

def main():
    args = sys.argv[1:]
    
    if not args:
        print("Usage: python task_cli.py [add|update|delete|mark|list] [options]")
        return
    
    command = args[0]

    if command == 'add' and len(args) > 1:
        add_tasks(args[1])
    elif command == 'update' and len(args) > 2:
        update_task(args[1], description=args[2])
    elif command == 'delete' and len(args) > 1:
        delete_task(args[1])
    elif command == 'mark' and len(args) > 2:
        mark_task(args[1], args[2])
    elif command == 'list':
        filter_status = args[1] if len(args) > 1 else None
        list_tasks(filter_status)
    else:
        print("Invalid command or missing arguments.")

if __name__ == "__main__":
    main()