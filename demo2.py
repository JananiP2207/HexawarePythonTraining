e_id=101
name="Jannai"
age=25
salary=40000.00
is_active=True

print("Employee ID:", e_id)
print("Employee Name:", name)
print("Employee Age:", age)
print("Employee Salary:", salary)
print("Employee Active Status:", is_active)

print("--------------------------------")

a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
print("The sum of", a, "and", b, "is:", a + b)

print("--------------------------------")

name=input("Enter your name:")
print("uppercase:",name.upper())    
print("lowercase:",name.lower())
print(len(name))

print("--------------------------------")


fruits=["apple","banana","mango", "Orange", "Grapes"]
print("First fruit:",fruits[0])
print("Last fruit:",fruits[-1])

print("--------------------------------")
numbers = (10, 30, 50, 20, 40)

print("Length:", len(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))

print("--------------------------------")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Modulus:", a % b)
else:
    print("Cannot divide by zero")

print("--------------------------------")

length = float(input("Enter length: "))
width = float(input("Enter width: "))

area = length * width
perimeter = 2 * (length + width)

print("Area:", area)
print("Perimeter:", perimeter)

print("--------------------------------")

product = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("Product:", product)
print("Total bill:", total)

print("--------------------------------")

fruits = ["Apple", "Mango", "Banana", "Orange"]

fruit = input("Enter fruit name: ")

if fruit in fruits:
    print("Fruit is available")
else:
    print("Fruit is not available")

print("--------------------------------")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)

print("--------------------------------")
print("CONTROL STATEMENTS")

number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

print("--------------------------------")
num=int(input("number:"))
if num%2==0:
    print("Even number")
else:
    print("Odd number")

print("--------------------------------")
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
if a>b and a>c:
    print(a,"is the largest number")
elif b>a and b>c:
    print(b,"is the largest number")
else:
    print(c,"is the largest number")

print("--------------------------------")
age=int(input("Enter your age:"))
if age>=18:
    print("You are eligible to vote")   
else:
    print("You are not eligible to vote")

print("--------------------------------")
marks=int(input("Enter your marks:"))
if marks <=0 or marks>100:
    print("Invalid marks")
elif marks>=90:
    print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=60:
    print("Grade C")
elif marks>=40:
    print("Grade D")
else:
    print("fail")
print("--------------------------------")

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "admin123":
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Invalid username")

print("--------------------------------")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("Result:", a + b)
    case 2:
        print("Result:", a - b)
    case 3:
        print("Result:", a * b)
    case 4:
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid choice")

print("--------------------------------")
print("loops")
for i in range(1, 101):
    print(i)

print("--------------------------------")
i = 100

while i >= 1:
    print(i)
    i -= 1

print("--------------------------------")
for i in range(1, 51):
    if i % 2 == 0:
        print(i)
print("--------------------------------")
for i in range(2, 51, 2):
    print(i)
print("--------------------------------")
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
print("--------------------------------")
n = int(input("Enter N: "))

total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)

print("--------------------------------")
for i in range(1, 21):
    if i == 15:
        break

    if i % 3 == 0:
        continue

    print(i)

print("--------------------------------")
employees = [101, 102, 103, 104, 105]

search_id = int(input("Enter employee ID: "))

for eid in employees:
    if eid == search_id:
        print("Employee found")
        break
else:
    print("Employee not found")
print("--------------------------------")
print("Variable Scope")
company = "ABC Technologies"  # Global variable

def employee():
    name = "Ravi"             # Local variable

    print("Employee:", name)
    print("Company:", company)

def update_company():
    global company
    company = "XYZ Technologies"

employee()
update_company()
print("Updated company:", company)
print("--------------------------------")

