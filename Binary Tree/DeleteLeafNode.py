# Implementation of BST - Delete Leaf Node

class Node:
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None


class BST:
    def __init__(self):
        self.root=None

    # Function to insert a new node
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

    # Function to delete a leaf node
    def delete_leaf(self,key):
        temp=self.root
        parent=None

        # Search for the node
        while temp is not None and temp.data != key:
            parent=temp

            if key < temp.data:
                temp=temp.left
            else:
                temp=temp.right

        # Check whether node exists
        if temp is None:
            print("Node not found")
            return

        # Check whether node is a leaf node
        if temp.left is None and temp.right is None:

            # If the node is the root
            if parent is None:
                self.root=None

            # If the node is the left child
            elif parent.left == temp:
                parent.left=None

            # If the node is the right child
            else:
                parent.right=None

            print("Node",key,"deleted successfully")

        else:
            print("Node is not a leaf node")

    # Inorder traversal
    def inorder(self,rt):
        if rt is not None:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)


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

# Delete leaf node 4
key=int(input("Enter the node to be deleted: "))
b.delete_leaf(key)

# Display BST after deletion
print("Inorder Traversal after deletion:")
b.inorder(b.root)