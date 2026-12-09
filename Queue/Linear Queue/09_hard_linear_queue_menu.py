# Hard 1: Menu-driven fixed-size linear queue
class LinearQueue:
    def __init__(self, size):
        self.data = [None] * size
        self.front = 0
        self.rear = -1
        self.size = size

    def enqueue(self, value):
        if self.rear == self.size - 1:
            print("Overflow: linear queue is full")
            return
        self.rear += 1
        self.data[self.rear] = value
        print(value, "inserted")

    def dequeue(self):
        if self.front > self.rear:
            print("Underflow: queue is empty")
            return
        value = self.data[self.front]
        self.data[self.front] = None
        self.front += 1
        print(value, "removed")

    def display(self):
        if self.front > self.rear:
            print("Queue is empty")
        else:
            print("Queue:", self.data[self.front:self.rear + 1])

q = LinearQueue(5)
while True:
    print("\\n1.Enqueue  2.Dequeue  3.Display  4.Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        value = input("Enter value: ")
        q.enqueue(value)
    elif choice == "2":
        q.dequeue()
    elif choice == "3":
        q.display()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
