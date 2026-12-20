def quick_sort_count(a):
    if len(a) <= 1:
        return a, 0
    pivot = a[-1]
    left, right = [], []
    comparisons = 0
    for value in a[:-1]:
        comparisons += 1
        if value <= pivot:
            left.append(value)
        else:
            right.append(value)
    sorted_left, c1 = quick_sort_count(left)
    sorted_right, c2 = quick_sort_count(right)
    return sorted_left + [pivot] + sorted_right, comparisons + c1 + c2

result, count = quick_sort_count([10, 7, 8, 9, 1, 5])
print("Sorted:", result)
print("Partition comparisons:", count)
