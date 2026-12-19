<p align="center">
  <img src="assets/task-manager-banner.svg" alt="Python CLI Task Manager banner" width="100%">
</p>

<h1 align="center">Python CLI Task Manager</h1>
<p align="center">A Python bootcamp project with an interactive browser showcase.</p>

<p align="center">
  <a href="YOUR_GITHUB_PAGES_URL"><strong>🌐 Live Preview</strong></a> ·
  <a href="https://github.com/Maria7-devloper/python-cli-task-manager"><strong>View Source Code</strong></a>
</p>

> **Live preview setup:** Replace `YOUR_GITHUB_PAGES_URL` above after publishing the repository with GitHub Pages. The website's browser demo is built in JavaScript; the original Python programs remain separate CLI applications.

## 1. Project Overview

**Python CLI Task Manager** is a command-line application designed to help users organize daily tasks. It supports adding, viewing, searching, updating, deleting, and filtering tasks. A separate analyzer collects task information independently and generates a progress report.

The repository also includes a responsive website that presents the project and provides a JavaScript-based browser demonstration. The browser demo is not connected to or executing the Python CLI programs.

## 2. Project Programs

### Program 1: `task_manager.py`

The interactive menu-based program allows users to:

- Add tasks with a non-empty title and description, category, unique ID, and initial `Pending` status.
- Display all tasks with their complete details and handle an empty task list.
- Search for a task by numeric ID or title.
- Update a task status to `Pending` or `Completed`.
- Delete a task by ID after confirmation.
- Display tasks from a selected category.
- Count total, pending, and completed tasks.
- Continue using the menu until Exit is selected.

Categories: `Study`, `Work`, `Personal`, and `Health`. Task data is held in memory and is cleared when the program exits.

### Program 2: `task_summary_analyzer.py`

This is a separate program and does not read data from Program 1. It asks how many tasks the user wants to analyze, then collects each task's title, category, and status. It reports:

- Total, completed, and pending tasks.
- Number of tasks in each category.
- Completion percentage.
- Lists of pending and completed tasks.

Zero tasks are supported and produce a 0.00% completion rate.

## 3. Website Features

Open `index.html` in a browser to explore the project showcase. The interactive demo supports:

- Add a task with title, description, and category.
- View all tasks and filter by status or category.
- Search by task ID or title.
- Mark a task Pending or Completed.
- Delete a task with confirmation.
- View total, pending, completed, and completion percentage statistics.
- Save browser demo data in `localStorage`.

The website demo is a front-end simulation. It does not run Python in the browser and does not share data with the CLI programs.

## 4. Python Concepts Used

- **Variables and data types:** strings, integers, floats, lists, tuples, and dictionaries store program data.
- **Input and output:** `input()` collects information and `print()` displays menus and reports.
- **Conditional statements:** `if`, `elif`, and `else` control decisions and validation.
- **Loops:** `while` repeats menus and validation; `for` processes tasks.
- **Functions and parameters:** reusable functions divide the application into manageable parts.
- **Return values:** helper functions return validated input and updated IDs.
- **Scope:** task lists and counters are local to the relevant functions and main program.
- **String methods:** `.strip()`, `.title()`, and `.casefold()` normalize and search text.
- **Lists and dictionaries:** store and manage task records.
- **Tuples:** fixed category and status choices are stored in tuples.
- **Searching and filtering:** tasks are located by ID/title and filtered by category/status.
- **Input validation and error handling:** invalid choices are rejected; `ValueError` is handled when converting task count.
- **Formatted output:** f-strings display readable task details and reports.

## 5. Project Structure

```text
python-cli-task-manager/
├── index.html
├── style.css
├── script.js
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
└── assets/
    ├── task-manager-banner.svg
    ├── python-logo.svg
    ├── add-task.svg
    ├── search-task.svg
    ├── update-status.svg
    ├── delete-task.svg
    └── progress-report.svg
```

## 6. How to Run the Python Programs

**Requirement:** Python 3 installed on your computer.

Open the project folder in VS Code or a terminal and run each program separately.

Program 1:

```bash
python task_manager.py
```

Program 2:

```bash
python task_summary_analyzer.py
```

On some Windows installations, use `py` instead of `python`:

```bash
py task_manager.py
py task_summary_analyzer.py
```

## 7. How to Open the Website Locally

1. Download or clone this repository.
2. Open the project folder.
3. Double-click `index.html`, or use the VS Code Live Server extension.
4. Try adding, searching, filtering, completing, and deleting demo tasks.

No backend or package installation is required for the website.

## 8. Sample CLI Input and Output

### Program 1: `task_manager.py`

Example input sequence (menu choices and task details):

```text
1
Prepare Python assignment
Complete the CLI task manager project
Study
2
7
8
```

Illustrative output:

```text
Task added successfully. Your task ID is 1.

Task ID     : 1
Title       : Prepare Python assignment
Description : Complete the CLI task manager project
Category    : Study
Status      : Pending

Total tasks     : 1
Pending tasks   : 1
Completed tasks : 0
```

### Program 2: `task_summary_analyzer.py`

Example input:

```text
2
Prepare Python assignment
Study
Completed
Complete project documentation
Work
Pending
```

Illustrative output:

```text
Total tasks              : 2
Completed tasks          : 1
Pending tasks            : 1

Tasks in each category:
Study     : 1
Work      : 1
Personal  : 0
Health    : 0

Task completion          : 50.00%
```

## 9. Test Cases and Verification Status

The following are the recommended test cases. **They are listed as not yet verified here; do not treat them as passed until you run the programs and record the observed output.**

| Program | Test scenario | Expected result | Verification |
|---|---|---|---|
| Task Manager | Add a valid task | Unique ID and Pending status assigned | Not yet verified |
| Task Manager | Empty title or description | Input rejected and requested again | Not yet verified |
| Task Manager | Invalid category | Input rejected | Not yet verified |
| Task Manager | Display an empty task list | No-tasks message shown | Not yet verified |
| Task Manager | Search existing and missing ID/title | Matching task or not-found message | Not yet verified |
| Task Manager | Update status with valid and invalid values | Only Pending or Completed accepted | Not yet verified |
| Task Manager | Delete a task and cancel deletion | Confirmation requested; cancellation preserves task | Not yet verified |
| Task Manager | Invalid menu choice | Error shown; program continues | Not yet verified |
| Task Manager | Count tasks | Correct total, pending, completed counts | Not yet verified |
| Analyzer | Valid mixed task data | Correct report and category totals | Not yet verified |
| Analyzer | Zero tasks | Zero counts and 0.00% completion | Not yet verified |
| Analyzer | Empty title / invalid category / invalid status | Invalid input rejected | Not yet verified |
| Analyzer | Negative or non-numeric task count | Invalid count rejected | Not yet verified |

## 10. GitHub Pages Deployment

1. Push all project files to the `main` branch of the public GitHub repository.
2. Open the repository on GitHub and select **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Select branch **main** and folder **/(root)**, then save.
5. Wait for GitHub Pages to publish the site. Copy the live URL shown in the Pages settings.
6. Replace `YOUR_GITHUB_PAGES_URL` in this README's Live Preview link with the real URL and commit the change.

Do not publish a placeholder as if it were a working live URL.

## 11. Author Details

- **Author Name:** Maria Shabbir
- **GitHub Username:** [Maria7-devloper](https://github.com/Maria7-devloper)
- **GitHub Repository:** https://github.com/Maria7-devloper/python-cli-task-manager
- **Email Address:** mariashabbirdev@gmail.com

---

**Assignment Python files:** `task_manager.py`, `task_summary_analyzer.py`.
