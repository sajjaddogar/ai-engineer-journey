
# ==========================================
# AI Engineer Journey
# Week 01 - Python Revision
# Section 4: Lists and List Operations
# ==========================================


# Exercise 1: Create and access a list

students = ["Ali", "Ahmed", "Sajjad", "Usman"]

print("First student:", students[0])
print("Last student:", students[-1])
print("All students:", students)


# Exercise 2: Add and remove elements

fruits = ["Apple", "Banana", "Mango"]

fruits.append("Orange")
fruits.insert(1, "Grapes")
fruits.remove("Banana")

print("Updated fruits:", fruits)


# Exercise 3: Calculate marks statistics

marks = [75, 80, 90, 65, 85]

total = sum(marks)
average = total / len(marks)

print("Total marks:", total)
print("Average marks:", average)
print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))


# Exercise 4: Sort a list

numbers = [45, 12, 89, 23, 67]

numbers.sort()

print("Ascending:", numbers)

numbers.sort(reverse=True)

print("Descending:", numbers)


# Exercise 5: Find even numbers

numbers = [10, 15, 20, 25, 30, 35, 40]

for number in numbers:
    if number % 2 == 0:
        print(number)
