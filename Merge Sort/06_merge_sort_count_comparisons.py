arr = [9, 4, 7, 3, 10, 5, 1]
comparisons = 0
n = len(arr)
width = 1
while width < n:
    out = []; start = 0
    while start < n:
        mid = min(start + width, n); end = min(start + 2 * width, n)
        left, right = arr[start:mid], arr[mid:end]
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if left[i] <= right[j]: out.append(left[i]); i += 1
            else: out.append(right[j]); j += 1
        out.extend(left[i:]); out.extend(right[j:])
        start = end
    arr = out; width *= 2
print("Sorted:", arr)
print("Comparisons:", comparisons)
