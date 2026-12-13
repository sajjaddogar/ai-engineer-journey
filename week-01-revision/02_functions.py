
# ==========================================
# AI Engineer Journey
# Week 01 - Python Revision
# Section 3: Python Functions
# ==========================================


# Exercise 1: Greeting Function

def greet(name):
    print(f"Welcome, {name}!")


greet("Sajjad")


# Exercise 2: Addition Function

def add_numbers(a, b):
    return a + b


result = add_numbers(20, 30)
print("Sum:", result)


# Exercise 3: Even or Odd Function

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


print("10 is", check_even_odd(10))
print("7 is", check_even_odd(7))


# Exercise 4: Average Calculator

def calculate_average(numbers):
    if len(numbers) == 0:
        return None

    return sum(numbers) / len(numbers)


marks = [20, 30, 40]

average = calculate_average(marks)

if average is not None:
    print("Average:", average)
else:
    print("Cannot calculate average of an empty list.")



