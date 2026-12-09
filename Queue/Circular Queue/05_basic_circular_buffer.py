# Basic 5: Keep only the latest readings in a circular buffer
buffer = [None] * 4
next_slot = 0

for reading in [21, 22, 23, 24, 25, 26]:
    buffer[next_slot] = reading
    next_slot = (next_slot + 1) % len(buffer)
    print("Buffer:", buffer)
