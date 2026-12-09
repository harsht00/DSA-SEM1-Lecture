# Medium 2: Canteen tokens using a circular queue
class CircularQueue:
    def __init__(self, size):
        self.q = [None] * size
        self.front = self.rear = -1
        self.size = size

    def add_token(self, token):
        if (self.rear + 1) % self.size == self.front:
            print("Token queue is full")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.q[self.rear] = token

    def serve_token(self):
        if self.front == -1:
            print("No tokens waiting")
            return
        print("Serving token", self.q[self.front])
        self.q[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

    def show(self):
        print(self.q)

tokens = CircularQueue(4)
for token in [201, 202, 203, 204]:
    tokens.add_token(token)
tokens.serve_token()
tokens.serve_token()
tokens.add_token(205)
tokens.add_token(206)
tokens.show()
