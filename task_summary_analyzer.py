# Task Summary and Progress Analyzer
# This program collects its own task data and works independently.

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Ask for a non-negative whole number of tasks."""
    while True:
        raw_count = input("How many tasks do you want to analyze? ").strip()
        try:
            count = int(raw_count)
            if count < 0:
                print("Task count cannot be negative. Enter zero or a positive number.")
            else:
                return count
        except ValueError:
            print("Invalid number. Please enter a whole number.")


def get_non_empty_title():
    """Ask until a non-empty task title is supplied."""
    while True:
        title = input("Enter task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty. Please try again.")


def get_valid_choice(prompt, allowed_values, choice_name):
    """Return a normalized choice that belongs to the supplied tuple."""
    while True:
        print(f"Available {choice_name.lower()} options:", ", ".join(allowed_values))
        value = input(prompt).strip().title()
        if value in allowed_values:
            return value
        print(f"Invalid {choice_name.lower()}. Please choose one of the listed options.")


def collect_tasks():
    """Collect task title, category, and status into a list of dictionaries."""
    task_count = get_task_count()
    tasks = []

    for task_number in range(1, task_count + 1):
        print(f"\n--- Enter Task {task_number} ---")
        title = get_non_empty_title()
        category = get_valid_choice("Enter task category: ", CATEGORIES, "Category")
        status = get_valid_choice("Enter task status: ", STATUSES, "Status")

        task = {
            "title": title,
            "category": category,
            "status": status,
        }
        tasks.append(task)

    return tasks


def generate_report(tasks):
    """Calculate and print the task progress report."""
    total = len(tasks)
    completed_tasks = [task for task in tasks if task["status"] == "Completed"]
    pending_tasks = [task for task in tasks if task["status"] == "Pending"]
    completed_count = len(completed_tasks)
    pending_count = len(pending_tasks)

    if total == 0:
        completion_percentage = 0.0
    else:
        completion_percentage = (completed_count / total) * 100

    print("\n========== TASK PROGRESS REPORT ==========")
    print(f"Total tasks              : {total}")
    print(f"Completed tasks          : {completed_count}")
    print(f"Pending tasks            : {pending_count}")
    print("\nTasks in each category:")
    for category in CATEGORIES:
        category_count = sum(1 for task in tasks if task["category"] == category)
        print(f"{category:<10}: {category_count}")

    print(f"\nTask completion          : {completion_percentage:.2f}%")

    print("\nPending Tasks:")
    if pending_tasks:
        for number, task in enumerate(pending_tasks, start=1):
            print(f"{number}. {task['title']} ({task['category']})")
    else:
        print("None")

    print("\nCompleted Tasks:")
    if completed_tasks:
        for number, task in enumerate(completed_tasks, start=1):
            print(f"{number}. {task['title']} ({task['category']})")
    else:
        print("None")
    print("==========================================")


def main():
    """Collect independent task data and display its report."""
    tasks = collect_tasks()
    generate_report(tasks)


if __name__ == "__main__":
    main()
