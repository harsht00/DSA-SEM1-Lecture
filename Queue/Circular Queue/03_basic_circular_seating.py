# Basic 3: Pass a token around a circular group
people = ["Mina", "Jay", "Om", "Sara"]
current = 0

for _ in range(6):
    print(people[current], "gets the token")
    current = (current + 1) % len(people)
