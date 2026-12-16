a=input().lower()
b=a[::-1]
if a==b:
    print("Palindrome")
else:
    print("Not a palindrome")

a=input().lower()
c=0
for l in a:
    if l in "aeiou":
        c+=1
print(c)

s=input()
a=s.index('@')
w=s[:a]
d=s[a+1:]
print(w)
print(d)

marks=[56,78,91,45,67,88,39,72]
print(max(marks))
print(min(marks))
print(sum(marks)/len(marks))
h=0
for mark in marks:
    if mark>=50:
        h+=1
print(h)

rn = [105, 101, 103, 101, 108, 105, 110]

list = []

for i in rn:
    if i not in list:
        list.append(i)

print(list)

e = [i for i in range(1, 21) if i % 2 == 0]

o = [i for i in range(1, 21) if i % 2 != 0]

print("Even:", e)
print("Odd:", o)

phone_book = {
    "Asha": "9876543210",
    "Ravi": "9876543211",
    "Kiran": "9876543212",
    "Meena": "9876543213"
}

name = input("Enter name: ")

print(phone_book.get(name, "Not found"))

sentence = input("Enter a sentence: ")

words = sentence.lower().split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

for word, frequency in count.items():
    print(word, frequency) 

a = {"Python", "AI", "Drones", "Robotics"}
b = {"AI", "IoT", "Python", "Design"}

print("Common:", a & b)

print("All:", a | b)

print("Only student A:", a - b)

spam = {"win", "free", "prize", "click", "offer", "lottery"}

message = input("Enter message: ").lower().split()

count = 0

for word in message:
    if word in spam:
        count += 1

print("Spam words:", count)

if count >= 2:
    print("SPAM")
else:
    print("NOT SPAM")


results = {
    "Asha": [88, 92, 79],
    "Ravi": [45, 60, 52],
    "Kiran": [35, 48, 41],
    "Meena": [95, 89, 97],
    "Arun": [70, 66, 58]
}

passed = 0
topper = ""
highest = 0

for name, marks in results.items():

    total = sum(marks)
    avg = total / len(marks)

    if min(marks) >= 50:
        result = "Pass"
        passed += 1
    else:
        result = "Fail"

    print("Name:", name)
    print("Total:", total)
    print("Average:", round(avg, 2))
    print("Result:", result)
    print()

    if total > highest:
        highest = total
        topper = name

print("Class Topper:", topper)
print("Highest Total:", highest)

percentage = (passed / len(results)) * 100

print("Pass Percentage:", percentage, "%")



