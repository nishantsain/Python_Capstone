# 🚀 TaskFlow – Python Task & Productivity Tracker

\<p align="center">
&#x20; \<img src="[https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&pause=1000&color=2F81F7&center=true&vCenter=true&width=650&lines=Welcome+to+TaskFlow!;Manage+Tasks+Smarter+%F0%9F%93%8C;Track+Your+Productivity+%F0%9F%93%8A;Built+with+Python+%F0%9F%90%8D](https://readme-typing-svg.demolab.com?font=Fira+Code\&weight=600\&size=24\&pause=1000\&color=2F81F7\&center=true\&vCenter=true\&width=650\&lines=Welcome+to+TaskFlow!;Manage+Tasks+Smarter+%F0%9F%93%8C;Track+Your+Productivity+%F0%9F%93%8A;Built+with+Python+%F0%9F%90%8D)" alt="Typing SVG" />
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>
&#x20; \<img src="[https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge\&logo=pandas\&logoColor=white)" alt="Pandas"/>
&#x20; \<img src="[https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge)" alt="Matplotlib"/>
&#x20; \<img src="[https://img.shields.io/badge/JSON-Storage-black?style=for-the-badge&logo=json&logoColor=white](https://img.shields.io/badge/JSON-Storage-black?style=for-the-badge\&logo=json\&logoColor=white)" alt="JSON"/>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Project-Academic%20Capstone-blueviolet?style=flat-square](https://img.shields.io/badge/Project-Academic%20Capstone-blueviolet?style=flat-square)" alt="Project Type"/>
&#x20; \<img src="[https://img.shields.io/badge/Status-Completed-success?style=flat-square](https://img.shields.io/badge/Status-Completed-success?style=flat-square)" alt="Status"/>
&#x20; \<img src="[https://img.shields.io/badge/Interface-CLI-orange?style=flat-square](https://img.shields.io/badge/Interface-CLI-orange?style=flat-square)" alt="Interface"/>
\</p>

---

## 💡 About The Project

**TaskFlow** is a Python-based task management and productivity tracking application designed to help users organize daily activities, manage priorities, monitor deadlines, and understand their productivity.

It combines Python programming, JSON file handling, Pandas data analysis, and Matplotlib visualization into one integrated application.

🎯 **The goal:** Make task management simple, structured, and measurable.

---

## ✨ Key Features

| Feature                  | Description                                              |
| :----------------------- | :------------------------------------------------------- |
| ➕ Add Tasks              | Create tasks with title, category, priority and due date |
| 📋 View Tasks            | Display all saved tasks and their details                |
| ✏️ Update Tasks          | Modify existing task information                         |
| 🗑️ Delete Tasks         | Remove tasks with confirmation                           |
| ✅ Complete Tasks         | Mark tasks as completed and record completion dates      |
| 🔍 Search Tasks          | Find tasks using title or category                       |
| 🎯 Priority Management   | Organize tasks into High, Medium and Low                 |
| 💾 JSON Storage          | Persist task records locally                             |
| 📊 Productivity Analysis | Calculate task statistics and completion rates           |
| 📈 Data Visualization    | Generate task completion charts                          |
| 📄 Report Generation     | Automatically save productivity reports                  |

---

## 🛠️ Tech Stack

\<p align="center">   \<img src="[https://skillicons.dev/icons?i=python,git,github,vscode](https://skillicons.dev/icons?i=python,git,github,vscode)" alt="Technology icons"/> \</p>

| Technology    | Purpose                                 |
| :------------ | :-------------------------------------- |
| 🐍 Python     | Core application development            |
| 📦 JSON       | Persistent task storage                 |
| 🐼 Pandas     | Data analysis and statistical summaries |
| 📊 Matplotlib | Productivity visualization              |
| 📅 datetime   | Date validation and tracking            |
| 📁 os         | File and directory management           |

---

## ⚙️ Getting Started

