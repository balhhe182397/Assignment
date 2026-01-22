from service.student_service import StudentService
from util.menu import show_menu


def main():
    service = StudentService()

    while True:
        show_menu()
        choice = input("Choose: ")

        if choice == "1":
            sid = input("Student ID: ")
            name = input("Name: ")
            age = int(input("Age: "))
            service.add_student(sid, name, age)

        elif choice == "2":
            service.display_students()

        elif choice == "0":
            print("Bye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
