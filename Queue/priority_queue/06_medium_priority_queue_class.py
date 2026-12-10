class PriorityQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, value, priority):
        self.items.append((priority, value))
        self.items.sort(key=lambda item: item[0])

    def dequeue(self):
        if not self.items:
            print("Queue is empty")
            return None
        priority, value = self.items.pop(0)
        return value

    def display(self):
        print(self.items)

q = PriorityQueue()
q.enqueue("Normal task", 3)
q.enqueue("Urgent task", 1)
q.enqueue("Medium task", 2)
q.display()
print("Removed:", q.dequeue())
q.display()
