
students = {}

# CREATE
def create_student():
    reg_no = input("Enter register number: ")
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter student course: ")

    students[reg_no] = {
        "name": name,
        "age": age,
        "course": course
    }

    print("Student added successfully!")


# READ
def read_student():
    if not students:
        print("No student records found!")
        return

    for reg_no, details in students.items():
        print("\nRegister Number:", reg_no)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Course:", details["course"])


# UPDATE
def update_student():
    reg_no = input("Enter register number to update: ")

    if reg_no in students:
        students[reg_no]["name"] = input("Enter new name: ")
        students[reg_no]["age"] = input("Enter new age: ")
        students[reg_no]["course"] = input("Enter new course: ")

        print("Student updated successfully!")
    else:
        print("Student not found!")


# DELETE
def delete_student():
    reg_no = input("Enter register number to delete: ")

    if reg_no in students:
        del students[reg_no]
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# MAIN MENU
while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_student()
    elif choice == "2":
        read_student()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")


