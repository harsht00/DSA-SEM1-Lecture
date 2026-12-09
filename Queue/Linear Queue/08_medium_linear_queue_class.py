# Medium 3: Implement enqueue, dequeue, peek and display
class LinearQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.rear = -1

    def enqueue(self, value):
        if self.rear == self.capacity - 1:
            print("Queue overflow: rear reached the last index")
            return
        self.rear += 1
        self.items[self.rear] = value

    def dequeue(self):
        if self.front > self.rear:
            print("Queue underflow")
            return None
        value = self.items[self.front]
        self.items[self.front] = None
        self.front += 1
        return value

    def peek(self):
        return None if self.front > self.rear else self.items[self.front]

    def display(self):
        print(self.items)

q = LinearQueue(4)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print("Removed:", q.dequeue())
q.enqueue(40)
q.enqueue(50)  # Cannot reuse freed positions in a simple linear queue
q.display()
print("Front item:", q.peek())
