"""
grades.py

This module assigns grades based on student percentages.
"""

import pandas as pd


# ---------------------------------------------------------
# Grade Configuration
# ---------------------------------------------------------

GRADE_BOUNDARIES = [
    (90, "A+"),
    (80, "A"),
    (70, "B+"),
    (60, "B"),
    (50, "C"),
    (35, "D"),
    (0, "Fail")
]


# ---------------------------------------------------------
# Assign Grade
# ---------------------------------------------------------

def assign_grade(percentage: float) -> str:
    """
    Assign grade based on percentage.

    Parameters
    ----------
    percentage : float

    Returns
    -------
    str
        Grade
    """

    for minimum_marks, grade in GRADE_BOUNDARIES:

        if percentage >= minimum_marks:
            return grade

    return "Fail"


# ---------------------------------------------------------
# Pass / Fail Status
# ---------------------------------------------------------

def get_result(percentage: float) -> str:
    """
    Return PASS or FAIL.
    """

    return "PASS" if percentage >= 35 else "FAIL"


# ---------------------------------------------------------
# Add Grades
# ---------------------------------------------------------

def add_grades(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add Grade and Result columns to dataframe.
    """

    graded_df = df.copy()

    graded_df["Grade"] = graded_df["Percentage"].apply(assign_grade)

    graded_df["Result"] = graded_df["Percentage"].apply(get_result)

    return graded_df


# ---------------------------------------------------------
# Grade Distribution
# ---------------------------------------------------------

def grade_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """
    Count students in every grade.
    """

    graded_df = add_grades(df)

    distribution = (
        graded_df["Grade"]
        .value_counts()
        .rename_axis("Grade")
        .reset_index(name="Students")
    )

    grade_order = [
        "A+",
        "A",
        "B+",
        "B",
        "C",
        "D",
        "Fail"
    ]

    distribution["Grade"] = pd.Categorical(
        distribution["Grade"],
        categories=grade_order,
        ordered=True
    )

    distribution = distribution.sort_values("Grade")

    distribution.reset_index(drop=True, inplace=True)

    return distribution


# ---------------------------------------------------------
# Pass / Fail Count
# ---------------------------------------------------------

def pass_fail_count(df: pd.DataFrame) -> dict:
    """
    Return total pass and fail students.
    """

    graded_df = add_grades(df)

    passed = (graded_df["Result"] == "PASS").sum()

    failed = (graded_df["Result"] == "FAIL").sum()

    return {
        "Passed": int(passed),
        "Failed": int(failed)
    }


# ---------------------------------------------------------
# Grade Summary
# ---------------------------------------------------------

def grade_summary(df: pd.DataFrame) -> dict:
    """
    Return summary statistics based on grades.
    """

    graded_df = add_grades(df)

    summary = {}

    grades = [
        "A+",
        "A",
        "B+",
        "B",
        "C",
        "D",
        "Fail"
    ]

    for grade in grades:

        summary[grade] = int(
            (graded_df["Grade"] == grade).sum()
        )

    return summary


# ---------------------------------------------------------
# Merit Students
# ---------------------------------------------------------

def merit_students(df: pd.DataFrame) -> pd.DataFrame:
    """
    Students scoring 90% and above.
    """

    graded_df = add_grades(df)

    return (
        graded_df[graded_df["Percentage"] >= 90]
        .sort_values("Percentage", ascending=False)
        .reset_index(drop=True)
    )


# ---------------------------------------------------------
# Distinction Students
# ---------------------------------------------------------

def distinction_students(df: pd.DataFrame) -> pd.DataFrame:
    """
    Students scoring 75% and above.
    """

    graded_df = add_grades(df)

    return (
        graded_df[graded_df["Percentage"] >= 75]
        .sort_values("Percentage", ascending=False)
        .reset_index(drop=True)
    )


# ---------------------------------------------------------
# First Class Students
# ---------------------------------------------------------

def first_class_students(df: pd.DataFrame) -> pd.DataFrame:
    """
    Students scoring between 60% and 75%.
    """

    graded_df = add_grades(df)

    return (
        graded_df[
            (graded_df["Percentage"] >= 60)
            & (graded_df["Percentage"] < 75)
        ]
        .sort_values("Percentage", ascending=False)
        .reset_index(drop=True)
    )


# ---------------------------------------------------------
# Testing
# ---------------------------------------------------------

if __name__ == "__main__":

    from app.generator import load_students

    students = load_students()

    students = add_grades(students)

    print(students.head())

    print("\nGrade Distribution\n")

    print(grade_distribution(students))

    print("\nPass / Fail Count\n")

    print(pass_fail_count(students))