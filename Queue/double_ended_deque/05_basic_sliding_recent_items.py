from collections import deque

recent = deque(maxlen=4)
for item in ["Home", "Profile", "Courses", "Results", "Library", "Settings"]:
    recent.append(item)
    print("Recent items:", list(recent))
