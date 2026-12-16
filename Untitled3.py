import math

r = 7
area = math.pi * r ** 2

print(f"Area: {area:.2f}")

a, b, c = 12, 45, 30

largest = a

if b > largest:
    largest = b

if c > largest:
    largest = c

print("Largest:", largest)

cgpa = 8.6

print("Percentage:", cgpa * 10)
print("Percentage:", cgpa * 9.5)

sentences = [
    "Hello World",
    "Python Programming",
    "Artificial Intelligence"
]

for text in sentences:
    count = 0

    for ch in text.lower():
        if ch in "aeiou":
            count += 1

    print(text, ":", count)

numbers = [23, 45, 12, 67, 34, 89]

low = min(numbers)
high = max(numbers)
avg = sum(numbers) / len(numbers)

print("Minimum:", low)
print("Maximum:", high)
print("Average:", avg)

import random

doubles = 0

for i in range(10):
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    print(dice1, dice2)

    if dice1 == dice2:
        doubles += 1

print("Number of doubles:", doubles)

with open("todo.txt", "w") as f:
    f.write("Complete homework\n")
    f.write("Study Python\n")
    f.write("Practice coding\n")

with open("todo.txt", "a") as f:
    f.write("Revise concepts\n")

with open("todo.txt", "r") as f:
    for i, task in enumerate(f, start=1):
        print(i, task.strip())

while True:
    try:
        a = float(input("Enter first number: "))
        break
    except ValueError:
        print("Enter a valid number!")

while True:
    try:
        b = float(input("Enter second number: "))
        break
    except ValueError:
        print("Enter a valid number!")

print("Sum:", a + b)

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("Division:", a / b)

except ValueError:
    print("Enter numbers only!")

except ZeroDivisionError:
    print("Cannot divide by zero!")

actual = ["rock", "paper", "scissors", "rock", "paper"]

predicted = ["rock", "paper", "rock", "rock", "scissors"]

correct = 0

for a, p in zip(actual, predicted):
    if a == p:
        correct += 1

accuracy = (correct / len(actual)) * 100

print("Accuracy:", accuracy)

questions = {
    "What does AI stand for?": "artificial intelligence",
    "Which language are we learning?": "python",
    "Which keyword creates a function?": "def",
    "Which data type stores key-value pairs?": "dictionary",
    "Which keyword sends a value back?": "return"
}

name = input("Enter your name: ")

score = 0

for question, answer in questions.items():

    reply = input(question + " ")

    if reply.strip().lower() == answer:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("\nYour score:", score, "/ 5")

if score == 5:
    print("Excellent!")

elif score >= 3:
    print("Good!")

else:
    print("Keep practising!")

with open("scores.txt", "a") as f:
    f.write(name + ", " + str(score) + "/5\n")

print("Score saved successfully!")



