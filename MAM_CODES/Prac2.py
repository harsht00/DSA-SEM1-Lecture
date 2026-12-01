class Node:
    def __init__(self,value):
        self.data =value
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def isempty(self):
        return self.top is None

    def push(self,new_node):
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        temp = self.top
        if self.isempty():
            print("Stack is empty")
        else:
            print("Popped element: ",temp.data)
            self.top = self.top.next
            temp = None

    def peek(self):
        if self.isempty():
            print("Stack is empty")
        else:
            print("Top element: ",self.top.data)

    def display(self):
        temp = self.top
        if self.isempty():
            print("Stack is empty")
        else:
            print("Stack elements:")
            while temp:
             print(temp.data) 
             temp = temp.next

    def reverse(self):
        temp = self.top
        while temp:
            st.push(Node(temp.data))
            temp = temp.next  

    def search(self,key):
        temp = self.top
        pos = 0
        while temp is not None:
            if temp.data == key:
                print("Element",key,"found at Position",pos)
                return
            else:
                temp = temp.next
                pos +=1
        print("Element not found") 


s = Stack()
st = Stack()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.push(Node(40))
s.push(Node(50))
s.display()

s.peek()

s.pop()
s.display()
s.peek()

s.reverse()
print("Reverse stack:")
st.display()

key = int(input("Enter number:"))
s.search(key)
