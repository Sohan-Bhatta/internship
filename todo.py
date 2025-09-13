import json
import os

# File to store tasks
TASKS_FILE = "tasks.json"

# Load tasks
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

# Save tasks
def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# Show tasks
def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks found!\n")
        return
    print("\nYour To-Do List:")
    for i, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else "✘"
        print(f"{i}. {task['title']} [{status}]")
    print()

# Add task
def add_task(tasks):
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("✅ Task added!")

# Mark task as done
def mark_done(tasks):
    show_tasks(tasks)
    try:
        task_no = int(input("Enter task number to mark as done: "))
        tasks[task_no - 1]["done"] = True
        save_tasks(tasks)
        print("✅ Task marked as done!")
    except:
        print("❌ Invalid task number")

# Update task
def update_task(tasks):
    show_tasks(tasks)
    try:
        task_no = int(input("Enter task number to update: "))
        new_title = input("Enter new task name: ")
        tasks[task_no - 1]["title"] = new_title
        save_tasks(tasks)
        print("✅ Task updated!")
    except:
        print("❌ Invalid task number")

# Delete task
def delete_task(tasks):
    show_tasks(tasks)
    try:
        task_no = int(input("Enter task number to delete: "))
        tasks.pop(task_no - 1)
        save_tasks(tasks)
        print("🗑 Task deleted!")
    except:
        print("❌ Invalid task number")

# Main menu
def main():
    tasks = load_tasks()
    while True:
        print("\n==== To-Do List Manager ====")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Update task")
        print("5. Delete task")
        print("6. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            update_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("👋 Exiting To-Do List. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
