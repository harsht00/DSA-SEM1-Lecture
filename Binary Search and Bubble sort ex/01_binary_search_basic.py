arr = [5, 12, 18, 23, 31, 44, 56, 70]
target = int(input("Enter value to search: "))
low, high = 0, len(arr) - 1
position = -1

while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        position = mid
        break
    elif target < arr[mid]:
        high = mid - 1
    else:
        low = mid + 1

print("Found at index:", position if position != -1 else "Not found")
