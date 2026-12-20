import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks():
    """Load saved tasks from the JSON file."""
    if DATA_FILE.exists():
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved tasks. Starting with an empty list.")
    return []


def save_tasks(tasks):
    """Save tasks so they are available next time."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    title = input("Enter task name: ").strip()
    if not title:
        print("Task name cannot be empty.")
        return

    subject = input("Enter subject: ").strip() or "General"
    due_date = input("Enter due date (for example, 25-12-2026): ").strip() or "Not set"

    task = {
        "title": title,
        "subject": subject,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks found. Add your first task!")
        return

    print("\n========== YOUR TASKS ==========")
    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{number}. {task['title']}")
        print(f"   Subject: {task['subject']}")
        print(f"   Due date: {task['due_date']}")
        print(f"   Status: {status}")
    print("================================")


def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        number = int(input("Enter the task number to mark completed: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            save_tasks(tasks)
            print("Great! Task marked as completed.")
        else:
            print("Please enter a valid task number.")
    except ValueError:
        print("Please enter a number.")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        number = int(input("Enter the task number to delete: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed['title']}")
        else:
            print("Please enter a valid task number.")
    except ValueError:
        print("Please enter a number.")


def show_summary(tasks):
    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed

    print("\n========== STUDY SUMMARY ==========")
    print(f"Total tasks     : {total}")
    print(f"Completed tasks : {completed}")
    print(f"Pending tasks   : {pending}")
    print("===================================")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== STUDENT TASK & STUDY PLANNER =====")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as completed")
        print("4. Delete a task")
        print("5. View study summary")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            show_summary(tasks)
        elif choice == "6":
            print("Your tasks are saved. Keep learning and good luck!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
