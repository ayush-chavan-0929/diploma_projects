# 📊 Student Marks Analysis System

A comprehensive **Python-based Student Marks Analysis System** developed to demonstrate data generation, statistical analysis, report card generation, and data processing using **NumPy** and **Pandas**.

The application automatically generates marks for students across multiple subjects, performs statistical analysis, assigns grades, identifies toppers, and generates report cards through a **menu-driven console application**.

---

# 📌 Project Objectives

* Generate marks for students automatically.
* Perform statistical analysis on student performance.
* Assign grades based on percentage.
* Generate report cards.
* Display subject-wise analysis.
* Practice modular programming using Python.

---

# ✨ Features

## Student Dataset Generation

* Generate marks for any number of students.
* Generate marks for five subjects:

  * Mathematics
  * Science
  * English
  * History
  * Computer
* Automatically calculate:

  * Total Marks
  * Average
  * Percentage

---

## Statistical Analysis

* Total Students
* Highest Percentage
* Lowest Percentage
* Average Percentage
* Median
* Standard Deviation
* Overall Matrix Statistics
* Subject-wise Statistics

---

## Student Classification

* Students Above 75%
* Students Between 35% and 75%
* Students Below 35%
* Pass / Fail Summary

---

## Grade Analysis

Grades are assigned automatically based on percentage.

| Percentage | Grade |
| ---------- | ----- |
| 90 – 100   | A+    |
| 80 – 89    | A     |
| 70 – 79    | B+    |
| 60 – 69    | B     |
| 50 – 59    | C     |
| 35 – 49    | D     |
| Below 35   | Fail  |

---

## Rankings

* Top 5 Students
* Bottom 5 Students
* Student Ranking
* Subject-wise Toppers

---

## Report Card

Generate report cards containing:

* Roll Number
* Student Name
* Subject-wise Marks
* Total
* Average
* Percentage
* Grade
* Result

Report cards can also be exported as CSV files.

---

# 🛠️ Technologies Used

* Python 3.x
* NumPy
* Pandas

---

# 📁 Project Structure

```text
student_marks_analysis/
│
├── app/
│   ├── __init__.py
│   ├── generator.py
│   ├── statistics.py
│   ├── grades.py
│   ├── report.py
│   └── console_app.py
│
├── data/
│   ├── students.csv
│   └── report_cards.csv
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📄 Module Description

## `generator.py`

Responsible for generating and managing the student dataset.

Features:

* Generate student names
* Generate random marks
* Calculate Total
* Calculate Average
* Calculate Percentage
* Save dataset
* Load dataset

---

## `statistics.py`

Performs statistical analysis.

Functions include:

* Overall Statistics
* Matrix Statistics
* Subject Statistics
* Student Counts
* Top 5 Students
* Bottom 5 Students
* Subject Toppers
* Student Ranking

---

## `grades.py`

Responsible for grading students.

Functions include:

* Grade Assignment
* Pass / Fail Status
* Grade Distribution
* Grade Summary

---

## `report.py`

Generates report cards.

Functions include:

* Individual Report Card
* Search by Roll Number
* Search by Name
* Export Report Cards
* Marks Sheet
* Passed Students
* Failed Students

---

## `console_app.py`

A menu-driven console application that provides access to all features of the project.

Menu options include:

* Generate New Dataset
* View Students
* Overall Statistics
* Grade Distribution
* Pass / Fail Summary
* Top 5 Students
* Bottom 5 Students
* Students Above 75%
* Students Below 35%
* Students Between 35% and 75%
* Subject Statistics
* Subject-wise Toppers
* Search Report Card
* Export Report Cards
* Exit

---

# 📊 Subjects

The project uses five subjects:

* Mathematics
* Science
* English
* History
* Computer

---

# 📈 Statistical Calculations

The system computes:

* Maximum
* Minimum
* Mean
* Median
* Standard Deviation
* Grand Total
* Overall Average
* Student Rankings

---

# ▶️ Running the Application

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Console Application

```bash
python app/console_app.py
```

---

# 📋 Assignment Coverage

| Question                       | Status |
| ------------------------------ | :----: |
| Generate marks for 50 students |    ✅   |
| Calculate Total                |    ✅   |
| Calculate Average              |    ✅   |
| Highest Marks                  |    ✅   |
| Lowest Marks                   |    ✅   |
| Count Above 75                 |    ✅   |
| Count Below 35                 |    ✅   |
| Count Between 35–75            |    ✅   |
| Assign Grades                  |    ✅   |
| Display Top 5 Marks            |    ✅   |
| Display Bottom 5 Marks         |    ✅   |
| Find Median                    |    ✅   |
| Find Standard Deviation        |    ✅   |
| Create 5-Subject Marks Matrix  |    ✅   |
| Find Topper in Each Subject    |    ✅   |
| Generate Report Cards          |    ✅   |

---

# 📚 Concepts Demonstrated

* Modular Programming
* File Handling
* Data Analysis with Pandas
* Numerical Computing with NumPy
* Statistical Analysis
* Matrix Operations
* CSV File Handling
* Python Functions
* Data Processing
* Console-Based Application Development

---

# 🚀 Future Enhancements

Possible improvements include:

* Database integration (SQLite/MySQL)
* PDF report card generation
* Excel export
* Graphical data visualization
* Attendance management
* Student performance trends
* Subject-wise comparison reports
* Search and filtering enhancements
* Student management system integration

---

# 👨‍💻 Author

**Suyash Utekar**

This project was developed as part of a diploma assignment to demonstrate Python programming, statistical analysis, modular software design, and data processing using NumPy and Pandas.
