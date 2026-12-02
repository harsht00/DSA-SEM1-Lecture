class Node:
    def __init__(self,value):
        self.data = value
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
        if self.isempty():
            print("Stack empty")
        else:
            temp = self.top
            print("Popped element:",temp.data)
            self.top = self.top.next
            temp = None

    def peek(self):
        if self.isempty():
            print("Stack empty")
        else:
            print("Top element is:",self.top.data)

    def search(self,key):
        temp = self.top
        while temp:
            if temp.data == key:
                print("Node found")
                return
            temp=temp.next
        print("Node not found")

    def count(self):
        temp = self.top
        c = 0
        while temp:
            c+=1
            temp=temp.next
        print("Count is:",c)

    def display(self):
        temp=self.top
        print("Stack elemetn:")
        while temp:
            print(temp.data)
            temp = temp.next
            
            


s = Stack()
s.push(Node(100))
s.push(Node(90))
s.push(Node(50))
s.push(Node(40))
s.push(Node(30))
s.display()
s.peek()
s.pop()
s.count()
key = int(input("Enter Element:"))
s.search(key)