"""
statistics.py

This module performs statistical analysis on student marks.
"""

import pandas as pd
import numpy as np

from app.generator import SUBJECTS


# ---------------------------------------------------------
# Overall Statistics
# ---------------------------------------------------------

def calculate_statistics(df: pd.DataFrame) -> dict:
    """
    Calculate overall statistics using Percentage.
    """

    percentages = df["Percentage"]

    return {
        "Total Students": len(df),
        "Highest": percentages.max(),
        "Lowest": percentages.min(),
        "Average": round(percentages.mean(), 2),
        "Median": round(percentages.median(), 2),
        "Standard Deviation": round(percentages.std(), 2)
    }


# ---------------------------------------------------------
# Student Counts
# ---------------------------------------------------------

def count_above_75(df: pd.DataFrame) -> int:
    """
    Count students scoring above 75%.
    """

    return len(df[df["Percentage"] > 75])


def count_below_35(df: pd.DataFrame) -> int:
    """
    Count students scoring below 35%.
    """

    return len(df[df["Percentage"] < 35])


def count_between_35_and_75(df: pd.DataFrame) -> int:
    """
    Count students scoring between 35% and 75%.
    """

    return len(
        df[
            (df["Percentage"] >= 35)
            & (df["Percentage"] <= 75)
        ]
    )


# ---------------------------------------------------------
# Student Lists
# ---------------------------------------------------------

def students_above_75(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return students above 75%.
    """

    return (
        df[df["Percentage"] > 75]
        .sort_values("Percentage", ascending=False)
        .reset_index(drop=True)
    )


def students_below_35(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return students below 35%.
    """

    return (
        df[df["Percentage"] < 35]
        .sort_values("Percentage")
        .reset_index(drop=True)
    )


def students_between_35_and_75(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return students between 35% and 75%.
    """

    return (
        df[
            (df["Percentage"] >= 35)
            & (df["Percentage"] <= 75)
        ]
        .sort_values("Percentage", ascending=False)
        .reset_index(drop=True)
    )


# ---------------------------------------------------------
# Top / Bottom Students
# ---------------------------------------------------------

def top_5_students(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return top five students.
    """

    return (
        df.sort_values("Percentage", ascending=False)
        .head(5)
        .reset_index(drop=True)
    )


def bottom_5_students(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return bottom five students.
    """

    return (
        df.sort_values("Percentage")
        .head(5)
        .reset_index(drop=True)
    )


# ---------------------------------------------------------
# Subject Statistics
# ---------------------------------------------------------

def subject_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Statistics for every subject.
    """

    statistics = []

    for subject in SUBJECTS:

        statistics.append({

            "Subject": subject,

            "Highest": df[subject].max(),

            "Lowest": df[subject].min(),

            "Average": round(df[subject].mean(), 2),

            "Median": round(df[subject].median(), 2),

            "Std Dev": round(df[subject].std(), 2)

        })

    return pd.DataFrame(statistics)


# ---------------------------------------------------------
# Subject-wise Toppers
# ---------------------------------------------------------

def subject_toppers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Find topper for every subject.
    """

    toppers = []

    for subject in SUBJECTS:

        topper = df.loc[df[subject].idxmax()]

        toppers.append({

            "Subject": subject,

            "Roll No": topper["Roll No"],

            "Name": topper["Name"],

            "Marks": topper[subject]

        })

    return pd.DataFrame(toppers)


# ---------------------------------------------------------
# Marks Matrix
# ---------------------------------------------------------

def marks_matrix(df: pd.DataFrame) -> np.ndarray:
    """
    Return 50 x 5 marks matrix.
    """

    return df[SUBJECTS].to_numpy()


# ---------------------------------------------------------
# Matrix Statistics
# ---------------------------------------------------------

def matrix_statistics(df: pd.DataFrame) -> dict:
    """
    Perform NumPy matrix calculations.
    """

    matrix = marks_matrix(df)

    return {

        "Shape": matrix.shape,

        "Grand Total": int(np.sum(matrix)),

        "Overall Average": round(np.mean(matrix), 2),

        "Maximum Mark": int(np.max(matrix)),

        "Minimum Mark": int(np.min(matrix)),

        "Median": round(np.median(matrix), 2),

        "Standard Deviation": round(np.std(matrix), 2)

    }


# ---------------------------------------------------------
# Rank Students
# ---------------------------------------------------------

def rank_students(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rank students according to percentage.
    """

    ranked = df.sort_values(
        by="Percentage",
        ascending=False
    ).reset_index(drop=True)

    ranked.insert(0, "Rank", ranked.index + 1)

    return ranked