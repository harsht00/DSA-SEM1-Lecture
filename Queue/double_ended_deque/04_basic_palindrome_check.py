from collections import deque

word = input("Enter a word: ").lower().replace(" ", "")
dq = deque(word)
is_palindrome = True
while len(dq) > 1:
    if dq.popleft() != dq.pop():
        is_palindrome = False
        break
print("Palindrome" if is_palindrome else "Not a palindrome")
