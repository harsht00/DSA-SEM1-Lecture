# Basic 1: Ticket counter line (FIFO)
queue = []

queue.append("Aarav")
queue.append("Diya")
queue.append("Kabir")
print("People waiting:", queue)

served = queue.pop(0)
print("Ticket issued to:", served)
print("Remaining line:", queue)
