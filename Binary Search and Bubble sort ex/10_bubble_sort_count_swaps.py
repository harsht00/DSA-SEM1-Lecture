arr = [5, 1, 4, 2, 8]
swaps = 0
comparisons = 0

for i in range(len(arr) - 1):
    for j in range(len(arr) - 1 - i):
        comparisons += 1
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swaps += 1

print("Sorted list:", arr)
print("Comparisons:", comparisons)
print("Swaps:", swaps)
