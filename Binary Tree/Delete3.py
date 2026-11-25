# Implementation of BST - Delete Node Having Two Children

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

    # Function to find inorder successor
    def get_successor(self,temp):
        temp=temp.right

        # Find the smallest node in right subtree
        while temp is not None and temp.left is not None:
            temp=temp.left

        return temp

    # Function to delete a node
    def del_node(self,root,val):

        if root is None:
            return root

        if val < root.data:
            root.left=self.del_node(root.left,val)

        elif val > root.data:
            root.right=self.del_node(root.right,val)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            elif root.right is None:
                return root.left

            # Case 3: Node has two children
            successor=self.get_successor(root)

            # Replace node value with successor value
            root.data=successor.data

            # Delete the original successor node
            root.right=self.del_node(root.right,successor.data)

        return root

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

# Display BST before deletion
print("Inorder before deletion:")
b.inorder(b.root)

# Delete node 10
b.root=b.del_node(b.root,10)

# Display BST after deletion
print("\nInorder after deletion:")
b.inorder(b.root)