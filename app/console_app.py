"""
console_app.py

Console-based Student Marks Analysis System.
"""

from app.generator import (
    load_students,
    regenerate_dataset
)

from app.statistics import (
    calculate_statistics,
    count_above_75,
    count_below_35,
    count_between_35_and_75,
    students_above_75,
    students_below_35,
    students_between_35_and_75,
    top_5_students,
    bottom_5_students,
    subject_statistics,
    subject_toppers,
    rank_students
)

from app.grades import (
    add_grades,
    grade_distribution,
    pass_fail_count
)

from app.report import (
    report_by_roll,
    print_report_card,
    export_report_cards
)


# ---------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------

def print_menu():
    """Display menu."""

    print("\n" + "=" * 60)
    print("      STUDENT MARKS ANALYSIS SYSTEM")
    print("=" * 60)

    print("1. Generate New Dataset")
    print("2. View All Students")
    print("3. Overall Statistics")
    print("4. Grade Distribution")
    print("5. Pass / Fail Summary")
    print("6. Top 5 Students")
    print("7. Bottom 5 Students")
    print("8. Students Above 75%")
    print("9. Students Below 35%")
    print("10. Students Between 35% and 75%")
    print("11. Subject Statistics")
    print("12. Subject-wise Toppers")
    print("13. Search Report Card")
    print("14. Export Report Cards")
    print("15. Exit")

    print("=" * 60)


def pause():
    input("\nPress Enter to continue...")


# ---------------------------------------------------------
# Main Program
# ---------------------------------------------------------

def main():

    students = add_grades(load_students())

    while True:

        print_menu()

        choice = input("Enter your choice: ")

        # -------------------------------------------------

        if choice == "1":

            students = add_grades(regenerate_dataset())

            print("\nNew dataset generated successfully.")

            pause()

        # -------------------------------------------------

        elif choice == "2":

            print()

            print(rank_students(students))

            pause()

        # -------------------------------------------------

        elif choice == "3":

            stats = calculate_statistics(students)

            print()

            for key, value in stats.items():
                print(f"{key:<22}: {value}")

            print()

            print(f"Above 75%          : {count_above_75(students)}")
            print(f"Below 35%          : {count_below_35(students)}")
            print(
                f"Between 35-75%     : "
                f"{count_between_35_and_75(students)}"
            )

            pause()

        # -------------------------------------------------

        elif choice == "4":

            print()

            print(grade_distribution(students))

            pause()

        # -------------------------------------------------

        elif choice == "5":

            result = pass_fail_count(students)

            print()

            print(f"Passed : {result['Passed']}")
            print(f"Failed : {result['Failed']}")

            pause()

        # -------------------------------------------------

        elif choice == "6":

            print()

            print(top_5_students(students))

            pause()

        # -------------------------------------------------

        elif choice == "7":

            print()

            print(bottom_5_students(students))

            pause()

        # -------------------------------------------------

        elif choice == "8":

            print()

            print(
                students_above_75(students)[
                    [
                        "Roll No",
                        "Name",
                        "Percentage",
                        "Grade"
                    ]
                ]
            )

            pause()

        # -------------------------------------------------

        elif choice == "9":

            print()

            print(
                students_below_35(students)[
                    [
                        "Roll No",
                        "Name",
                        "Percentage",
                        "Grade"
                    ]
                ]
            )

            pause()

        # -------------------------------------------------

        elif choice == "10":

            print()

            print(
                students_between_35_and_75(students)[
                    [
                        "Roll No",
                        "Name",
                        "Percentage",
                        "Grade"
                    ]
                ]
            )

            pause()

        # -------------------------------------------------

        elif choice == "11":

            print()

            print(subject_statistics(students))

            pause()

        # -------------------------------------------------

        elif choice == "12":

            print()

            print(subject_toppers(students))

            pause()

        # -------------------------------------------------

        elif choice == "13":

            try:

                roll = int(
                    input("Enter Roll Number: ")
                )

                student = report_by_roll(
                    students,
                    roll
                )

                print_report_card(student)

            except ValueError:

                print("\nInvalid Roll Number.")

            pause()

        # -------------------------------------------------

        elif choice == "14":

            file_path = export_report_cards(students)

            print()

            print(f"Report exported successfully.")

            print(file_path)

            pause()

        # -------------------------------------------------

        elif choice == "15":

            print()

            print("Thank you for using Student Marks Analysis System.")

            break

        # -------------------------------------------------

        else:

            print("\nInvalid choice.")

            pause()


# ---------------------------------------------------------
# Entry Point
# ---------------------------------------------------------

if __name__ == "__main__":

    main()

    