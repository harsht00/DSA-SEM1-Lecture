class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST():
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
            return None
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return None
        else:
            print(rt.data,end=" ")
            self.inorder(rt.left)
            self.inorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return None
        else:
            self.inorder(rt.left)
            self.inorder(rt.right)
            print(rt.data,end=" ")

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

    def search(self,key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            elif temp.data > key:
                temp = temp.left
            else:
                temp = temp.right
        return False

    def count_leaf(self,rt):
        if rt is None:
            return None
        self.count_leaf(rt.left)
        if rt.left is None and rt.right is None:
            self.cnt +=1
        self.count_leaf(rt.right)

    def delete_leaf(self,key):
        temp = self.root
        parent = None

        while temp is not None and temp.data !=key:
            parent = temp
            if temp.data > key:
                temp = temp.left
            else:
                temp = temp.right

        if temp is None:
            print("Node not found")
            return

        if temp.left is None and temp.right is None:
            if parent is None:
                self.root = None
            elif temp.left is None:
                parent.left = None
            else:
                parent.right = None
            print("Node",key,"Deleted.")
        else:
            print("Node is not leaf node")

b = BST()
b.insert(Node(100))
b.insert(Node(10))
b.insert(Node(450))
b.insert(Node(4))
b.insert(Node(65))
b.insert(Node(300))
b.insert(Node(500))
b.insert(Node(50))

print("Inorder Traversal:")
b.inorder(b.root)
print("\nPreorder Traversal:")
b.preorder(b.root)
print("\nPostorder Traversal:")
b.postorder(b.root)
        
print("\nMinimum value: ",b.min_val())
print("Maximum value: ",b.max_val())

b.cnt = 0

b.count_leaf(b.root)

print("Leaf Nodes: ",b.cnt)

b.delete_leaf(4)
print("Inorder after deletion:")
b.inorder(b.root)

key = int(input("\nEnter a number: "))
if b.search(key):
        print("Element",key,"Found in BST")
else:
    print("Element",key,"Not Found in BST")