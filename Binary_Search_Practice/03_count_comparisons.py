# MEDIUM 1: Count comparisons
a = [3, 7, 11, 15, 19, 23, 27, 31, 35, 39]
target = 27
low, high = 0, len(a) - 1
comparisons = 0

while low <= high:
    mid = (low + high) // 2
    comparisons += 1
    if a[mid] == target:
        print("Found at index:", mid)
        break
    elif target > a[mid]:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Not found")

print("Comparisons:", comparisons)
