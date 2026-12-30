# EASY 1: Basic binary search
a = [10, 20, 30, 40, 50, 60]
target = 40
low, high = 0, len(a) - 1
found = False

while low <= high:
    mid = (low + high) // 2
    if a[mid] == target:
        print("Found at index:", mid)
        found = True
        break
    elif target > a[mid]:
        low = mid + 1
    else:
        high = mid - 1

if not found:
    print("Not found")
