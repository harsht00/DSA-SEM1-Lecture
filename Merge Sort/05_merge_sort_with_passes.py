arr = [28, 17, 44, 5, 10, 81, 11]
n = len(arr)
width = 1
pass_no = 1
while width < n:
    out = []
    start = 0
    while start < n:
        mid = min(start + width, n); end = min(start + 2 * width, n)
        left, right = arr[start:mid], arr[mid:end]
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]: out.append(left[i]); i += 1
            else: out.append(right[j]); j += 1
        out.extend(left[i:]); out.extend(right[j:])
        start = end
    arr = out
    print("Pass", pass_no, ":", arr)
    pass_no += 1
    width *= 2
print("Final:", arr)
