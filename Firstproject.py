students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        roll = int(input("Enter roll number: "))
        name = input("Enter name: ")
        marks = int(input("Enter marks: "))

        student = [roll, name, marks]
        students.append(student)

        print("Student added successfully!")

    elif choice == 2:
        if len(students) == 0:
            print("No students found")
        else:
            print("\n--- All Students ---")
            for student in students:
                print("Roll:", student[0])
                print("Name:", student[1])
                print("Marks:", student[2])
                print("------")

    elif choice == 3:
        search_name = input("Enter name to search: ")
        found = False

        for student in students:
            if student[1] == search_name:
                print("Roll:", student[0])
                print("Name:", student[1])
                print("Marks:", student[2])
                found = True
                break

        if not found:
            print("Student not found")

    elif choice == 4:
        roll_to_delete = int(input("Enter roll number to delete: "))
        found = False

        for i, student in enumerate(students):
            if student[0] == roll_to_delete:
                del students[i]
                found = True
                print("Student deleted successfully!")
                break

        if not found:
            print("Student not found")

    elif choice == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")
