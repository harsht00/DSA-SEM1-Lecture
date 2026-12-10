from collections import deque

members = deque(["Asha", "Dev", "Ira", "Kabir"])
for day in range(1, 7):
    print(f"Day {day}: {members[0]} is on duty")
    members.rotate(-1)
print("Final order:", list(members))
