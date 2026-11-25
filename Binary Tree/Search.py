# Implementation of BST - Searching an Element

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

    # Function to search an element in BST
    def search(self,key):
        temp=self.root

        # Continue searching until node becomes None
        while temp:

            # If key matches current node, element is found
            if temp.data == key:
                return True

            # If key is smaller, search in left subtree
            elif key < temp.data:
                temp=temp.left

            # If key is greater, search in right subtree
            else:
                temp=temp.right

        # If element is not found, return False
        return False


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

# Search for an element
key=50

if b.search(key):
    print("Element",key,"Found in BST")
else:
    print("Element",key,"Not Found in BST")