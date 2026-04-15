student = {}

while True:
    print("\n-----STUDENT MANAGEMENT SYSTEM-----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Results")
    print("4. Exit")    

    Choice = input("Enter your choice: ")

    if Choice == '1':
        name = input("Enter student name: ")
        roll_number = input("Enter roll number: ")
        marks = input("Enter marks: ")
        student[roll_number] = {'name': name, 'marks': marks}
        print("Student added successfully!")

    elif Choice == '2':
        if not student:
            print("No students found.")
        else:
            print("\n-----STUDENT DETAILS-----")
            for roll_number, details in student.items():
                print(f"Roll Number: {roll_number}, Name: {details['name']}, Marks: {details['marks']}")

    elif Choice == '3':
        roll_number = input("Enter roll number to check results: ")
        if roll_number in student:
            print(f"Student Name: {student[roll_number]['name']}, Marks: {student[roll_number]['marks']}")
            if int(student[roll_number]['marks']) >= 50:
                print("Result: Pass")
            else:
                print("Result: Fail")
        else:
            print("Student not found.")
    elif Choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")