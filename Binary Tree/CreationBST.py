# Implementation of BST - Creation and Insertion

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

        # If BST is empty, new node becomes root
        if self.root is None:
            self.root=newnode

        else:
            temp=self.root

            while True:

                # If new node data is smaller, move left
                if newnode.data < temp.data:

                    if temp.left is None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left

                # If new node data is greater or equal, move right
                else:

                    if temp.right is None:
                        temp.right=newnode
                        return
                    else:
                        temp=temp.right

    # Function to display BST using inorder traversal
    def inorder(self,rt):
        if rt is None:
            return
        else:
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

# Display inserted elements
print("BST Created Successfully!")
print("Elements in BST (Inorder):")
b.inorder(b.root)