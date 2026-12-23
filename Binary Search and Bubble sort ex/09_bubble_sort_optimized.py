arr = [10, 20, 15, 30, 40, 50]

for i in range(len(arr) - 1):
    swapped = False
    for j in range(len(arr) - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    if not swapped:
        break

print("Sorted list:", arr)
