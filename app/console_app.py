"""
console_app.py

Menu-driven Student Record System.
"""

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


def print_student_table(students):
    """Display students in tabular format."""

    if not students:
        print("\nNo student records found.\n")
        return

    print("\n" + "-" * 50)
    print(f"{'Roll':<10}{'Name':<20}{'Marks':<10}")
    print("-" * 50)

    for student in students:
        print(f"{student.roll:<10}{student.name:<20}{student.marks:<10}")

    print("-" * 50)


def add_student_menu():
    print("\nADD STUDENT")

    name = input("Enter Name : ")

    try:
        roll = int(input("Enter Roll Number : "))
        marks = float(input("Enter Marks : "))
    except ValueError:
        print("\nInvalid input.")
        return

    success, message = add_student(name, roll, marks)
    print(message)


def search_student_menu():
    try:
        roll = int(input("\nEnter Roll Number : "))
    except ValueError:
        print("Invalid Roll Number.")
        return

    student = search_student(roll)

    if student:
        print("\nStudent Found")
        print("----------------")
        print(student)
    else:
        print("\nStudent not found.")


def update_marks_menu():
    try:
        roll = int(input("\nEnter Roll Number : "))
        marks = float(input("Enter New Marks : "))
    except ValueError:
        print("Invalid input.")
        return

    success, message = update_marks(roll, marks)
    print(message)


def delete_student_menu():

    print("\nDelete Student By")

    print("1. Roll Number")
    print("2. Name")

    choice = input("Enter Choice : ")

    if choice == "1":

        try:
            roll = int(input("Enter Roll Number : "))
        except ValueError:
            print("Invalid Roll Number.")
            return

        success, message = delete_by_roll(roll)
        print(message)

    elif choice == "2":

        name = input("Enter Name : ")

        success, message = delete_by_name(name)
        print(message)

    else:
        print("Invalid choice.")


def statistics_menu():
    above90, below35 = get_statistics()

    print("\nStatistics")
    print("---------------------")
    print(f"Students >90 : {above90}")
    print(f"Students <35 : {below35}")


def main():

    while True:

        print("\n")
        print("=" * 55)
        print("        STUDENT RECORD MANAGEMENT SYSTEM")
        print("=" * 55)

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Sort Students by Marks")
        print("7. Students with Marks >75")
        print("8. Export Top 3 Students")
        print("9. Backup Data")
        print("10. Statistics")
        print("11. Exit")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            add_student_menu()

        elif choice == "2":
            students = get_all_students()
            print_student_table(students)

        elif choice == "3":
            search_student_menu()

        elif choice == "4":
            update_marks_menu()

        elif choice == "5":
            delete_student_menu()

        elif choice == "6":
            students = sort_by_marks()
            print_student_table(students)

        elif choice == "7":
            students = students_above_75()
            print_student_table(students)

        elif choice == "8":
            print(export_top_three_students())

        elif choice == "9":
            print(backup_student_data())

        elif choice == "10":
            statistics_menu()

        elif choice == "11":
            print("\nThank you for using Student Record System.")
            break

        else:
            print("\nInvalid Choice. Please try again.")


if __name__ == "__main__":
    main()