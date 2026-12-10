from collections import deque

dq = deque()
dq.append("A")
dq.append("B")
dq.appendleft("Start")
print("Deque:", dq)
print("Removed from front:", dq.popleft())
print("Removed from rear:", dq.pop())
print("Remaining:", dq)
