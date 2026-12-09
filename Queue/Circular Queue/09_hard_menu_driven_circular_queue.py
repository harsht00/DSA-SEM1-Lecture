# Hard 1: Menu-driven circular queue
class CircularQueue:
    def __init__(self, size):
        self.data = [None] * size
        self.size = size
        self.front = self.rear = -1

    def enqueue(self, value):
        if (self.rear + 1) % self.size == self.front:
            print("Overflow")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.data[self.rear] = value
        print("Inserted", value)

    def dequeue(self):
        if self.front == -1:
            print("Underflow")
            return
        value = self.data[self.front]
        self.data[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        print("Removed", value)

    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return
        i = self.front
        values = []
        while True:
            values.append(self.data[i])
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print("Queue:", values, "| storage:", self.data)

q = CircularQueue(5)
while True:
    print("\\n1.Enqueue  2.Dequeue  3.Display  4.Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        q.enqueue(input("Enter value: "))
    elif choice == "2":
        q.dequeue()
    elif choice == "3":
        q.display()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
