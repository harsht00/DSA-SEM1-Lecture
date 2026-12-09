# Hard 2: Simulate a service desk with arrival and service events
class LinearQueue:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.front = 0
        self.rear = -1
        self.capacity = capacity

    def enqueue(self, item):
        if self.rear == self.capacity - 1:
            print("Cannot add", item, "- queue reached its last slot")
            return
        self.rear += 1
        self.data[self.rear] = item
        print(item, "checked in")

    def serve(self):
        if self.front > self.rear:
            print("No customer to serve")
            return
        item = self.data[self.front]
        self.data[self.front] = None
        self.front += 1
        print("Serving", item)

    def report(self):
        print("Waiting:", self.data[self.front:self.rear + 1])

desk = LinearQueue(4)
events = [
    ("arrive", "C101"), ("arrive", "C102"),
    ("serve", None), ("arrive", "C103"),
    ("arrive", "C104"), ("arrive", "C105"),
    ("serve", None), ("report", None)
]

for action, customer in events:
    if action == "arrive":
        desk.enqueue(customer)
    elif action == "serve":
        desk.serve()
    else:
        desk.report()

print("\\nNotice: a linear array queue does not reuse empty slots at the beginning.")
