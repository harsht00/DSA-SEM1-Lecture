# Implementation of BST - Count Leaf Nodes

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

    # Function to count leaf nodes
    def count_leaf(self,rt):

        # Base condition: If node is None, return
        if rt is None:
            return

        # Visit left subtree
        self.count_leaf(rt.left)

        # Check whether current node is a leaf node
        if rt.left is None and rt.right is None:
            self.cnt += 1

        # Visit right subtree
        self.count_leaf(rt.right)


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

# Initialize leaf node counter
b.cnt=0

# Call count_leaf function
b.count_leaf(b.root)

# Display total number of leaf nodes
print("Total no of leaf nodes:",b.cnt)