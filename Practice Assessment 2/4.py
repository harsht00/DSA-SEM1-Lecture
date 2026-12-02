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

    # 1. Push - Book ticket
    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node

    # 2. Display booked tickets
    def print(self):
        temp = self.top
        print("Booked Tickets:")
        while temp:
            print(temp.data)
            temp = temp.next

    # 3 & 4. Pop - Cancel latest ticket
    def pop(self):
        if self.isempty():
            print("No tickets available")
        else:
            temp = self.top
            print("Cancelled Ticket ID:", temp.data)
            self.top = self.top.next
            temp = None

    # 5. Search ticket
    def search(self, key):
        temp = self.top
        while temp:
            if temp.data == key:
                print("Ticket found:", key)
                return
            temp = temp.next
        print("Ticket not found")

    # 6. Count tickets
    def count(self):
        temp = self.top
        c = 0
        while temp:
            c += 1
            temp = temp.next
        print("Total booked tickets:", c)


# Main Program

st = stack()

# Book tickets
st.push(Node(101))
st.push(Node(102))
st.push(Node(103))
st.push(Node(104))
st.push(Node(105))

# Display tickets
st.print()

# Cancel latest ticket
st.pop()

# Search ticket
st.search(103)

# Count tickets
st.count()