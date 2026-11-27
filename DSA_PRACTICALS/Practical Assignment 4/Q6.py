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

    def sum(self,root):
        if root is None:
            return 0

        return (root.data + self.sum(root.left) + self.sum(root.right))

    def count_nodes(self,root):
        if root is None:
            return 0

        return (1 + self.count_nodes(root.left) + self.count_nodes(root.right))

    def avg(self):
        total = self.sum(self.root)
        count = self.count_nodes(self.root)

        if count == 0:
            return 0

        return total / count


b = BST()

b.insert(Node(45))
b.insert(Node(78))
b.insert(Node(32))
b.insert(Node(89))
b.insert(Node(56))
b.insert(Node(92))
b.insert(Node(67))
b.insert(Node(34))
b.insert(Node(85))
b.insert(Node(73))
b.insert(Node(61))
b.insert(Node(98))

print("Average Score:",b.avg())