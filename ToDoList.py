# To-Do List Application in Python

tasks = []

def add_task():
    task = input("Enter a new task: ").strip()
    tasks.append({"task": task, "done": False})
    print(f"Task '{task}' added successfully!\n")


def view_tasks():
    if not tasks:
        print("No tasks found.\n")
        return

    print("\n--- To-Do List ---")
    for i, task in enumerate(tasks, start=1):
        status = "✔ Done" if task["done"] else "✘ Not Done"
        print(f"{i}. {task['task']} [{status}]")
    print()


def update_task():
    view_tasks()
    if not tasks:
        return

    try:
        task_no = int(input("Enter the task number to update: "))
        if 1 <= task_no <= len(tasks):
            new_task = input("Enter updated task: ").strip()
            tasks[task_no - 1]["task"] = new_task
            print("Task updated successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def mark_done():
    view_tasks()
    if not tasks:
        return

    try:
        task_no = int(input("Enter the task number to mark as done: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1]["done"] = True
            print("Task marked as done!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def delete_task():
    view_tasks()
    if not tasks:
        return

    try:
        task_no = int(input("Enter the task number to delete: "))
        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            print(f"Task '{removed['task']}' deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def menu():
    while True:
        print("==== To-Do List Menu ====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task as Done")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            print("Exiting To-Do List. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")


# Run the application
menu()
