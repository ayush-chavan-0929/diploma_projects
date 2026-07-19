"""
file_handler.py

Handles all file operations.
"""

import os
import shutil

from app.student import Student


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

DATA_FILE = os.path.join(DATA_DIR, "student_data.txt")
BACKUP_FILE = os.path.join(DATA_DIR, "backup.txt")
TOP3_FILE = os.path.join(DATA_DIR, "top3_students.txt")


def create_file_if_not_exists():
    """
    Create the data file if it doesn't exist.
    """
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w"):
            pass


def load_students():
    """
    Read all students from the data file.
    Returns a list of Student objects.
    """
    create_file_if_not_exists()

    students = []

    with open(DATA_FILE, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            students.append(Student.from_file_string(line))

    return students


def save_students(students):
    """
    Save all students to the data file.
    Overwrites existing file.
    """
    with open(DATA_FILE, "w") as file:
        for student in students:
            file.write(student.to_file_string() + "\n")


def add_student_to_file(student):
    """
    Append one student to the data file.
    """
    create_file_if_not_exists()

    with open(DATA_FILE, "a") as file:
        file.write(student.to_file_string() + "\n")


def backup_data():
    """
    Create backup.txt containing all student data.
    """
    create_file_if_not_exists()
    shutil.copy(DATA_FILE, BACKUP_FILE)


def export_top3(students):
    """
    Export top 3 students to top3_students.txt
    """

    top_students = sorted(
        students,
        key=lambda s: s.marks,
        reverse=True
    )[:3]

    with open(TOP3_FILE, "w") as file:
        for student in top_students:
            file.write(student.to_file_string() + "\n")