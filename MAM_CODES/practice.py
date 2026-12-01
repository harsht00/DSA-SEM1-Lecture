class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):
            if rt is None:
                return
            else:
                print(rt.data, end=" ")
                self.inorder(rt.left)
                self.inorder(rt.right)

    def postorder(self,rt):
            if rt is None:
                return
            else:
                self.inorder(rt.left)
                self.inorder(rt.right) 
                print(rt.data, end=" ")

    def min_val(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        min_val = current.data
        return min_val

    def max_val(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        max_val = current.data
        return max_val
                       

b = BST()
b.insert(Node(100))
b.insert(Node(10))
b.insert(Node(110))
b.insert(Node(30))
b.insert(Node(140))
b.insert(Node(50))
b.insert(Node(130))
print("Inorder Traversal: ")
b.inorder(b.root)
print("\nPreorder Traversal: ")
b.preorder(b.root)
print("\nPostrder Traversal: ")
b.postorder(b.root)
print("\nMax Value:",b.max_val())
print("Min Value:",b.min_val())

                    
