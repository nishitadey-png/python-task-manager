import os

FILE_NAME = "tasks.txt"


def load_tasks():
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split("|")

                # Backward compatibility (old tasks without priority)
                if len(parts) == 2:
                    title, status = parts
                    priority = "Medium"
                else:
                    title, status, priority = parts

                tasks.append({
                    "title": title,
                    "status": status,
                    "priority": priority
                })
    return tasks



def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(
                f"{task['title']}|{task['status']}|{task['priority']}\n"
            )

def add_task(tasks):
    title = input("Enter task title: ")

    priority = input("Enter priority (High / Medium / Low): ").capitalize()
    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority. Setting to Medium.")
        priority = "Medium"

    tasks.append({
        "title": title,
        "status": "Pending",
        "priority": priority
    })

    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for index, task in enumerate(tasks, start=1):
        print(
            f"{index}. {task['title']} "
            f"[{task['status']}] "
            f"(Priority: {task['priority']})"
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
