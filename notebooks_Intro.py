name="Asha"
department="AI and DS"
age=18
cgpa=8.6
print(f"I am {name} from {department}, age {age}, CGPA {cgpa}")

print(type(2026))
print(type(98.5))
print(type("2026"))
print(type(False))
print(type(3>2))

a=float(input())
b=float(input())
c=float(input())
av=(a+b+c)/3
print(f"{av:.2f}")

c=float(input())
f=(c*(9/5))+32
print(f)

l=int(input())
b=int(input())
print(f"Area:{l*b}")
print(f"breadth:{2*(l+b)}")

n=int(input())
print(f"{n//60} hours and {n%60} minutes.")

a=15
b=40
temp=a
a=b
b=temp
print(a)
print(b)

p=float(input())
r=float(input())
t=float(input())
si=(p*r*t)/100
print(f"SI = {si} and total amount = {p+si}")

a=int(input())
im=int(input())
if a>=75 and im>=20:
    print(True)
else:
    print(False)

cp=int(input())
t=int(input())
ap=(cp/t)*100
print(f"Accuracy = {ap:.1f}%")

nd=int(input())
cpd=int(input())
sd=int(input())
fc=nd*cpd
sdc=sd*60
gst=(fc+sd)*0.05
t=fc+sdc+gst
print(f"Food cost = {fc}")
print(f"Specal dinner cost = {sdc}")
print(f"GST = {gst}")
print(f"Grand total = {t:.2f}")



