n=int(input())
if n%2!=0:
    print("ODD")
else:
    print("EVEN")

a=int(input())
b=int(input())
c=int(input())
if a>b and a>c:
    print(a)
elif b>a and b>c:
    print(b)
else:
    print(c)

n=int(input())
t=0
if n<=100:
    t=0
elif n<=200:
    t=n*2.25
else:
    t=100*2.25+(n-200)*4.50
print(t)

n=int(input())
if (n%4==0 and n%100!=0) or n%400==0:
    print("Leap year")
else:
    print("Not leap year")

n=int(input())
s=0
for i in range(1,n+1):
    s+=i
print(s)

for i in range(1,51):
    if i%3==0 and i%5==0:
        print(i)

n=int(input())
f=1
for i in range(1,n+1):
    f*=i
print(f)

n=int(input())
c=0
while n>0:
    c+=1
    n=n//10
print(c)

n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

n=int(input())
p=0
for i in range(2,n):
    if n%i==0:
        p=1
        print("not prime")
        break
if p==0:
    print("prime")

import random
secret = random.randint(1, 50)
s=0
for i in range(7):
    n=int(input())
    if n>secret:
        print("Too high")
    elif n<secret:
        print("Too low")
    else:
        print("correct")
        s=1
        break
if s==0:
    print(f"Correct answer is {secret}")



