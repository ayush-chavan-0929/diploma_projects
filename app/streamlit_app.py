"""
streamlit_app.py

Streamlit UI for Student Record System.
"""

import pandas as pd
import streamlit as st

from app.operations import (
    add_student,
    get_all_students,
    search_student,
    update_marks,
    delete_by_roll,
    delete_by_name,
    sort_by_marks,
    students_above_75,
    export_top_three_students,
    backup_student_data,
    get_statistics
)

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------

st.set_page_config(
    page_title="Student Record System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Record Management System")
st.markdown("---")


# ----------------------------------------------------
# Helper Function
# ----------------------------------------------------

def students_to_dataframe(students):
    """
    Convert Student objects to Pandas DataFrame.
    """

    if not students:
        return pd.DataFrame(
            columns=["Roll Number", "Name", "Marks"]
        )

    data = []

    for student in students:
        data.append({
            "Roll Number": student.roll,
            "Name": student.name,
            "Marks": student.marks
        })

    return pd.DataFrame(data)


# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "➕ Add Student",
        "📋 View Students",
        "🔍 Search Student",
        "✏ Update Marks",
        "🗑 Delete Student",
        "📊 Analytics",
        "📁 Export & Backup"
    ]
)

# ====================================================
# HOME
# ====================================================

if menu == "🏠 Home":

    students = get_all_students()

    total_students = len(students)

    if students:
        average_marks = round(
            sum(student.marks for student in students) / total_students,
            2
        )

        highest_marks = max(student.marks for student in students)
        lowest_marks = min(student.marks for student in students)

    else:
        average_marks = 0
        highest_marks = 0
        lowest_marks = 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", total_students)
    col2.metric("Average Marks", average_marks)
    col3.metric("Highest Marks", highest_marks)
    col4.metric("Lowest Marks", lowest_marks)

    st.markdown("---")

    st.subheader("Student Records")

    df = students_to_dataframe(students)

    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )

# ====================================================
# ADD STUDENT
# ====================================================

elif menu == "➕ Add Student":

    st.subheader("Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")

        roll = st.number_input(
            "Roll Number",
            min_value=1,
            step=1
        )

        marks = st.number_input(
            "Marks",
            min_value=0.0,
            max_value=100.0,
            step=1.0
        )

        submitted = st.form_submit_button("Add Student")

        if submitted:

            success, message = add_student(
                name=name.strip(),
                roll=int(roll),
                marks=float(marks)
            )

            if success:
                st.success(message)
            else:
                st.error(message)

# ====================================================
# VIEW STUDENTS
# ====================================================

elif menu == "📋 View Students":

    st.subheader("All Students")

    students = get_all_students()

    if students:

        df = students_to_dataframe(students)

        search = st.text_input(
            "Search by Name"
        )

        if search:

            df = df[
                df["Name"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No student records found.")

# ====================================================
# SEARCH STUDENT
# ====================================================

elif menu == "🔍 Search Student":

    st.subheader("Search Student")

    roll = st.number_input(
        "Enter Roll Number",
        min_value=1,
        step=1
    )

    if st.button("Search"):

        student = search_student(int(roll))

        if student:

            st.success("Student Found")

            st.write(f"**Name :** {student.name}")
            st.write(f"**Roll Number :** {student.roll}")
            st.write(f"**Marks :** {student.marks}")

        else:
            st.error("Student not found.")


# ====================================================
# UPDATE MARKS
# ====================================================

elif menu == "✏ Update Marks":

    st.subheader("Update Student Marks")

    roll = st.number_input(
        "Roll Number",
        min_value=1,
        step=1,
        key="update_roll"
    )

    new_marks = st.number_input(
        "New Marks",
        min_value=0.0,
        max_value=100.0,
        step=1.0,
        key="update_marks"
    )

    if st.button("Update Marks"):

        success, message = update_marks(
            int(roll),
            float(new_marks)
        )

        if success:
            st.success(message)
        else:
            st.error(message)


# ====================================================
# DELETE STUDENT
# ====================================================

elif menu == "🗑 Delete Student":

    st.subheader("Delete Student")

    delete_option = st.radio(
        "Delete By",
        [
            "Roll Number",
            "Name"
        ]
    )

    if delete_option == "Roll Number":

        roll = st.number_input(
            "Roll Number",
            min_value=1,
            step=1,
            key="delete_roll"
        )

        if st.button("Delete Student"):

            success, message = delete_by_roll(
                int(roll)
            )

            if success:
                st.success(message)
            else:
                st.error(message)

    else:

        name = st.text_input("Student Name")

        if st.button("Delete Student"):

            success, message = delete_by_name(name)

            if success:
                st.success(message)
            else:
                st.error(message)


# ====================================================
# ANALYTICS
# ====================================================

elif menu == "📊 Analytics":

    st.subheader("Student Analytics")

    tab1, tab2, tab3 = st.tabs(
        [
            "Sorted by Marks",
            "Marks > 75",
            "Statistics"
        ]
    )

    # -----------------------------------------
    # TAB 1
    # -----------------------------------------

    with tab1:

        students = sort_by_marks()

        df = students_to_dataframe(students)

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

    # -----------------------------------------
    # TAB 2
    # -----------------------------------------

    with tab2:

        students = students_above_75()

        df = students_to_dataframe(students)

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )
    # -----------------------------------------
    # TAB 3
    # -----------------------------------------

    with tab3:

        above90, below35 = get_statistics()

        col1, col2 = st.columns(2)

        col1.metric(
            "Students > 90",
            above90
        )

        col2.metric(
            "Students < 35",
            below35
        )

        students = get_all_students()

        if students:

            chart_df = students_to_dataframe(students)

            st.markdown("### Student Marks")

            chart_df = chart_df.set_index("Name")

            st.bar_chart(chart_df["Marks"])


# ====================================================
# EXPORT & BACKUP
# ====================================================

elif menu == "📁 Export & Backup":

    st.subheader("Export & Backup")

    col1, col2 = st.columns(2)

    # -----------------------------------------
    # Export Top 3
    # -----------------------------------------

    with col1:

        st.markdown("### Export Top 3 Students")

        if st.button("Export"):

            message = export_top_three_students()

            st.success(message)

            st.info(
                "Data exported to top3_students.txt"
            )

    # -----------------------------------------
    # Backup
    # -----------------------------------------

    with col2:

        st.markdown("### Backup Student Data")

        if st.button("Create Backup"):

            message = backup_student_data()

            st.success(message)

            st.info(
                "Backup created as backup.txt"
            )