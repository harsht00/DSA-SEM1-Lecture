# Implementation of BST - Preorder Traversal

class Node:
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None


class BST:
    def __init__(self):
        self.root=None

    # Function to insert a new node into BST
    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
        else:
            temp=self.root
            while True:
                if newnode.data < temp.data:
                    if temp.left is None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=newnode
                        return
                    else:
                        temp=temp.right

    # Function to perform Preorder Traversal
    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data,end=" ")      # Print root node
            self.preorder(rt.left)      # Visit left subtree
            self.preorder(rt.right)     # Visit right subtree


# Create BST object
b=BST()

# Insert elements into BST
b.insert(Node(100))
b.insert(Node(10))
b.insert(Node(450))
b.insert(Node(4))
b.insert(Node(65))
b.insert(Node(300))
b.insert(Node(500))
b.insert(Node(50))

# Display Preorder Traversal
print("Preorder Traversal:")
b.preorder(b.root)