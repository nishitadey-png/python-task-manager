# Python Task Manager

A command-line based task management application built using Python.  
This project focuses on clean code, strong Python fundamentals, and real-world problem solving.

---

## Features
- Add new tasks with title, priority, and optional due date
- View all tasks with status, priority, and due date
- Mark tasks as completed
- Delete tasks
- Persistent storage using file handling
- Overdue task detection for pending tasks

---

## Task Attributes
Each task contains:
- Title
- Status (Pending / Completed)
- Priority (High / Medium / Low)
- Due Date (YYYY-MM-DD or N/A)

---

## Technologies Used
- Python 3
- File Handling
- datetime module
- Git & GitHub

---

## Design Decisions
1. Used file-based storage to keep the project lightweight while simulating database persistence
2. Followed a modular function-based structure for maintainability
3. Ensured backward compatibility when extending task attributes

---

## How to Run
1. Clone the repository
2. Navigate to the project directory
3. Run the application:
   ```bash
   python task_manager.py

---

## Why This Project
This project was built to demonstrate strong Python fundamentals, clean code structure, and real-world problem solving.

---

## Future Improvements
- Convert to FastAPI web app
- Add user authentication
- Use database instead of file storage
