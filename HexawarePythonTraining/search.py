print("Linear Search")

def linearsearch(a, target):
    for i in range(len(a)):
        if a[i] == target:
            return i

    return -1


print(linearsearch([10, 20, 30, 40, 50], 30))

print("\n")
print("Binary Search")

def binarysearch(a, target):
    low = 0
    high = len(a) - 1

    while low <= high:
        mid = (low + high) // 2

        if a[mid] == target:
            return mid

        elif a[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1

print(binarysearch([10, 20, 30, 40, 50], 40))


print("\n")
print("Find Binary")
def find_binary(sorted_items, goal):
    start, end = 0, len(sorted_items) - 1
    while start <= end:
        mid = (start + end) // 2
        if sorted_items[mid] == goal:
            return mid
        elif sorted_items[mid] < goal:
            start = mid + 1
        else:
            end = mid - 1
    return -1

numbers = [10, 25, 30, 45, 50]
target = 30
found_index = -1



print("\n")
print("Find Linear")

for i in range(len(numbers)):
    if numbers[i] == target:
        found_index = i
        break

print(found_index)  # Output: 2
print("\n") 

def find_linear(items, goal):
    for pos, val in enumerate(items):
        if val == goal:
            return pos
    return -1


