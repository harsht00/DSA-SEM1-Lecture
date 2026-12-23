arr = [90, 75, 60, 45, 30, 15, 5]
target = int(input("Enter value: "))
low, high = 0, len(arr) - 1
position = -1

while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        position = mid
        break
    elif target > arr[mid]:
        high = mid - 1
    else:
        low = mid + 1

print("Found at index:", position if position != -1 else "Not found")
