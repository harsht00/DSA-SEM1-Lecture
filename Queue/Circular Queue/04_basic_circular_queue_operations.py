# Basic 4: Fixed-size circular queue
class CircularQueue:
    def __init__(self, size):
        self.data = [None] * size
        self.front = -1
        self.rear = -1
        self.size = size

    def enqueue(self, value):
        if (self.rear + 1) % self.size == self.front:
            print("Queue full")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.data[self.rear] = value

    def dequeue(self):
        if self.front == -1:
            print("Queue empty")
            return
        value = self.data[self.front]
        self.data[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        return value

    def display(self):
        print(self.data)

q = CircularQueue(3)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print("Removed:", q.dequeue())
q.enqueue(40)
q.display()
