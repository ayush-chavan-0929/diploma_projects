"""
report.py

This module generates report cards for students.
"""

import os
import pandas as pd

from app.generator import SUBJECTS
from app.grades import add_grades

# ---------------------------------------------------------
# File Paths
# ---------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")

REPORT_FILE = os.path.join(DATA_DIR, "report_cards.csv")


# ---------------------------------------------------------
# Generate Report Cards
# ---------------------------------------------------------

def generate_report_cards(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate report cards for all students.
    """

    report_df = add_grades(df)

    columns = [
        "Roll No",
        "Name",
        *SUBJECTS,
        "Total",
        "Average",
        "Percentage",
        "Grade",
        "Result"
    ]

    return report_df[columns]


# ---------------------------------------------------------
# Get Report Card by Roll Number
# ---------------------------------------------------------

def report_by_roll(df: pd.DataFrame, roll_number: int):
    """
    Return report card of a student using roll number.
    """

    report_df = generate_report_cards(df)

    result = report_df[
        report_df["Roll No"] == roll_number
    ]

    if result.empty:
        return None

    return result.iloc[0]


# ---------------------------------------------------------
# Get Report Card by Name
# ---------------------------------------------------------

def report_by_name(df: pd.DataFrame, name: str):
    """
    Return report card using student name.
    """

    report_df = generate_report_cards(df)

    result = report_df[
        report_df["Name"].str.lower() == name.lower()
    ]

    if result.empty:
        return None

    return result.iloc[0]


# ---------------------------------------------------------
# Export Report Cards
# ---------------------------------------------------------

def export_report_cards(df: pd.DataFrame):
    """
    Export all report cards to CSV.
    """

    os.makedirs(DATA_DIR, exist_ok=True)

    report_df = generate_report_cards(df)

    report_df.to_csv(REPORT_FILE, index=False)

    return REPORT_FILE


# ---------------------------------------------------------
# Print Report Card
# ---------------------------------------------------------

def print_report_card(student):
    """
    Nicely formatted report card.
    """

    if student is None:

        print("\nStudent not found.\n")

        return

    print("\n")
    print("=" * 55)
    print("               STUDENT REPORT CARD")
    print("=" * 55)

    print(f"Roll Number : {student['Roll No']}")
    print(f"Name        : {student['Name']}")

    print("-" * 55)

    for subject in SUBJECTS:

        print(f"{subject:<12}: {student[subject]}")

    print("-" * 55)

    print(f"{'Total':<12}: {student['Total']}")
    print(f"{'Average':<12}: {student['Average']}")
    print(f"{'Percentage':<12}: {student['Percentage']}%")
    print(f"{'Grade':<12}: {student['Grade']}")
    print(f"{'Result':<12}: {student['Result']}")

    print("=" * 55)
    print()


# ---------------------------------------------------------
# Topper Report
# ---------------------------------------------------------

def topper_report(df: pd.DataFrame):
    """
    Return topper report card.
    """

    report_df = generate_report_cards(df)

    topper = report_df.sort_values(
        by="Percentage",
        ascending=False
    ).iloc[0]

    return topper


# ---------------------------------------------------------
# Failed Students Report
# ---------------------------------------------------------

def failed_students(df: pd.DataFrame):
    """
    Return all failed students.
    """

    report_df = generate_report_cards(df)

    return report_df[
        report_df["Result"] == "FAIL"
    ].reset_index(drop=True)


# ---------------------------------------------------------
# Passed Students Report
# ---------------------------------------------------------

def passed_students(df: pd.DataFrame):
    """
    Return all passed students.
    """

    report_df = generate_report_cards(df)

    return report_df[
        report_df["Result"] == "PASS"
    ].reset_index(drop=True)


# ---------------------------------------------------------
# Subject-wise Marks Sheet
# ---------------------------------------------------------

def marks_sheet(df: pd.DataFrame):
    """
    Return marks sheet.
    """

    columns = [
        "Roll No",
        "Name",
        *SUBJECTS
    ]

    return df[columns]


# ---------------------------------------------------------
# Testing
# ---------------------------------------------------------

if __name__ == "__main__":

    from app.generator import load_students

    students = load_students()

    report_cards = generate_report_cards(students)

    print(report_cards.head())

    print("\n")

    student = report_by_roll(students, 1001)

    print_report_card(student)

    export_report_cards(students)

    print("Report cards exported successfully.")