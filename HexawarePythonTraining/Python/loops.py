
print(" 18. Print Numbers from 1 to 100 Using for")

for i in range(1, 101):
    print(i)

print("\n")


print(" 19. Print Numbers from 100 to 1 Using while")

i = 100

while i >= 1:
    print(i)
    i -= 1

print("\n")


print(" 20. Print Even Numbers Between 1 and 50")

for i in range(1, 51):
    if i % 2 == 0:
        print(i)

print("\n")


print(" 21. Multiplication Table")

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

print("\n")


print(" 22. Sum of First N Natural Numbers")

n = int(input("Enter N: "))

total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)

print("\n")


print(" 23. break and continue")

for i in range(1, 21):
    if i == 15:
        break

    if i % 3 == 0:
        continue

    print(i)

print("\n")


print(" 24. Employee Search Using Loop else")

employees = [101, 102, 103, 104, 105]

search_id = int(input("Enter employee ID: "))

for eid in employees:
    if eid == search_id:
        print("Employee found")
        break
else:
    print("Employee not found")

print("\n")
