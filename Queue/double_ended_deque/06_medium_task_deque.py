from collections import deque

tasks = deque(["Assignment", "Read chapter"])
tasks.append("Normal task")
tasks.appendleft("Urgent task")
print("Tasks:", tasks)
print("Handle urgent:", tasks.popleft())
print("Handle next from rear:", tasks.pop())
print("Remaining:", tasks)
