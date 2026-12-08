# Recent Function Calls
# Demonstrates last-in, first-out processing of nested function calls.

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        removed = self.top.data
        self.top = self.top.next
        return removed

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        current = self.top
        while current:
            print(current.data)
            current = current.next


def main():
    stack = Stack()
    items = ['login()', 'load_dashboard()', 'fetch_profile()', 'show_profile()']

    print("Pushing items onto the stack:")
    for item in items:
        print("Push:", item)
        stack.push(item)

    print("\nStack from TOP to BOTTOM:")
    stack.display()

    print("\nTop item:", stack.peek())
    print("Popped item:", stack.pop())

    print("\nStack after pop:")
    stack.display()


if __name__ == "__main__":
    main()