Follow these steps to run TaskFlow locally.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/nishantsain/Python_Capstone.git
```

### 2️⃣ Open the Project Directory

```bash
cd Python_Capstone
```

### 3️⃣ Install Dependencies

```bash
pip install pandas matplotlib
```

### 4️⃣ Run the Application

```bash
python main.py
```

🎉 That's it! Your TaskFlow application is ready.

---

## 🖥️ Application Interface

The application provides a simple interactive terminal menu.

```text
╔══════════════════════════════════╗
║          🚀 TASKFLOW             ║
╠══════════════════════════════════╣
║                                  ║
║  1. ➕ Add Task                  ║
║  2. 📋 View All Tasks            ║
║  3. ✏️ Update Task               ║
║  4. 🗑️ Delete Task               ║
║  5. ✅ Mark Task Completed       ║
║  6. 🔍 Search Task               ║
║  7. 📊 Productivity Analysis     ║
║  8. 🚪 Exit                      ║
║                                  ║
╚══════════════════════════════════╝

Your choice (1-8):
```

---

## 📊 Productivity Analytics

TaskFlow uses **Pandas** to analyze task records and generate meaningful productivity statistics.

### 📈 Sample Analysis

The following results are from a captured application execution.

| Productivity Metric | Result |
| :------------------ | -----: |
| 📌 Total Tasks      |      4 |
| ✅ Completed Tasks   |      3 |
| ⏳ Pending Tasks     |      1 |
| 📊 Completion Rate  |  75.0% |

### 📉 Task Completion Visualization

The application uses Matplotlib to create a bar chart comparing completed and pending tasks.

**Generated Reports:**

```text
reports/
│
├── productivity_report.txt
└── productivity_chart.png
```

---

## 💾 Data Storage

TaskFlow uses JSON to store task records locally.

### Example Task Record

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

The application loads saved records when it starts and updates the JSON file when task operations modify the data.

---

## 📂 Project Structure

```text
Python_Capstone/
│
├── 📄 main.py
├── 💾 tasks.json
│
├── 📁 reports/
│   ├── 📊 productivity_chart.png
│   └── 📄 productivity_report.txt
│
└── 📁 screenshots/
    └── Application evidence
```

---

## 🛡️ Input Validation & Exception Handling

TaskFlow includes validation and error handling for common situations:

- ❌ Empty task titles
- ⚠️ Invalid priority selections
- 📅 Incorrect date formats
- 🔍 Invalid task IDs
- 📁 Missing or unreadable JSON files
- 🚫 Invalid menu selections

These checks help maintain data consistency and provide a more reliable application experience.

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience with:

- Python functions and modular programming
- Lists, dictionaries and data structures
- JSON file handling and data persistence
- Exception handling and input validation
- Date and time operations
- Pandas DataFrame operations
- Data analysis and visualization
- Building a complete command-line application

---

## 🔮 Future Enhancements

Some ideas for future versions:

- 🖥️ Graphical user interface
- ⏰ Task reminders and notifications
- 📅 Weekly and monthly productivity reports
- 🚨 Overdue task detection
- 📤 CSV and PDF report exports
- 🧪 Automated unit testing
- ☁️ Cloud-based task synchronization

---

## 👨‍💻 About the Developer

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Developer-Nishant-blue?style=for-the-badge&logo=github](https://img.shields.io/badge/Developer-Nishant-blue?style=for-the-badge\&logo=github)" alt="Developer"/>
\</p>

\<p align="center">
&#x20; \<b>Nishant\</b>\<br/>
&#x20; B.Tech Computer Science & Engineering (AI/ML)\<br/>
&#x20; K.R. Mangalam University
\</p>

\<p align="center">
&#x20; 🎓 Roll Number: 2601730067
\</p>

---

## 📌 Project Repository

\<p align="center">   \<a href="[https://github.com/nishantsain/Python_Capstone](https://github.com/nishantsain/Python_Capstone)">     \<img src="[https://img.shields.io/badge/VIEW%20PROJECT-GitHub-black?style=for-the-badge&logo=github](https://img.shields.io/badge/VIEW%20PROJECT-GitHub-black?style=for-the-badge\&logo=github)" alt="View GitHub Repository"/>   \</a> \</p>

\<p align="center">   ⭐ If you find this project interesting, consider giving it a star! \</p>

---

## 📜 License

Developed as an academic Python Programming Capstone Project.

\<p align="center">
&#x20; \<b>✨ Learn • Build • Analyze • Improve ✨\</b>
&#x20; \<br/>
&#x20; Made with ❤️ and Python 🐍
\</p>
