# EASY 2: Binary search with user input
a = [5, 10, 15, 20, 25, 30, 35]
target = int(input("Enter number to search: "))
low, high = 0, len(a) - 1
position = -1

while low <= high:
    mid = (low + high) // 2
    if a[mid] == target:
        position = mid
        break
    elif target > a[mid]:
        low = mid + 1
    else:
        high = mid - 1

if position != -1:
    print("Found at index:", position)
else:
    print("Not found")
