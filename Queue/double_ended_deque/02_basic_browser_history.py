from collections import deque

history = deque()
history.append("home")
history.append("college portal")
history.append("mail")
print("History:", history)
print("Go back from:", history.pop())
print("Current last page:", history[-1])
