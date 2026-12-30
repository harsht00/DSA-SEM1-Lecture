# MEDIUM 2: Find the first occurrence of a repeated value
a = [2, 4, 4, 4, 6, 8, 10]
target = 4
low, high = 0, len(a) - 1
answer = -1

while low <= high:
    mid = (low + high) // 2
    if a[mid] == target:
        answer = mid
        high = mid - 1
    elif target > a[mid]:
        low = mid + 1
    else:
        high = mid - 1

print("First occurrence index:", answer)
