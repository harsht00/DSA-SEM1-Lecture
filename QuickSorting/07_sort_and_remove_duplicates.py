def quick_sort_unique(a):
    if len(a) <= 1:
        return a
    pivot = a[-1]
    left = [x for x in a[:-1] if x < pivot]
    right = [x for x in a[:-1] if x > pivot]
    return quick_sort_unique(left) + [pivot] + quick_sort_unique(right)

nums = [5, 2, 8, 2, 9, 5, 1, 8, 3]
print("Sorted unique:", quick_sort_unique(nums))
