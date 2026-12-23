arr = list(map(int, input("Enter numbers separated by spaces: ").split()))
arr.sort()
print("Sorted list:", arr)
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
