import json
import os

FILE_NAME = "tasks.json"


def load_tasks() -> list[dict]:
    """Load saved tasks from a JSON file if it exists."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[dict]) -> None:
    """Save task data to a JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks: list[dict]) -> None:
    """Add a new task to the list."""
    title = input("Enter task description: ").strip()
    if not title:
        print("Task description cannot be empty.")
        return
    tasks.append({"task": title, "completed": False})
    save_tasks(tasks)
    print("Task added successfully!")


def display_tasks(tasks: list[dict]) -> None:
    """Display all tasks with their completion status."""
    if not tasks:
        print("No tasks in your to-do list.")
        return
    print("\n--- Your To-Do List ---")
    for index, item in enumerate(tasks, start=1):
        status = "Completed" if item.get("completed") else "Pending"
        print(f"{index}. [{status}] {item.get('task')}")
    print()


def mark_completed(tasks: list[dict]) -> None:
    """Mark a selected task as completed."""
    display_tasks(tasks)
    if not tasks:
        return
    try:
        task_num = int(input("Enter task number to mark as completed: ").strip())
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks: list[dict]) -> None:
    """Delete an unwanted task from the list."""
    display_tasks(tasks)
    if not tasks:
        return
    try:
        task_num = int(input("Enter task number to delete: ").strip())
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Deleted task: '{removed.get('task')}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main() -> None:
    tasks = load_tasks()
    while True:
        print("\n=== To-Do List Menu ===")
        print("1. Add Task")
        print("2. Display All Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            display_tasks(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()