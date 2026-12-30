# HARD 2: Binary search in a descending sorted list
a = [90, 80, 70, 60, 50, 40, 30, 20, 10]
target = 40
low, high = 0, len(a) - 1
position = -1

while low <= high:
    mid = (low + high) // 2
    if a[mid] == target:
        position = mid
        break
    elif target < a[mid]:
        low = mid + 1
    else:
        high = mid - 1

if position != -1:
    print("Found at index:", position)
else:
    print("Not found")
