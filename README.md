# 🎓 Student Record Management System

A **Python-based Student Record Management System** that allows users to manage student records using both a **Console (Menu-Driven)** application and a **Streamlit Web Application**.

The project demonstrates the concepts of:

* Object-Oriented Programming (OOP)
* File Handling
* CRUD Operations
* Modular Programming
* Data Backup
* Data Export
* Streamlit UI Development

---

# Features

The application supports the following functionalities:

* ✅ Add Student Record
* ✅ View All Students
* ✅ Search Student by Roll Number
* ✅ Update Student Marks
* ✅ Delete Student by Roll Number
* ✅ Delete Student by Name
* ✅ Display Students Sorted by Marks
* ✅ Display Students Scoring More Than 75
* ✅ Export Top 3 Students
* ✅ Backup Student Data
* ✅ Count Students with Marks:

  * Greater than 90
  * Less than 35
* ✅ Console Interface
* ✅ Streamlit Web Interface

---

# Project Structure

```text
student_record_system/
│
├── app/
│   ├── __init__.py
│   ├── student.py
│   ├── file_handler.py
│   ├── operations.py
│   ├── console_app.py
│   └── streamlit_app.py
│
├── data/
│   ├── student_data.txt
│   ├── backup.txt
│   └── top3_students.txt
│
├── requirements.txt
└── README.md
```

---

# File Explanation

## 1. `student.py`

This file contains the **Student model**.

Responsibilities:

* Represents a student object.
* Stores:

  * Name
  * Roll Number
  * Marks
* Converts objects to file format.
* Converts file data back into Student objects.

Example:

```python
Student(
    name="Rahul",
    roll=101,
    marks=88
)
```

---

## 2. `file_handler.py`

Responsible for all file operations.

Functions:

* Create data file if it does not exist.
* Read all student records.
* Save all student records.
* Append a new student.
* Create backup file.
* Export top 3 students.

This is the only file that directly interacts with the `.txt` files.

---

## 3. `operations.py`

Contains all business logic.

Functions include:

* Add Student
* Search Student
* Update Marks
* Delete Student
* Sort Students
* Students Above 75
* Statistics
* Backup
* Export Top 3

Neither the Console UI nor Streamlit UI directly manipulate files. They simply call these functions.

---

## 4. `console_app.py`

A menu-driven command-line application.

Responsibilities:

* Display menu
* Read user input
* Call functions from `operations.py`
* Display results

Example Menu:

```text
1. Add Student
2. View Students
3. Search Student
4. Update Marks
5. Delete Student
6. Sort Students
7. Students >75
8. Export Top 3
9. Backup
10. Statistics
11. Exit
```

---

## 5. `streamlit_app.py`

Provides a web-based graphical interface.

Features:

* Dashboard
* Add Student Form
* View Students Table
* Search Student
* Update Marks
* Delete Student
* Analytics
* Export
* Backup

This file also uses `operations.py`.

---

# Data Folder

## `student_data.txt`

Stores all student records.

Example:

```text
101,Rahul,88
102,Priya,95
103,Amit,74
```

---

## `backup.txt`

Stores a backup copy of `student_data.txt`.

This file is automatically updated whenever the Backup option is selected.

---

## `top3_students.txt`

Stores the top three students based on marks.

Example:

```text
108,Anjali,99
102,Priya,95
104,Sneha,92
```

---

# Project Workflow

The application follows a layered architecture.

```text
                 User
                  │
                  ▼
      Console App / Streamlit UI
                  │
                  ▼
          operations.py
                  │
                  ▼
          file_handler.py
                  │
                  ▼
         student_data.txt
```

### Flow Explanation

### Step 1

The user performs an operation.

Examples:

* Add Student
* Search Student
* Update Marks

↓

### Step 2

The UI calls the corresponding function inside:

```text
operations.py
```

↓

### Step 3

The business logic determines what action is required.

↓

### Step 4

If data needs to be stored or retrieved, it calls:

```text
file_handler.py
```

↓

### Step 5

`file_handler.py` reads or writes the text files.

↓

### Step 6

The result is returned back through:

```text
file_handler.py
↓

operations.py
↓

Console/Streamlit
↓

User
```

---

# Example Flow

### Add Student

```text
User
   │
   ▼
Console / Streamlit
   │
   ▼
add_student()
   │
   ▼
load_students()
   │
   ▼
Check Duplicate Roll Number
   │
   ▼
Append Student
   │
   ▼
student_data.txt
   │
   ▼
Success Message
```

---

# Technologies Used

* Python 3.x
* Streamlit
* Pandas
* Dataclasses
* File Handling
* Object-Oriented Programming

---

# Installation Guide

## Step 1

Clone or download the project.

```bash
git clone <repository-url>
```

or simply extract the ZIP file.

---

## Step 2

Navigate to the project directory.

```bash
cd student_record_system
```

---

## Step 3

(Optional) Create a virtual environment.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 4

Install the required packages.

```bash
pip install -r requirements.txt
```

---

# Running the Console Application

From the project root:

```bash
python app/console_app.py
```

another command to run this (if above command failed):

```bash
python -m app.console_app
```


---

# Running the Streamlit Application

From the project root:

```bash
streamlit run app/streamlit_app.py
```

another command to run this (if above command failed):
```bash
python -m streamlit run app/streamlit_app.py
```

The application will open automatically in your web browser.

---

# Assignment Mapping

| Requirement        | Status |
| ------------------ | ------ |
| Add Student        | ✅      |
| Search Student     | ✅      |
| Update Marks       | ✅      |
| Delete Student     | ✅      |
| View Students      | ✅      |
| Sort by Marks      | ✅      |
| Marks >75          | ✅      |
| Export Top 3       | ✅      |
| Backup             | ✅      |
| Count >90 & <35    | ✅      |
| Menu Driven System | ✅      |
| Streamlit Web UI   | ✅      |

---

# Future Enhancements

Possible improvements include:

* Store data in SQLite or MySQL instead of text files.
* Add student validation (unique roll number, marks range).
* Import and export CSV files.
* Add login and authentication.
* Add subject-wise marks and grade calculation.
* Generate PDF reports.
* Add charts for analytics.
* Deploy the Streamlit application to the cloud.

---

# Learning Outcomes

This project demonstrates practical implementation of:

* Python Programming
* Object-Oriented Programming
* Modular Design
* File Handling
* CRUD Operations
* Data Processing
* Streamlit Development
* Software Layering (UI → Business Logic → Data Layer)

---

# Author

**Student Record Management System**

Developed as a Python project to demonstrate file handling, CRUD operations, modular programming, and both console-based and web-based user interfaces.
