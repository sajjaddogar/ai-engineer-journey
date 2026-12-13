
# Student Management System

# List to manage all student records
students = []


# 1. Function to Add Student
def add_student():
    name = input("Enter student name: ")

    marks = float(input("Enter marks: "))

    # Dictionary to store student information
    student = {
        "name": name,
        "marks": marks
    }

    # Add dictionary to the list
    students.append(student)

    print("\nStudent added successfully!")


# 2. Function to View Students
def view_students():
    if len(students) == 0:
        print("\nNo students found!")
    else:
        print("\nStudents:")

        for student in students:
            print(student["name"], ":", student["marks"])


# 3. Function to Calculate Average
def calculate_average():
    if len(students) == 0:
        print("\nNo student records available!")
    else:
        total = 0

        for student in students:
            total += student["marks"]

        average = total / len(students)

        print("\nAverage Marks:", average)


# 4. Function to Find Top Student
def find_top_student():
    if len(students) == 0:
        print("\nNo student records available!")
    else:
        top_student = students[0]

        for student in students:
            if student["marks"] > top_student["marks"]:
                top_student = student

        print("\nTop Student:", top_student["name"])
        print("Marks:", top_student["marks"])


# Main Program
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Calculate Average")
    print("4. Find Top Student")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        find_top_student()

    elif choice == "5":
        print("\nThank you for using Student Management System!")
        break

    else:
        print("\nInvalid choice! Please try again.")
