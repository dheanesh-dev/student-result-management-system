from student import (
    add_student,
    view_students,
    delete_student,
    update_student_marks,
    search_student
)


def show_menu():
    print("\n====== Student Result Management System ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Update Student Marks")
    print("5. Search Student by Roll No")
    print("6. Exit")
    print("=============================================")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            update_student_marks()
        elif choice == "5":
            search_student()
        elif choice == "6":
            print("👋 Exiting program. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Enter 1–6 only")


if __name__ == "__main__":
    main()
