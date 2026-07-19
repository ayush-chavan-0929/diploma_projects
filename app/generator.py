"""
generator.py

This module is responsible for generating student data and
creating a 5-subject marks matrix.
"""

import os
import random
import pandas as pd

# ---------------------------------------------------------
# File Paths
# ---------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")

CSV_FILE = os.path.join(DATA_DIR, "students.csv")


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

SUBJECTS = [
    "Math",
    "Science",
    "English",
    "History",
    "Computer"
]


FIRST_NAMES = [
    "Rahul", "Priya", "Amit", "Sneha", "Rohan",
    "Anjali", "Karan", "Pooja", "Neha", "Vikas",
    "Arjun", "Simran", "Ritika", "Akash", "Nikhil",
    "Sakshi", "Meera", "Yash", "Riya", "Aman",
    "Tanvi", "Aditya", "Shreya", "Harsh", "Kunal",
    "Isha", "Rakesh", "Divya", "Mohit", "Komal",
    "Nitin", "Sonal", "Abhishek", "Kavya", "Ayush",
    "Manish", "Payal", "Siddharth", "Aarti", "Varun",
    "Bhavna", "Deepak", "Mansi", "Ritesh", "Preeti",
    "Om", "Suyash", "Aryan", "Palak", "Rohit"
]


LAST_NAMES = [
    "Sharma", "Patel", "Verma", "Singh", "Gupta",
    "Joshi", "Kulkarni", "Deshmukh", "Yadav", "Mishra",
    "Nair", "Iyer", "Reddy", "Chauhan", "Kumar",
    "Jain", "Malhotra", "Saxena", "Pandey", "Shinde"
]


# ---------------------------------------------------------
# Utility Functions
# ---------------------------------------------------------

def create_data_directory():
    """
    Creates the data directory if it doesn't exist.
    """

    os.makedirs(DATA_DIR, exist_ok=True)


def generate_student_name():
    """
    Generates a random student name.
    """

    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)

    return f"{first} {last}"


# ---------------------------------------------------------
# Student Data Generation
# ---------------------------------------------------------

def generate_students(num_students: int = 50) -> pd.DataFrame:
    """
    Generates student details with random marks.

    Returns
    -------
    DataFrame
    """

    create_data_directory()

    students = []

    for i in range(1, num_students + 1):

        student = {
            "Roll No": 1000 + i,
            "Name": generate_student_name()
        }

        total = 0

        for subject in SUBJECTS:

            marks = random.randint(0, 100)

            student[subject] = marks

            total += marks

        average = round(total / len(SUBJECTS), 2)

        percentage = round((total / (len(SUBJECTS) * 100)) * 100, 2)

        student["Total"] = total
        student["Average"] = average
        student["Percentage"] = percentage

        students.append(student)

    df = pd.DataFrame(students)

    return df


# ---------------------------------------------------------
# CSV Operations
# ---------------------------------------------------------

def save_students(df: pd.DataFrame):
    """
    Saves student data to CSV.
    """

    create_data_directory()

    df.to_csv(CSV_FILE, index=False)


def load_students() -> pd.DataFrame:
    """
    Loads student data.

    If file doesn't exist,
    automatically generates fresh data.
    """

    create_data_directory()

    if not os.path.exists(CSV_FILE):

        df = generate_students()

        save_students(df)

        return df

    return pd.read_csv(CSV_FILE)


# ---------------------------------------------------------
# Regenerate Dataset
# ---------------------------------------------------------

def regenerate_dataset(num_students: int = 50):
    """
    Generates a completely new dataset.
    """

    df = generate_students(num_students)

    save_students(df)

    return df


# ---------------------------------------------------------
# Main (Testing)
# ---------------------------------------------------------

if __name__ == "__main__":

    df = regenerate_dataset()

    print(df.head())

    print("\nDataset generated successfully!")

    print(f"\nSaved to:\n{CSV_FILE}")