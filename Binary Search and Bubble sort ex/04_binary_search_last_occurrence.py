arr = [2, 4, 4, 4, 7, 9, 12]
target = int(input("Enter value: "))
low, high = 0, len(arr) - 1
last = -1

while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        last = mid
        low = mid + 1
    elif target < arr[mid]:
        high = mid - 1
    else:
        low = mid + 1

print("Last occurrence index:", last)
