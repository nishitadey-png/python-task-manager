import os

FILE_NAME = "tasks.txt"


def load_tasks():
    """Load tasks from file into a list"""
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                title, status = line.strip().split("|")
                tasks.append({"title": title, "status": status})
    return tasks


def save_tasks(tasks):
    """Save tasks list into file"""
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(f"{task['title']}|{task['status']}\n")


def add_task(tasks):
    title = input("Enter task title: ")
    tasks.append({"title": title, "status": "Pending"})
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['title']} [{task['status']}]")

        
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
