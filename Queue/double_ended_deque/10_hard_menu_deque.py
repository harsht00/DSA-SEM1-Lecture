class ArrayDeque:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = self.rear = -1
        self.count = 0

    def insert(self, value, at_front):
        if self.count == self.capacity:
            print("Deque overflow")
            return
        if self.count == 0:
            self.front = self.rear = 0
        elif at_front:
            self.front = (self.front - 1) % self.capacity
        else:
            self.rear = (self.rear + 1) % self.capacity
        self.data[self.front if at_front else self.rear] = value
        self.count += 1

    def remove(self, from_front):
        if self.count == 0:
            print("Deque underflow")
            return
        index = self.front if from_front else self.rear
        value = self.data[index]
        self.data[index] = None
        self.count -= 1
        if self.count == 0:
            self.front = self.rear = -1
        elif from_front:
            self.front = (self.front + 1) % self.capacity
        else:
            self.rear = (self.rear - 1) % self.capacity
        print("Removed:", value)

    def display(self):
        values = [self.data[(self.front + i) % self.capacity]
                  for i in range(self.count)]
        print("Deque:", values, "| storage:", self.data)

dq = ArrayDeque(5)
while True:
    print("\\n1.Insert front  2.Insert rear  3.Delete front")
    print("4.Delete rear   5.Display       6.Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        dq.insert(input("Value: "), True)
    elif choice == "2":
        dq.insert(input("Value: "), False)
    elif choice == "3":
        dq.remove(True)
    elif choice == "4":
        dq.remove(False)
    elif choice == "5":
        dq.display()
    elif choice == "6":
        break
    else:
        print("Invalid choice")
