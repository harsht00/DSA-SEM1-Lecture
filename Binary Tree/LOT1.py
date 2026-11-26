# Level order traversal of a Binary Search Tree

class Node:
    def __init__(self, data):
        self.left = None
        self.data = data
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, newnode):
        if self.root is None:
            self.root = newnode
        else:
            temp = self.root
            while True:
                if newnode.data < temp.data:
                    if temp.left is None:
                        temp.left = newnode
                        return
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = newnode
                        return
                    else:
                        temp = temp.right

    def level_order(self, rt):
        # Level order visits nodes level by level, left to right.
        # A list is used as a queue: nodes are added at the end and
        # processed from the front using the index 'cnt'.
        if rt is None:
            print("BST is empty")
            return

        arr = []        # queue of nodes waiting to be visited
        cnt = 0         # index of the next node to visit (front of the queue)
        level = 0       # level of the current nodes (root is level 0)
        arr.append(rt)  # start with the root node

        while cnt < len(arr):
            # Everything currently in the queue (after cnt) belongs to one level
            node_count = len(arr) - cnt
            print("Level No:", level, end=" ")

            for _ in range(node_count):
                temp = arr[cnt]     # take the node at the front of the queue
                cnt += 1
                print(temp.data, end=" ")

                # Enqueue children so they are visited in the next level
                if temp.left:
                    arr.append(temp.left)
                if temp.right:
                    arr.append(temp.right)

            print()     # move to the next line after finishing a level
            level += 1  # the children we queued form the next level

    def inorder(self, rt):
        if rt is None:
            return
        self.inorder(rt.left)
        print(rt.data, end=" ")
        self.inorder(rt.right)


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

print("\nLevel Order Traversal:")
b.level_order(b.root)