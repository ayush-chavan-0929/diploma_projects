"""
operations.py

Business logic for Student Record System.
"""

from app.student import Student
from app.file_handler import (
    load_students,
    save_students,
    add_student_to_file,
    backup_data,
    export_top3
)


# -----------------------------
# Add Student
# -----------------------------
def add_student(name, roll, marks):
    students = load_students()

    # Check duplicate roll number
    for student in students:
        if student.roll == roll:
            return False, "Roll number already exists."

    new_student = Student(name=name, roll=roll, marks=marks)
    add_student_to_file(new_student)

    return True, "Student added successfully."


# -----------------------------
# View Students
# -----------------------------
def get_all_students():
    return load_students()


# -----------------------------
# Search Student
# -----------------------------
def search_student(roll):
    students = load_students()

    for student in students:
        if student.roll == roll:
            return student

    return None


# -----------------------------
# Update Marks
# -----------------------------
def update_marks(roll, new_marks):
    students = load_students()

    for student in students:
        if student.roll == roll:
            student.marks = new_marks
            save_students(students)
            return True, "Marks updated successfully."

    return False, "Student not found."


# -----------------------------
# Delete by Roll
# -----------------------------
def delete_by_roll(roll):
    students = load_students()

    updated_students = [
        student for student in students
        if student.roll != roll
    ]

    if len(updated_students) == len(students):
        return False, "Student not found."

    save_students(updated_students)
    return True, "Student deleted successfully."


# -----------------------------
# Delete by Name
# -----------------------------
def delete_by_name(name):
    students = load_students()

    updated_students = [
        student for student in students
        if student.name.lower() != name.lower()
    ]

    if len(updated_students) == len(students):
        return False, "Student not found."

    save_students(updated_students)

    return True, "Student deleted successfully."


# -----------------------------
# Sort by Marks
# -----------------------------
def sort_by_marks():
    students = load_students()

    return sorted(
        students,
        key=lambda student: student.marks,
        reverse=True
    )


# -----------------------------
# Students Above 75
# -----------------------------
def students_above_75():
    students = load_students()

    return [
        student
        for student in students
        if student.marks > 75
    ]


# -----------------------------
# Statistics
# -----------------------------
def get_statistics():
    students = load_students()

    above_90 = 0
    below_35 = 0

    for student in students:
        if student.marks > 90:
            above_90 += 1

        if student.marks < 35:
            below_35 += 1

    return above_90, below_35


# -----------------------------
# Export Top 3
# -----------------------------
def export_top_three_students():
    students = load_students()

    export_top3(students)

    return "Top 3 students exported successfully."


# -----------------------------
# Backup
# -----------------------------
def backup_student_data():
    backup_data()

    return "Backup created successfully."