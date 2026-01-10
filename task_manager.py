import os
from datetime import datetime

FILE_NAME = "tasks.txt"


def load_tasks():
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split("|")

                title = parts[0]
                status = parts[1]
                priority = parts[2] if len(parts) > 2 else "Medium"
                due_date = parts[3] if len(parts) > 3 else "N/A"

                tasks.append({
                    "title": title,
                    "status": status,
                    "priority": priority,
                    "due_date": due_date
                })
    return tasks


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(
                f"{task['title']}|"
                f"{task['status']}|"
                f"{task['priority']}|"
                f"{task['due_date']}\n"
            )


def add_task(tasks):
    title = input("Enter task title: ")

    priority = input("Enter priority (High / Medium / Low): ").capitalize()
    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority. Setting to Medium.")
        priority = "Medium"

    due_date_input = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ")

    if due_date_input:
        try:
            datetime.strptime(due_date_input, "%Y-%m-%d")
            due_date = due_date_input
        except ValueError:
            print("Invalid date format. Setting due date as N/A.")
            due_date = "N/A"
    else:
        due_date = "N/A"

    tasks.append({
        "title": title,
        "status": "Pending",
        "priority": priority,
        "due_date": due_date
    })

    save_tasks(tasks)
    print("Task added successfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    today = datetime.today().date()

    for index, task in enumerate(tasks, start=1):
        due = task["due_date"]

        overdue_marker = ""
        if due != "N/A":
            due_date_obj = datetime.strptime(due, "%Y-%m-%d").date()
            if due_date_obj < today and task["status"] != "Completed":
                overdue_marker = " ⚠️ Overdue"

        print(
            f"{index}. {task['title']} "
            f"[{task['status']}] "
            f"(Priority: {task['priority']}, Due: {due})"
            f"{overdue_marker}"
        )



        
def complete_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("Enter task number to complete: "))
        tasks[task_no - 1]["status"] = "Completed"
        save_tasks(tasks)
        print("Task marked as completed!")
    except (IndexError, ValueError):
        print("Invalid task number.")


def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("Enter task number to delete: "))
        tasks.pop(task_no - 1)
        save_tasks(tasks)
        print("Task deleted!")
    except (IndexError, ValueError):
        print("Invalid task number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
