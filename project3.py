students = []

def add_student():
    student = {}
    student['id'] = input("Enter Student ID: ")
    student['name'] = input("Enter Student Name: ")
    student['age'] = input("Enter Student Age: ")
    student['grade'] = input("Enter Student Grade: ")
    student['dob'] = input("Enter Date of Birth (YYYY-MM-DD): ")
    student['subjects'] = input("Enter Subjects (comma-separated): ").split(",")
    students.append(student)
    print("\nStudent added successfully!\n")

def display_students():
    if not students:
        print("\nNo students found!\n")
        return
    print("\n--- Display All Students ---")
    for s in students:
        print(f"Student ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | "
              f"Grade: {s['grade']} | Subjects: {', '.join(s['subjects'])}")
    print()

def update_student():
    sid = input("Enter Student ID to update: ")
    for s in students:
        if s['id'] == sid:
            print("Updating details...")
            s['name'] = input("Enter Student Name: ")
            s['age'] = input("Enter Student Age: ")
            s['grade'] = input("Enter Student Grade: ")
            s['dob'] = input("Enter Date of Birth (YYYY-MM-DD): ")
            s['subjects'] = input("Enter Subjects (comma-separated): ").split(",")
            print("\nStudent updated successfully!\n")
            return
    print("\nStudent not found!\n")

def delete_student():
    sid = input("Enter Student ID to delete: ")
    for s in students:
        if s['id'] == sid:
            students.remove(s)
            print("\nStudent deleted successfully!\n")
            return
    print("\nStudent not found!\n")

def display_subjects():
    all_subjects = set()
    for s in students:
        all_subjects.update(s['subjects'])
    print("\n--- Subjects Offered ---")
    for sub in all_subjects:
        print(sub.strip())
    print()

def menu():
    while True:
        print("Welcome to the Student Data Organizer")
        print("Select an Option:")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Update Student Information")
        print("4. Delete Student")
        print("5. Display Subjects Offered")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            display_subjects()
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, please try again.\n")

menu()