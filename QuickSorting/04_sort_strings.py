def quick_sort(words):
    if len(words) <= 1:
        return words
    pivot = words[-1]
    left = [x for x in words[:-1] if x.lower() <= pivot.lower()]
    right = [x for x in words[:-1] if x.lower() > pivot.lower()]
    return quick_sort(left) + [pivot] + quick_sort(right)

names = ["Pravin", "Harsh", "Aarav", "Sana", "Meera", "Rohan"]
print("Alphabetical:", quick_sort(names))
