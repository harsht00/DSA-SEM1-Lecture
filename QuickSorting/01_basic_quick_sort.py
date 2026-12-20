def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = a[-1]
    left = [x for x in a[:-1] if x <= pivot]
    right = [x for x in a[:-1] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

nums = [8, 3, 1, 7, 0, 10, 2]
print("Original:", nums)
print("Sorted:", quick_sort(nums))
