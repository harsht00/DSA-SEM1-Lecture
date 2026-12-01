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
        else:
            current = self.root
            while current.left is not None:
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

b = BST()
b.insert(Node(100))
b.insert(Node(200))
b.insert(Node(10))
b.insert(Node(20))
b.insert(Node(400))
b.insert(Node(30))
b.insert(Node(120))

print("Inorder Traversal:")
b.inorder(b.root)

print("\nPostorder Traversal:")
b.postorder(b.root)

print("\nPreorder Traversal:")
b.preorder(b.root)

print("\nMax:",b.max_val())
print("Min:",b.min_val())

b.cnt=0
b.count_leaf(b.root)
print("Leaf Nodes:",b.cnt)

key=int(input("Enter number:"))
if b.search(key):
        print("Element",key,"Found in BST")
else:
    print("Element",key,"Not Found in BST")


        
            
