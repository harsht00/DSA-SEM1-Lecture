from collections import deque

undo_stack = deque()
redo_stack = deque()
undo_stack.append("Typed title")
undo_stack.append("Added paragraph")
undo_stack.append("Changed font")
action = undo_stack.pop()
redo_stack.append(action)
print("Undo:", action)
print("Undo history:", undo_stack)
print("Redo history:", redo_stack)
