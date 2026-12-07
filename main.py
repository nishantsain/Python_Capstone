import json
import os
from datetime import datetime

import pandas as pd
import matplotlib.pyplot as plt

TASK_FILE = "tasks.json"
REPORT_DIR = "reports"

PRIORITIES = {"1": "High", "2": "Medium", "3": "Low"}


def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []

    try:
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Couldn't read tasks.json, starting fresh.")
        return []


def save_tasks(tasks):
    try:
        with open(TASK_FILE, "w") as f:
            json.dump(tasks, f, indent=4)
        return True
    except OSError as e:
        print("Error while saving:", e)
        return False


def next_id(tasks):
    # new id = biggest existing id + 1
    if len(tasks) == 0:
        return 1
    return max(t["id"] for t in tasks) + 1


def ask_date(msg):
    while True:
        d = input(msg).strip()
        try:
            datetime.strptime(d, "%Y-%m-%d")
            return d
        except ValueError:
            print("Wrong format, use YYYY-MM-DD")


def ask_task_id(tasks, action):
    """Shows all tasks, asks for an id and returns the matching task (or None)."""
    show_tasks(tasks)
    if not tasks:
        return None

    try:
        tid = int(input(f"Enter task ID to {action}: "))
    except ValueError:
        print("ID should be a number.")
        return None

    for t in tasks:
        if t["id"] == tid:
            return t

    print("No task with that ID.")
    return None


def add_task(tasks):
    print("\n--- Add Task ---")
    title = input("Title: ").strip()
    if not title:
        print("Title can't be empty.")
        return

    category = input("Category (Study/Personal/Work/Other): ").strip()
    if not category:
        category = "Other"

    print("Priority: 1. High  2. Medium  3. Low")
    p = input("Pick priority: ").strip()
    if p not in PRIORITIES:
        print("Invalid priority, task not added.")
        return

    due = ask_date("Due date (YYYY-MM-DD): ")

    task = {
        "id": next_id(tasks),
        "title": title,
        "category": category,
        "priority": PRIORITIES[p],
        "due_date": due,
        "status": "Pending",
        "created_date": datetime.now().strftime("%Y-%m-%d"),
    }
    tasks.append(task)

    if save_tasks(tasks):
        print("Task added!")


def show_tasks(tasks):
    print("\n--- Tasks ---")
    if not tasks:
        print("Nothing here yet.")
        return

    for t in tasks:
        print("-" * 40)
        print("ID       :", t["id"])
        print("Title    :", t["title"])
        print("Category :", t["category"])
        print("Priority :", t["priority"])
        print("Due date :", t["due_date"])
        print("Status   :", t["status"])
    print("-" * 40)


def update_task(tasks):
    task = ask_task_id(tasks, "update")
    if task is None:
        return

    print("(press Enter to keep the old value)")
    title = input(f"Title [{task['title']}]: ").strip()
    category = input(f"Category [{task['category']}]: ").strip()

    if title:
        task["title"] = title
    if category:
        task["category"] = category

    print("Priority: 1. High  2. Medium  3. Low")
    p = input(f"Priority [{task['priority']}]: ").strip()
    if p in PRIORITIES:
        task["priority"] = PRIORITIES[p]
    elif p:
        print("Invalid choice, keeping old priority.")

    change = input(f"Change due date ({task['due_date']})? (y/n): ").strip().lower()
    if change == "y":
        task["due_date"] = ask_date("New due date (YYYY-MM-DD): ")

    if save_tasks(tasks):
        print("Task updated!")


def delete_task(tasks):
    task = ask_task_id(tasks, "delete")
    if task is None:
        return

    sure = input(f"Delete '{task['title']}'? (y/n): ").strip().lower()
    if sure == "y":
        tasks.remove(task)
        if save_tasks(tasks):
            print("Deleted.")
    else:
        print("Cancelled.")


def mark_completed(tasks):
    task = ask_task_id(tasks, "mark as completed")
    if task is None:
        return

    task["status"] = "Completed"
    task["completed_date"] = datetime.now().strftime("%Y-%m-%d")

    if save_tasks(tasks):
        print("Nice, task completed!")


def search_tasks(tasks):
    word = input("Search by title or category: ").strip().lower()
    if not word:
        print("Type something to search.")
        return

    found = []
    for t in tasks:
        if word in t["title"].lower() or word in t["category"].lower():
            found.append(t)

    if found:
        show_tasks(found)
    else:
        print("No match found.")


def productivity_analysis(tasks):
    print("\n--- Productivity Analysis ---")
    if not tasks:
        print("Add some tasks first.")
        return

    df = pd.DataFrame(tasks)

    total = len(df)
    done = (df["status"] == "Completed").sum()
    pending = (df["status"] == "Pending").sum()
    rate = done / total * 100

    print("Total tasks     :", total)
    print("Completed tasks :", done)
    print("Pending tasks   :", pending)
    print(f"Completion rate : {rate:.1f}%")

    print("\nBy category:")
    print(df["category"].value_counts().to_string())

    print("\nBy priority:")
    print(df["priority"].value_counts().to_string())

    # make sure the reports folder exists
    os.makedirs(REPORT_DIR, exist_ok=True)

    report_path = os.path.join(REPORT_DIR, "productivity_report.txt")
    with open(report_path, "w") as f:
        f.write("TASKFLOW - PRODUCTIVITY REPORT\n")
        f.write("=" * 30 + "\n")
        f.write(f"Total tasks: {total}\n")
        f.write(f"Completed: {done}\n")
        f.write(f"Pending: {pending}\n")
        f.write(f"Completion rate: {rate:.1f}%\n\n")
        f.write("By category:\n")
        f.write(df["category"].value_counts().to_string())
        f.write("\n\nBy priority:\n")
        f.write(df["priority"].value_counts().to_string())

    # bar chart of completed vs pending
    counts = df["status"].value_counts()
    counts = counts.reindex(["Completed", "Pending"], fill_value=0)

    plt.figure(figsize=(7, 5))
    counts.plot(kind="bar")
    plt.title("Task Completion Status")
    plt.xlabel("Status")
    plt.ylabel("Number of tasks")
    plt.xticks(rotation=0)
    plt.tight_layout()

    chart_path = os.path.join(REPORT_DIR, "productivity_chart.png")
    plt.savefig(chart_path)
    plt.close()

    print("\nReport saved:", report_path)
    print("Chart saved :", chart_path)

    if rate >= 75:
        print("Great going, most of your tasks are done!")
    elif rate >= 40:
        print("Decent progress, try to finish the pending ones.")
    else:
        print("Lots of pending tasks. Try setting small daily goals.")


def show_menu():
    print("\n======== TASKFLOW ========")
    print("1. Add task")
    print("2. View all tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Mark task as completed")
    print("6. Search task")
    print("7. Productivity analysis")
    print("8. Exit")
    print("==========================")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Your choice (1-8): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            mark_completed(tasks)
        elif choice == "6":
            search_tasks(tasks)
        elif choice == "7":
            productivity_analysis(tasks)
        elif choice == "8":
            print("Bye!")
            break
        else:
            print("Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()