def partition(a, low, high):
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1

def quick_sort_iterative(a):
    if len(a) <= 1:
        return a
    stack = [(0, len(a) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            p = partition(a, low, high)
            if low < p - 1:
                stack.append((low, p - 1))
            if p + 1 < high:
                stack.append((p + 1, high))
    return a

nums = [20, 3, 15, 7, 9, 1, 12, 6]
print("Sorted:", quick_sort_iterative(nums))
