students = [["Aarav", 78], ["Diya", 92], ["Kabir", 65], ["Meera", 85], ["Rohan", 71]]
arr = students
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
            if left[i][1] <= right[j][1]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        out.extend(left[i:])
        out.extend(right[j:])
        start = end
    arr = out
    width *= 2

for name, marks in arr:
    print(name, ":", marks)
