# Python CLI Task Manager
<div align="center">

<img src="assets/task-manager-banner.svg" width="100%" alt="CLI Task Manager Banner">

# Python CLI Task Manager

A simple command-line task management and analysis project built with Python.

</div>

# Python CLI Task Manager

A simple command-line task management and analysis project built with Python.

</div>
A beginner-friendly Python command-line project for creating, organizing, searching, updating, and tracking daily tasks. The repository contains two independent programs and SVG documentation graphics.

## Project Overview

This project demonstrates how Python fundamentals can solve a practical organization problem. Tasks are stored in memory while `task_manager.py` is running; data is not saved to a file or database, so tasks reset when the program closes.
## Project Workflow

![Task Manager Workflow](assets/task-manager-workflow.svg)
## Repository Structure

```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
└── assets/
    ├── task-manager-banner.svg
    └── task-manager-workflow.svg
```

## Program 1: `task_manager.py`

An interactive menu-based task manager.

### Features

1. Add a task with title, description, category, unique ID, and initial `Pending` status.
2. Display all tasks with their complete details.
3. Search by task ID or part of a task title.
4. Update status to `Pending` or `Completed`.
5. Delete a task by ID.
6. Filter tasks by `Study`, `Work`, `Personal`, or `Health`.
7. Count total, pending, and completed tasks.
8. Keep showing the menu until Exit is selected.

Empty titles and descriptions are rejected. Invalid menu choices, category choices, task IDs, and status selections are handled with clear messages.

## Program 2: `task_summary_analyzer.py`

A separate program that collects its own task information. It does not read data from Program 1.

### Features

- Ask how many tasks should be analyzed (zero is allowed).
- Collect each task's title, category, and status.
- Validate non-empty titles and allowed category/status choices.
- Report total, completed, and pending task counts.
- Count tasks in each category.
- Calculate the completion percentage.
- List pending and completed tasks separately.
- Handle zero tasks without a division error.

## Python Concepts Used

- **Variables and data types:** strings, integers, lists, tuples, and dictionaries.
- **Input/output:** `input()` and `print()` for user interaction.
- **Conditions:** `if`, `elif`, and `else` for menu and validation logic.
- **Loops:** `while` loops for menus and validation; `for` loops for task processing.
- **Functions:** small reusable functions with parameters and return values.
- **Scope:** local variables for most operations and a global task list / ID counter in Program 1.
- **String methods:** `.strip()` and `.title()` concepts; `.strip()` is used to clean user input and `.lower()` supports case-insensitive title searching.
- **Collections:** lists store tasks, dictionaries represent individual tasks, and tuples define fixed categories and statuses.
- **List operations:** `.append()`, `.remove()`, and `len()`.
- **Searching/filtering:** loops and list comprehensions find matching tasks.
- **Error handling:** `try` / `except` protects the task-count conversion in Program 2.
- **Formatted output:** f-strings make reports readable.

## How to Run Both Programs

Install Python 3.8 or newer. Open a terminal in the project folder.

Run Program 1:

```bash
python task_manager.py
```

Run Program 2 separately:

```bash
python task_summary_analyzer.py
```

On some systems, use `python3` instead of `python`.

## Sample Input and Output

### Program 1: Task Manager

Example interaction (shortened to show the main flow):

```text
Welcome to the CLI Task Manager!

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 1

--- Add a New Task ---
Task title: Complete Python assignment
Task description: Finish the CLI task manager
Choose a category:
1. Study
2. Work
3. Personal
4. Health
Enter category number (1-4): 1
Task added successfully. Your task ID is 1.

Enter your choice (1-8): 7

--- Task Counts ---
Total tasks     : 1
Pending tasks   : 1
Completed tasks : 0
```

### Program 2: Progress Analyzer

Example interaction:

