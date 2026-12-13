# Exercise 1: Print numbers from 1 to 10

for i in range(1, 11):
    print(i)


# Exercise 2: Print even numbers from 1 to 20

for i in range(1, 21):
    if i % 2 == 0:
        print(i)


# Exercise 3: Calculate sum from 1 to 100

total = 0

for i in range(1, 101):
    total += i

print("Sum:", total)