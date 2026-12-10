class ArrayDeque:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = self.rear = -1
        self.count = 0

    def insert_front(self, value):
        if self.count == self.capacity:
            print("Deque is full")
            return
        if self.count == 0:
            self.front = self.rear = 0
        else:
            self.front = (self.front - 1) % self.capacity
        self.data[self.front] = value
        self.count += 1

    def insert_rear(self, value):
        if self.count == self.capacity:
            print("Deque is full")
            return
        if self.count == 0:
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
        self.data[self.rear] = value
        self.count += 1

    def delete_front(self):
        if self.count == 0:
            print("Deque is empty")
            return None
        value = self.data[self.front]
        self.data[self.front] = None
        self.count -= 1
        if self.count == 0:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return value

    def delete_rear(self):
        if self.count == 0:
            print("Deque is empty")
            return None
        value = self.data[self.rear]
        self.data[self.rear] = None
        self.count -= 1
        if self.count == 0:
            self.front = self.rear = -1
        else:
            self.rear = (self.rear - 1) % self.capacity
        return value

    def display(self):
        result = [self.data[(self.front + i) % self.capacity]
                  for i in range(self.count)]
        print("Deque:", result, "| storage:", self.data)

dq = ArrayDeque(5)
dq.insert_rear(10)
dq.insert_rear(20)
dq.insert_front(5)
dq.delete_rear()
dq.insert_front(1)
dq.insert_rear(30)
dq.display()
