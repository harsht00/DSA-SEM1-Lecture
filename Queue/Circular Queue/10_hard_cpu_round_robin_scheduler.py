# Hard 2: Simplified CPU round-robin scheduler using a circular queue
class CircularQueue:
    def __init__(self, size):
        self.data = [None] * size
        self.size = size
        self.front = self.rear = -1
        self.count = 0

    def enqueue(self, item):
        if self.count == self.size:
            raise OverflowError("Ready queue is full")
        if self.count == 0:
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.data[self.rear] = item
        self.count += 1

    def dequeue(self):
        if self.count == 0:
            return None
        item = self.data[self.front]
        self.data[self.front] = None
        self.count -= 1
        if self.count == 0:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        return item

    def __len__(self):
        return self.count

# Each process is [process_name, remaining_burst_time]
processes = [["P1", 5], ["P2", 3], ["P3", 7], ["P4", 2]]
ready = CircularQueue(len(processes))
for process in processes:
    ready.enqueue(process)

time_quantum = 2
clock = 0

while len(ready) > 0:
    process = ready.dequeue()
    name, remaining = process
    used = min(time_quantum, remaining)
    remaining -= used
    clock += used
    print(f"{name} runs for {used} units; clock = {clock}")

    if remaining > 0:
        ready.enqueue([name, remaining])
    else:
        print(name, "completed at time", clock)

print("All processes completed.")
