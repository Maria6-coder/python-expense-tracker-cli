# CLI Task Manager
# This program stores tasks in memory while the application is running.

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_non_empty_input(prompt):
    """Keep asking until the user enters non-empty text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_category():
    """Get a valid task category from the user."""
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        category = input("Select category: ").strip().title()
        if category in CATEGORIES:
            return category
        print("Invalid category. Please select Study, Work, Personal, or Health.")


def find_task_by_id(task_list, task_id):
    """Return a task matching the supplied ID, or None."""
    for task in task_list:
        if task["id"] == task_id:
            return task
    return None


def display_task(task):
    """Display all required details for one task."""
    print("-" * 45)
    print(f"Task ID     : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")
    print("-" * 45)


def add_task(task_list, next_task_id):
    """Collect task details and add a new pending task."""
    print("\n--- Add New Task ---")
    title = get_non_empty_input("Enter task title: ")
    description = get_non_empty_input("Enter task description: ")
    category = get_category()

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    task_list.append(task)
    print(f"Task added successfully. Your task ID is {next_task_id}.")
    return next_task_id + 1


def display_all_tasks(task_list):
    """Display every task, or an empty-list message."""
    print("\n--- All Tasks ---")
    if not task_list:
        print("No tasks available.")
        return
    for task in task_list:
        display_task(task)


def search_task(task_list):
    """Search by numeric task ID or by title."""
    print("\n--- Search Task ---")
    search_value = input("Enter task ID or title: ").strip()
    if not search_value:
        print("Search value cannot be empty.")
        return

    matches = []
    if search_value.isdigit():
        task = find_task_by_id(task_list, int(search_value))
        if task is not None:
            matches.append(task)
    else:
        matches = [
            task for task in task_list
            if search_value.casefold() in task["title"].casefold()
        ]

    if matches:
        for task in matches:
            display_task(task)
    else:
        print("Task not found.")


def update_task_status(task_list):
    """Update a task's status after validating its ID and new status."""
    print("\n--- Update Task Status ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Please enter a numeric ID.")
        return

    task = find_task_by_id(task_list, int(raw_id))
    if task is None:
        print("Task ID not found.")
        return

    while True:
        print("Available statuses:", ", ".join(STATUSES))
        status = input("Enter new status: ").strip().title()
        if status in STATUSES:
            task["status"] = status
            print(f"Task {task['id']} status updated to {status}.")
            return
        print("Invalid status. Choose Pending or Completed.")


def delete_task(task_list):
    """Delete a task using its ID."""
    print("\n--- Delete Task ---")
    raw_id = input("Enter task ID to delete: ").strip()
    if not raw_id.isdigit():
        print("Invalid task ID. Please enter a numeric ID.")
        return

    task = find_task_by_id(task_list, int(raw_id))
    if task is None:
        print("Task ID not found.")
        return

    confirmation = input(f"Are you sure you want to delete '{task['title']}'? (yes/no): ").strip().casefold()
    if confirmation in ("yes", "y"):
        task_list.remove(task)
        print(f"Task {raw_id} deleted successfully.")
    else:
        print("Task deletion cancelled.")


def display_tasks_by_category(task_list):
    """Filter and display tasks belonging to one category."""
    print("\n--- Tasks by Category ---")
    category = get_category()
    matching_tasks = [task for task in task_list if task["category"] == category]
    if not matching_tasks:
        print(f"No tasks found in the {category} category.")
        return
    for task in matching_tasks:
        display_task(task)


def count_tasks(task_list):
    """Display total, pending, and completed task counts."""
    total = len(task_list)
    pending = sum(1 for task in task_list if task["status"] == "Pending")
    completed = sum(1 for task in task_list if task["status"] == "Completed")
    print("\n--- Task Counts ---")
    print(f"Total tasks     : {total}")
    print(f"Pending tasks   : {pending}")
    print(f"Completed tasks : {completed}")


def display_menu():
    """Print the application menu."""
    print("\n========== CLI TASK MANAGER ==========")
    print("1. Add a New Task")
    print("2. Display All Tasks")
    print("3. Search for a Task")
    print("4. Update Task Status")
    print("5. Delete a Task")
    print("6. Display Tasks by Category")
    print("7. Count Tasks")
    print("8. Exit")
    print("======================================")


def main():
    """Run the menu until the user chooses Exit."""
    tasks = []
    next_task_id = 1

    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            next_task_id = add_task(tasks, next_task_id)
        elif choice == "2":
            display_all_tasks(tasks)
        elif choice == "3":
            search_task(tasks)
        elif choice == "4":
            update_task_status(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            display_tasks_by_category(tasks)
        elif choice == "7":
            count_tasks(tasks)
        elif choice == "8":
            print("Thank you for using CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
