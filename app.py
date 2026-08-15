import math

print("Hello World")
print("*" * 10)
print("*"*3)

student_count = 1000
print(student_count)

course = "Python Programming"
print(len(course))
print(course[0])
print(course[-1])
print(course[0:3])
print(course[0:])
print(course[:3])
print(course[:])

# \" = "
# \' = '
# \\ = \
course_name = "Python \"Programming"
print(course_name)
course_name1 = "Python \'Programming"
print(course_name1)
course_name2 = "Python \\Programming"
print(course_name2)
course_name3 = "Python \nProgramming"
print(course_name3)

first = "Aravind"
last = "Kokkeragadda"
full = first + " " + last
print(full)
full_name = f"{first} {last}"
print(full_name)
full_name1 = f"{first} {2 + 2}"
print(full_name1)
full_name2 = f"{len(first)} {last}"
print(full_name2)

course1 = " Python programming"
print(course1.upper())
print(course1.lower())
print(course1.title())
print(course1.strip())
print(course1.find("pro"))
print(course1.replace("p", "j"))
print("pro" in course1)
print("swift" not in course1)


print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 ** 3)
print(10 / 3)
print(10 // 3)
print(10 % 3)

print(round(2.9))
print(abs(-2.9))
print(math.ceil(2.2))


x = input("x: ")
y = int(x) + 1
print(f"x: {x} , y: {y}")

fruit = "Apple"
print(fruit[1])
print(fruit[1:-1])

print(bool("False"))
print(bool("Test"))


temperature = 15
if temperature > 30:
    print("It's Warm")
    print("Drink Water")
elif temperature > 20:
    print("It's Nice")
else:
    print("It's Cold")
print("Done")

age = 20
if age >= 18:
    message = "Eligible"
else:
    message = "Not Eligible"
print(message)
# ANOTHER SIMPLE WAY
message1 = "Eligible" if age >= 18 else "Not Eligible"
print(message1)


high_income = False
good_credit = True
student = True
if (high_income or good_credit) and not student:
    print("Eligible")
else:
    print("Not eligible")


# age should be between 18 and 65
age = input("age:")
if int(age) >= 18 and int(age) < 65:
    print("Eligible")
else:
    print("Not eligible")
# another way
age1 = 22
if 18 <= age1 < 65:
    print("Eligible")
else:
    print("Not eligible")


# for loop
for number in range(3):
    print("Anil", number,  number * "*")
for number in range(3):
    print("Anudeep", number+1, (number+1) * "*")
for number in range(1, 4):
    print("Aravind", number, number * "*")
for number in range(1, 10, 2):
    print("Aravind", number, number * "*")
for number in range(1, 10):
    print(number*"*")

# for else
successful = True
for number in range(3):
    print("Attempt")
    if successful:
        print("Successfully completedd")
        break
else:
    print("Attempted 3 times and failed.")

successful = False
for number in range(3):
    print("Attempt")
    if successful:
        print("Successfully completedd")
        break
else:
    print("Attempted 3 times and failed.")


# nested loops
for x in range(5):
    for y in range(3):
        print(f"({x},{y})")


# Iterables
for x in "Aravind":
    print(x)

for y in [1, 2, 3, 4]:
    print(y)


# while loop
number = 100
while number > 0:
    print(number)
    number //= 2  # number = number // 2


command = ""
while command.lower() != "quit":
    command = input(">")
    print("ECHO", command)


# infinite loop
while True:
    command = input(">")
    print("ECHO", command)
    if command.lower() == "quit":
        break


# Exercise
count = 0
for x in range(1, 10):
    if x % 2 == 0:
        count += 1
        print(x)
print(f"We have {count} even numbers")


# Functions
def greet():
    print("Hi There")
    print("Welcome to the team")


greet()


# argumemts
def wish(first_name, last_name):
    print(f"Hi {first_name} {last_name}")
    print("Welcome to the team")


wish("Aravind", "Kokkeragadda")
wish("Imran", "Shaik")


def greeting(name):
    print(f"Hi {name}")


greeting("Aravind")


# keyword arguments
def increment(number, by):
    return number + by


print(increment(2, by=1))


def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


print(multiply(2, 3, 4, 5))
