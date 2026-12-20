def quick_sort_students(students):
    if len(students) <= 1:
        return students
    pivot = students[-1]
    left = [s for s in students[:-1] if s["marks"] <= pivot["marks"]]
    right = [s for s in students[:-1] if s["marks"] > pivot["marks"]]
    return (quick_sort_students(left) + [pivot]
            + quick_sort_students(right))

students = [
    {"name": "Aarav", "marks": 78},
    {"name": "Sana", "marks": 92},
    {"name": "Rohan", "marks": 65},
    {"name": "Meera", "marks": 85},
    {"name": "Kabir", "marks": 73}
]
for student in quick_sort_students(students):
    print(student["name"], student["marks"])
