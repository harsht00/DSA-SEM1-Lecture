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
            return None
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def min_val(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        min_val = current.data
        return min_val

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
        self.count(rt.right)
        

b=BST()
b.insert(Node(100))
b.insert(Node(10))
b.insert(Node(450))
b.insert(Node(4))
b.insert(Node(65))
b.insert(Node(300))
b.insert(Node(500))
b.insert(Node(50))

print("Inorder traversal:")
b.inorder(b.root)

print("\nMin: ",b.min_val())

key=50
if b.search(key):
    print("Element",key,"found in bst")
else:
    print("Elelemt=ent not found")