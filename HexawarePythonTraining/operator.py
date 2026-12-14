
print(" 6. Arithmetic Operators")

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

print("\n")


print(" 7. Area and Perimeter of a Rectangle")

length = float(input("Enter length: "))
width = float(input("Enter width: "))

area = length * width
perimeter = 2 * (length + width)

print("Area:", area)
print("Perimeter:", perimeter)

print("\n")


print(" 8. Shopping Bill Calculation")

product = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("Product:", product)
print("Total bill:", total)

print("\n")


print(" 9. Membership Operators")

fruits = ["Apple", "Mango", "Banana", "Orange"]

fruit = input("Enter fruit name: ")

if fruit in fruits:
    print("Fruit is available")
else:
    print("Fruit is not available")

print("\n")


print(" 10. Bitwise Operators")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)

print("\n")
print("Control Statements")

print(" 11. Positive, Negative or Zero")

number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

print("\n")


print(" 12. Even or Odd")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

print("\n")


print(" 13. Largest of Three Numbers")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

print("\n")


print(" 14. Voting Eligibility")

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote based on age")
else:
    print("Not eligible to vote based on age")

print("\n")


print(" 15. Student Grade Calculation")

marks = int(input("Enter student marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")

print("\n")


print(" 16. Login Validation Using Nested if")

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "admin123":
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Invalid username")

print("\n")


print(" 17. Calculator Using match-case")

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

print("\n")
