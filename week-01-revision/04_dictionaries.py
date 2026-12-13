
# ==========================================
# AI Engineer Journey
# Week 01 - Python Revision
# Section 5: Python Dictionaries
# ==========================================


# Exercise 1: Create a student dictionary

student = {
    "name": "Sajjad",
    "age": 22,
    "course": "AI Engineering",
    "marks": 90
}

print("Student Name:", student["name"])
print("Course:", student["course"])


# Exercise 2: Add and update information

student["city"] = "Kasur"
student["age"] = 23

print("Updated Student:", student)


# Exercise 3: Dictionary methods

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())


# Exercise 4: Loop through a dictionary

for key, value in student.items():
    print(key, ":", value)


# Exercise 5: Create a nested dictionary

students = {
    "student1": {
        "name": "Ali",
        "marks": 85
    },
    "student2": {
        "name": "Ahmed",
        "marks": 92
    },
    "student3": {
        "name": "Usman",
        "marks": 78
    }
}

for student_id, details in students.items():
    print(
        student_id,
        details["name"],
        details["marks"]
    )


# Exercise 6: Calculate average marks

total = 0

for details in students.values():
    total += details["marks"]

average = total / len(students)

print("Average Marks:", average)

