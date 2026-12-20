import random

def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = random.choice(a)
    left = [x for x in a if x < pivot]
    equal = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return quick_sort(left) + equal + quick_sort(right)

print("Sorted:", quick_sort([15, 3, 9, 8, 5, 2, 7, 1, 6, 5]))
