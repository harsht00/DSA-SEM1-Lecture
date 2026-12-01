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
                        temp= temp.right 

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

    def search(self,key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            elif temp.data > key:
                temp = temp.left
            else:
                temp = temp.right


    def min(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        min = current.data
        return min

    def max(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        max = current.data
        return max

    def count_leaf(self,rt):
        if rt is None:
            return None

        self.count_leaf(rt.left)

        if rt.left is None and rt.right is None:
            self.cnt +=1

        self.count_leaf(rt.right)

    def delete_leaf(self,rt):
       temp = self.root
       parent = None
       while temp is not None and temp.data != key:
           parent = temp
           if key < temp.data:
               temp = temp.left
           else:
               temp = temp.right

       if temp is None:
           print("Node not found")
           return

       if temp.left is None and temp.right is None:
           if parent is None:
               return 
           elif parent.left == temp:
               parent.left = None
           else:
               parent.right = None

           print("Node deleted.")
       else:
           print("Node is not leaf node")
            
     


        

b=BST()
b.insert(Node(100))
b.insert(Node(200))
b.insert(Node(10))
b.insert(Node(20))
b.insert(Node(400))
b.insert(Node(30))
b.insert(Node(120))

print("Inorder Traversal: ")
b.inorder(b.root)

print("\nPreorder Traversal: ")
b.preorder(b.root)

print("\nPostorder Traversal: ")
b.postorder(b.root)

print("\nMin: ",b.min())
print("Max: ",b.max())

b.cnt = 0
b.count_leaf(b.root)
print("Leaf Node:",b.cnt)

key = int(input("Enter the number to search: "))
if b.search(key):
    print("Node",key,"found in BST")
else:
    print("Node not found")

b.delete_leaf(4)

b.inorder(b.root)