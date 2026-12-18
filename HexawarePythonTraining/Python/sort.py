n =[1,3,6,8,9,10,2]
n.sort()
print(n)

print("\n")
print("Bubble Sort")

def bubblesort(a):
    n = len(a)

    for i in range(n-1):
        swapped = False
        for j in range (n-1-i):
            if a[j]>a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]
                swapped = True
        if not swapped:
            break
    return a

print(bubblesort([10,22,1,2,3,5,37]))


print("\n")
print("Insertion Sort")

def insertionsort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a

print(insertionsort([10, 22, 1, 2, 3, 5, 37]))


print("\n")
print("Selection Sort")

def selectionsort(a):
    n = len(a)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if a[j] < a[min_index]:
                min_index = j

        a[i], a[min_index] = a[min_index], a[i]

    return a
print(selectionsort([10, 22, 1, 2, 3, 5, 37]))

print("\n")
print("Quick Sort")

def partition(arr, low, high):
    pivot = arr[high]  # Choosing the last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)   # Sort left side
        quick_sort(arr, pi + 1, high)  # Sort right side

# Example usage
data = [10, 7, 8, 9, 1, 5]
quick_sort(data, 0, len(data) - 1)
print("Quick Sorted:", data)

print("\n")
print("Merge Sort")

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        # Recursively sort both halves
        merge_sort(left_half)
        merge_sort(right_half)

        # Merge the sorted halves
        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        # Copy any remaining elements
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1

# Example usage
data = [38, 27, 43, 3, 9, 82, 10]
merge_sort(data)
print("Merge Sorted:", data)