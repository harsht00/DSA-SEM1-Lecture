# Stack using Linked List

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class stack:
    def __init__(self):
        self.top = None

    def isempty(self):
        return self.top is None

    # 1. Push
    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node

    # 2. Display
    def print(self):
        temp = self.top
        print("Available parcels:")
        while temp:
            print(temp.data)
            temp = temp.next

    # 3. Pop
    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp = self.top
            print("Dispatched parcel:", temp.data)
            self.top = self.top.next
            temp = None

    # 4. Peek
    def peek(self):
        if self.isempty():
            print("Stack is empty")
        else:
            print("Next parcel:", self.top.data)

    # 5. Search
    def search(self, key):
        temp = self.top
        while temp:
            if temp.data == key:
                print("Parcel found:", key)
                return
            temp = temp.next
        print("Parcel not found")

    # 6. Count
    def count(self):
        temp = self.top
        c = 0
        while temp:
            c += 1
            temp = temp.next
        print("Total parcels:", c)

    # 7. Clear
    def clear(self):
        self.top = None
        print("All parcel records cleared")


# Main program

st = stack()

# Adding parcels
st.push(Node(10))
st.push(Node(100))
st.push(Node(45))
st.push(Node(78))
st.push(Node(90))

# Display
st.print()

# Dispatch
st.pop()

# Peek
st.peek()

# Search
st.search(90)

# Count
st.count()

# Clear
st.clear()

# Display after clearing
st.print()