from collections import deque

text = input("Enter text: ").lower()
cleaned = [ch for ch in text if ch.isalnum()]
dq = deque(cleaned)
while len(dq) > 1 and dq[0] == dq[-1]:
    dq.popleft()
    dq.pop()
print("Palindrome" if len(dq) <= 1 else "Not a palindrome")
