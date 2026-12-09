# Medium 1: Circular queue reuses freed positions
class CircularQueue:
    def __init__(self, capacity):
        self.items = [None] * capacity
        self.front = self.rear = -1
        self.capacity = capacity

    def enqueue(self, job):
        if (self.rear + 1) % self.capacity == self.front:
            print("Printer queue full")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.capacity
        self.items[self.rear] = job
        print("Added:", job)

    def dequeue(self):
        if self.front == -1:
            print("No print jobs")
            return
        job = self.items[self.front]
        self.items[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        print("Printed:", job)

    def display(self):
        print("Storage:", self.items, "| front:", self.front, "| rear:", self.rear)

q = CircularQueue(3)
q.enqueue("Notes.pdf")
q.enqueue("Resume.pdf")
q.enqueue("Project.pdf")
q.dequeue()
q.enqueue("Report.pdf")  # Reuses the freed first slot
q.display()
