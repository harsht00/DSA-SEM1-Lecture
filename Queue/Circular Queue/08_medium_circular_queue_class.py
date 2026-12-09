# Medium 3: Full circular queue with peek, size and display
class CircularQueue:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = -1
        self.rear = -1
        self.count = 0

    def enqueue(self, value):
        if self.count == self.capacity:
            print("Overflow")
            return
        if self.count == 0:
            self.front = 0
        self.rear = (self.rear + 1) % self.capacity
        self.data[self.rear] = value
        self.count += 1

    def dequeue(self):
        if self.count == 0:
            print("Underflow")
            return None
        value = self.data[self.front]
        self.data[self.front] = None
        self.count -= 1
        if self.count == 0:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return value

    def peek(self):
        return None if self.count == 0 else self.data[self.front]

    def display(self):
        result = []
        for i in range(self.count):
            result.append(self.data[(self.front + i) % self.capacity])
        print("Logical queue:", result)

q = CircularQueue(4)
for n in [5, 10, 15, 20]:
    q.enqueue(n)
q.dequeue()
q.dequeue()
q.enqueue(25)
q.enqueue(30)
q.display()
print("Front:", q.peek(), "Count:", q.count)
