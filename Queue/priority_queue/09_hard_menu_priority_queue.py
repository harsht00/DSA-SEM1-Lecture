class PriorityQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, value, priority):
        self.items.append((priority, value))
        self.items.sort(key=lambda item: item[0])
        print(value, "added with priority", priority)

    def dequeue(self):
        if not self.items:
            print("Queue underflow")
            return
        priority, value = self.items.pop(0)
        print("Removed:", value, "| Priority:", priority)

    def display(self):
        print("Priority queue:", self.items if self.items else "Empty")

q = PriorityQueue()
while True:
    print("\\n1.Enqueue  2.Dequeue  3.Display  4.Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        value = input("Enter item: ")
        try:
            priority = int(input("Enter priority (smaller = urgent): "))
            q.enqueue(value, priority)
        except ValueError:
            print("Priority must be an integer")
    elif choice == "2":
        q.dequeue()
    elif choice == "3":
        q.display()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
