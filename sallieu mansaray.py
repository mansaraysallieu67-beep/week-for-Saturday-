student_record = []


def student_information():
    id = input("Enter student id: ")
    name = input("Enter student name: ")
    student_year = input("Enter your year level: ")
    lecturer_name = input("Enter yor lecturer name: ")

    student_list = {
        "id": id,
        "name": name,
        "year": student_year,
        "lecturer_name": lecturer_name
    }

    student_record.append(student_list)
    print("Student has been successfully added to the system !")


def view_student():
    if len(student_record) == 0:
        print("No student added to the system.")

    else:
        print("*" * 50)
        for student_list in student_record:
            print("student name: ", student_list["name"])
            print("student id: ", student_list["id"])
            print("student is in year: ", student_list["year"])
            print("Student lecturer name is: ", student_list["lecturer_name"])
        print("*" * 50)


while True:
    print("$" * 50)
    print("STUDENT RECORD MANAGEMENT SYSTEM")
    print("%" * 50)

    print("1. To add student")
    print("2. To check for student")
    print("3. exit")

    choice = input("Enter a choice between 1 to 3: ")
    if choice == "1":
        student_information()
    elif choice == "2":
        view_student()

    elif choice == "3":
        print("Good bye......")
        break
    else:
        print("invalid choice inputed please try again")