```text
Welcome to the Task Summary and Progress Analyzer!
How many tasks do you want to analyze? 2

--- Enter Task 1 ---
Task title: Read Python chapter
Select task category:
1. Study
2. Work
3. Personal
4. Health
Choose a number (1-4): 1
Select task status:
1. Pending
2. Completed
Choose a number (1-2): 2

--- Enter Task 2 ---
Task title: Go for a walk
Select task category:
1. Study
2. Work
3. Personal
4. Health
Choose a number (1-4): 4
Select task status:
1. Pending
2. Completed
Choose a number (1-2): 1

================================================
           TASK PROGRESS REPORT
================================================
Total tasks          : 2
Completed tasks      : 1
Pending tasks        : 1
Completion percentage: 50.0%

Tasks in each category:
- Study: 1
- Work: 0
- Personal: 0
- Health: 1

Pending tasks:
- Go for a walk (Health)

Completed tasks:
- Read Python chapter (Study)
================================================
```

## Unit Cases & Test Cases with Test Results

The following checks were executed against the two programs using scripted terminal input. “Pass” means the observed output matched the expected behavior for that scenario. These are automated interaction checks, not a formal external testing framework.

### Program 1 test cases

| Test | Scenario / Input | Expected result | Actual result |
|---|---|---|---|
| P1-01 | Add a valid task | Task saved with ID 1 and Pending status | Pass |
| P1-02 | Empty title, then valid title | Empty title rejected; prompt repeats | Pass |
| P1-03 | Empty description, then valid description | Empty description rejected; prompt repeats | Pass |
| P1-04 | Invalid category, then valid category | Invalid choice rejected; prompt repeats | Pass |
| P1-05 | Display tasks before adding any | Friendly no-tasks message | Pass |
| P1-06 | Search existing ID | Matching task details displayed | Pass |
| P1-07 | Search missing ID | “Task not found” message | Pass |
| P1-08 | Update task to Completed | Status changes to Completed | Pass |
| P1-09 | Delete existing task | Confirmation displayed and task removed | Pass |
| P1-10 | Invalid menu choice | Error message; menu continues | Pass |
| P1-11 | Exit | Counts and goodbye message displayed | Pass |

### Program 2 test cases

| Test | Scenario / Input | Expected result | Actual result |
|---|---|---|---|
| P2-01 | Enter multiple valid tasks | All task details collected and summarized | Pass |
| P2-02 | Enter zero tasks | Empty report; 0.0% completion; no crash | Pass |
| P2-03 | Empty title, then valid title | Empty title rejected; prompt repeats | Pass |
| P2-04 | Invalid category, then valid category | Invalid choice rejected; prompt repeats | Pass |
| P2-05 | Invalid status, then valid status | Invalid choice rejected; prompt repeats | Pass |
| P2-06 | All tasks Completed | Completion percentage is 100.0% | Pass |
| P2-07 | All tasks Pending | Completion percentage is 0.0% | Pass |
| P2-08 | Mix of Completed and Pending | Correct counts and percentage | Pass |
| P2-09 | Multiple tasks in same category | Category count includes all matching tasks | Pass |
| P2-10 | Non-numeric task count | Error message; asks again | Pass |
| P2-11 | Negative task count | Rejected; asks again | Pass |

## SVG Graphics

- `assets/task-manager-banner.svg` — repository banner.
- `assets/task-manager-workflow.svg` — overview of the task manager workflow.

## Author Details

- **GitHub Username:** [Maria7-devloper](https://github.com/Maria7-devloper)
- **GitHub Repository:** [python-cli-task-manager](https://github.com/Maria7-devloper/python-cli-task-manager)
- **Email:** mariashabbirdev@gmail.com

---

**Note:** This project keeps tasks in memory only. Closing Program 1 clears its task list. Program 2 always collects a fresh set of tasks independently.


### Verification note

The scenarios in the tables were exercised in this build session with scripted terminal input, including task creation, empty-field retries, invalid choices, ID/title search, status changes, deletion, empty-list behavior, zero-task reporting, 0% and 100% completion, and mixed-category reporting. Both Python files also passed `py_compile`. Run the programs yourself before final submission and capture your own terminal screenshots if your instructor requests them.
