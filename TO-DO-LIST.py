import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    title = input("Enter task title: ")
    due_date = input("Enter due date (optional): ")
    priority = input("Enter priority (Low/Medium/High): ")
    task = {
        "title": title,
        "due_date": due_date,
        "priority": priority,
        "status": "Pending"
    }
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added successfully!\n")

def view_tasks(tasks):
    if not tasks:
        print("No tasks available.\n")
        return
    print("\nYour Tasks:")
    print("-" * 50)
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['title']}")
        print(f"   Status   : {task['status']}")
        print(f"   Due Date : {task['due_date']}")
        print(f"   Priority : {task['priority']}")
        print("-" * 50)
    print()

def mark_completed(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to mark as completed: "))
        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["status"] = "Completed"
            save_tasks(tasks)
            print("✅ Task marked as completed!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <= len(tasks):
            deleted = tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"🗑 Task '{deleted['title']}' deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def main():
    tasks = load_tasks()
    while True:
        print("====== TO-DO LIST MENU ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting... Tasks saved successfully!")
            break
        else:
            print("Invalid choice. Please select 1-5.\n")

if __name__ == "__main__":
    main()