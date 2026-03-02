students = []

def add_student():
    print("\n--- Add Student ---")
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    branch = input("Enter branch: ")
    
    student = {
        "name": name,
        "roll": roll,
        "branch": branch
    }
    
    students.append(student)
    print("✅ Student added successfully!\n")

def view_students():
    print("\n--- Student List ---")
    if not students:
        print("No students found.\n")
        return
    
    for student in students:
        print(f"Name: {student['name']}, Roll: {student['roll']}, Branch: {student['branch']}")
    print()

def search_student():
    print("\n--- Search Student ---")
    roll = input("Enter roll number to search: ")
    
    for student in students:
        if student["roll"] == roll:
            print("Student Found:")
            print(f"Name: {student['name']}, Branch: {student['branch']}\n")
            return
    
    print("❌ Student not found.\n")

def delete_student():
    print("\n--- Delete Student ---")
    roll = input("Enter roll number to delete: ")
    
    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            print("🗑 Student deleted successfully!\n")
            return
    
    print("❌ Student not found.\n")

def menu():
    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")
menu()