"""
CLI Task Manager
Manage daily tasks using a menu-driven command-line interface.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")
tasks = []
next_task_id = 1


def get_non_empty_input(prompt):
    """Ask until the user enters non-empty text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def choose_category():
    """Display category choices and return a valid category."""
    print("\nChoose a category:")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    while True:
        choice = input("Enter category number (1-4): ").strip()
        if choice in ("1", "2", "3", "4"):
            return CATEGORIES[int(choice) - 1]
        print("Invalid category. Please choose a number from 1 to 4.")


def find_task_by_id(task_id):
    """Return a task with the given ID, or None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def print_task(task):
    """Print one task in a consistent format."""
    print("-" * 48)
    print(f"ID          : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")
    print("-" * 48)


def add_task():
    """Collect and save a new task."""
    global next_task_id

    print("\n--- Add a New Task ---")
    title = get_non_empty_input("Task title: ")
    description = get_non_empty_input("Task description: ")
    category = choose_category()

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending"
    }
    tasks.append(task)
    print(f"Task added successfully. Your task ID is {next_task_id}.")
    next_task_id += 1


def display_all_tasks():
    """Display every saved task."""
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks found. Add a task to get started.")
        return

    for task in tasks:
        print_task(task)


def search_task():
    """Search for a task by its ID or title."""
    print("\n--- Search for a Task ---")
    if not tasks:
        print("There are no tasks to search.")
        return

    query = input("Enter task ID or title: ").strip()
    if not query:
        print("Search input cannot be empty.")
        return

    matches = []
    if query.isdigit():
        task = find_task_by_id(int(query))
        if task:
            matches.append(task)
    else:
        matches = [task for task in tasks if query.lower() in task["title"].lower()]

    if matches:
        for task in matches:
            print_task(task)
    else:
        print("Task not found.")


def update_task_status():
    """Change a task's status to Pending or Completed."""
    print("\n--- Update Task Status ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Please enter a whole number.")
        return

    task = find_task_by_id(int(raw_id))
    if task is None:
        print("Task ID not found.")
        return

    print("1. Pending")
    print("2. Completed")
    choice = input("Select new status (1-2): ").strip()
    if choice not in ("1", "2"):
        print("Invalid status selection. Status was not changed.")
        return

    task["status"] = STATUSES[int(choice) - 1]
    print(f"Task {task['id']} status updated to {task['status']}.")


def delete_task():
    """Delete a task by its unique ID."""
    print("\n--- Delete a Task ---")
    raw_id = input("Enter task ID to delete: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Please enter a whole number.")
        return

    task = find_task_by_id(int(raw_id))
    if task is None:
        print("Task ID not found. Nothing was deleted.")
        return

    tasks.remove(task)
    print(f"Task {task['id']} - '{task['title']}' deleted successfully.")


def display_tasks_by_category():
    """Display tasks belonging to a selected category."""
    print("\n--- Tasks by Category ---")
    category = choose_category()
    matching_tasks = [task for task in tasks if task["category"] == category]

    if not matching_tasks:
        print(f"No tasks found in the {category} category.")
        return

    for task in matching_tasks:
        print_task(task)


def count_tasks():
    """Display total, pending, and completed task counts."""
    total = len(tasks)
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    pending = sum(1 for task in tasks if task["status"] == "Pending")

    print("\n--- Task Counts ---")
    print(f"Total tasks     : {total}")
    print(f"Pending tasks   : {pending}")
    print(f"Completed tasks : {completed}")


def show_menu():
    """Print the main menu."""
    print("\n========== CLI TASK MANAGER ==========")
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")
    print("======================================")


def main():
    """Run the application until the user chooses Exit."""
    print("Welcome to the CLI Task Manager!")
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            count_tasks()
            print("Thank you for using the CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
