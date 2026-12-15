"""
Task Summary and Progress Analyzer
Collect task information independently and generate a progress report.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_positive_or_zero_count():
    """Read a valid non-negative whole number."""
    while True:
        raw_value = input("How many tasks do you want to analyze? ").strip()
        try:
            count = int(raw_value)
            if count >= 0:
                return count
            print("Please enter zero or a positive whole number.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_non_empty_title():
    """Read a task title and reject blank input."""
    while True:
        title = input("Task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty. Please try again.")


def get_choice_from_options(prompt, options):
    """Display numbered options and return the selected option."""
    print(prompt)
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")

    while True:
        choice = input(f"Choose a number (1-{len(options)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print(f"Invalid choice. Enter a number from 1 to {len(options)}.")


def collect_tasks():
    """Collect task title, category, and status for the requested number."""
    task_count = get_positive_or_zero_count()
    collected_tasks = []

    for task_number in range(1, task_count + 1):
        print(f"\n--- Enter Task {task_number} ---")
        title = get_non_empty_title()
        category = get_choice_from_options(
            "Select task category:", CATEGORIES
        )
        status = get_choice_from_options(
            "Select task status:", STATUSES
        )
        collected_tasks.append({
            "title": title,
            "category": category,
            "status": status
        })

    return collected_tasks


def generate_report(collected_tasks):
    """Calculate and print task totals, category counts, and task lists."""
    total = len(collected_tasks)
    completed_tasks = [
        task for task in collected_tasks if task["status"] == "Completed"
    ]
    pending_tasks = [
        task for task in collected_tasks if task["status"] == "Pending"
    ]

    print("\n" + "=" * 48)
    print("           TASK PROGRESS REPORT")
    print("=" * 48)
    print(f"Total tasks          : {total}")
    print(f"Completed tasks      : {len(completed_tasks)}")
    print(f"Pending tasks        : {len(pending_tasks)}")

    completion_percentage = (len(completed_tasks) / total * 100) if total else 0
    print(f"Completion percentage: {completion_percentage:.1f}%")

    print("\nTasks in each category:")
    for category in CATEGORIES:
        category_count = sum(
            1 for task in collected_tasks if task["category"] == category
        )
        print(f"- {category}: {category_count}")

    print("\nPending tasks:")
    if pending_tasks:
        for task in pending_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("- None")

    print("\nCompleted tasks:")
    if completed_tasks:
        for task in completed_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("- None")

    print("=" * 48)


def main():
    """Run the analyzer as a standalone program."""
    print("Welcome to the Task Summary and Progress Analyzer!")
    tasks_to_analyze = collect_tasks()
    generate_report(tasks_to_analyze)


if __name__ == "__main__":
    main()
