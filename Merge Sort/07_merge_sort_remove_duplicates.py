arr = [8, 3, 5, 3, 1, 8, 2, 5]
n = len(arr)
width = 1
while width < n:
    out = []
    start = 0
    while start < n:
        mid = min(start + width, n)
        end = min(start + 2 * width, n)
        left, right = arr[start:mid], arr[mid:end]
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        out.extend(left[i:])
        out.extend(right[j:])
        start = end
    arr = out
    width *= 2

unique = []
for value in arr:
    if not unique or unique[-1] != value:
        unique.append(value)
print("Sorted unique values:", unique)
