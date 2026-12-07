# TaskFlow – Python Task & Productivity Tracker

A Python-based task management and productivity tracking application that helps users organize tasks, manage priorities, track deadlines, and analyze productivity through data summaries and visualizations.

\<p align="center">   \<b>Built with Python • JSON • Pandas • Matplotlib\</b> \</p>

---

## Overview

**TaskFlow** is a command-line task management application developed using Python. It provides a structured way to create, organize, update, search, and track tasks while maintaining persistent records through JSON file storage.

The application also includes a productivity analysis module powered by Pandas and Matplotlib, allowing users to understand their task completion progress through statistical summaries and graphical reports.

## Features

- **Add Tasks:** Create tasks with titles, categories, priorities, and due dates.
- **View Tasks:** Display all saved tasks with their details and current status.
- **Update Tasks:** Modify existing task information.
- **Delete Tasks:** Remove tasks with confirmation.
- **Task Completion:** Mark tasks as completed and record completion dates.
- **Search Tasks:** Find tasks by title or category.
- **Priority Management:** Organize tasks into High, Medium, and Low priority levels.
- **JSON Storage:** Save task records locally for persistent data management.
- **Productivity Analysis:** Calculate total tasks, completed tasks, pending tasks, and completion percentage.
- **Data Visualization:** Generate charts comparing completed and pending tasks.
- **Report Generation:** Automatically generate a productivity summary in TXT format.

## Technologies Used

| Technology | Purpose                                  |
| ---------- | ---------------------------------------- |
| Python     | Core application development             |
| JSON       | Task data storage                        |
| Pandas     | Productivity analysis and data summaries |
| Matplotlib | Productivity chart generation            |
| datetime   | Date validation and tracking             |
| os         | File and directory management            |

## Project Structure

```text
Python_Capstone/
│
├── main.py
│
├── tasks.json
│
├── reports/
│   ├── productivity_report.txt
│   └── productivity_chart.png
│
└── screenshots/
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nishantsain/Python_Capstone.git
```

### 2. Navigate to the Project Directory

```bash
cd Python_Capstone
```

### 3. Install Required Libraries

```bash
pip install pandas matplotlib
```

### 4. Run the Application

```bash
python main.py
```

## Application Menu

After running the application, the following menu is displayed:

```text
======== TASKFLOW ========

1. Add task
2. View all tasks
3. Update task
4. Delete task
5. Mark task as completed
6. Search task
7. Productivity analysis
8. Exit

==========================
Your choice (1-8):
```

Select an option between 1 and 8 to perform the desired operation.

## Productivity Analysis

TaskFlow uses Pandas to analyze task records and calculate:

- Total number of tasks
- Completed tasks
- Pending tasks
- Overall completion rate
- Category-wise task distribution
- Priority-wise task distribution

### Sample Analysis Output

The following values represent one captured execution of the application:

| Metric          | Result |
| --------------- | -----: |
| Total Tasks     |      4 |
| Completed Tasks |      3 |
| Pending Tasks   |      1 |
| Completion Rate |  75.0% |

### Productivity Visualization

Matplotlib generates a bar chart titled **Task Completion Status**, comparing the number of completed and pending tasks.

Generated files:

```text
reports/
├── productivity_report.txt
└── productivity_chart.png
```

These files are generated when the user selects the Productivity Analysis option.

## Data Storage

TaskFlow stores records in `tasks.json` using a structured JSON format.

Each task contains fields such as:

```json
{
    "id": 1,
    "title": "Complete Python Assignment",
    "category": "Study",
    "priority": "High",
    "due_date": "2026-12-08",
    "status": "Pending",
    "created_date": "2026-12-01"
}
```

The application loads existing records when it starts and saves changes to the JSON file.

## Input Validation and Error Handling

The application includes validation for:

- Empty task titles
- Invalid priority selections
- Incorrect date formats
- Invalid task IDs
- Missing task records
- JSON reading and writing errors
- Invalid menu selections

These checks help maintain reliable task operations and protect existing records from common input errors.

## Learning Outcomes

This project demonstrates practical implementation of:

- Python functions and modular programming
- Lists and dictionaries
- File handling and JSON serialization
- Exception handling and input validation
- Date and time operations
- Pandas DataFrame operations
- Data analysis and visualization
- Persistent local data management

## Future Improvements

Potential enhancements include:

- Graphical user interface
- Overdue task detection
- Daily and monthly productivity trends
- CSV and PDF report exports
- Automated unit testing
- Task reminders and notifications

## Author

**Nishant**

B.Tech – Computer Science and Engineering (AI/ML)
K.R. Mangalam University

**Roll Number:** 2601730067

## GitHub Repository

[Python_Capstone – TaskFlow](https://github.com/nishantsain/Python_Capstone)

---

## License

This project is developed as an academic Python programming capstone project.
