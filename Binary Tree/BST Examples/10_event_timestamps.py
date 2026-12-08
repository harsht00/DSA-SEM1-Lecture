# Event Timestamp Index
# Organizes event years for chronological searching.
# Level order traversal prints nodes level by level, from left to right.

class Node:
    def __init__(self, data):
        self.left = None
        self.data = data
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return

        current = self.root
        while True:
            if value < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            elif value > current.data:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right
            else:
                print("Duplicate value ignored:", value)
                return

    def inorder(self, node):
        if node is None:
            return
        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)

    def level_order(self, node):
        if node is None:
            print("BST is empty")
            return

        queue = [node]
        front = 0
        level = 0

        while front < len(queue):
            nodes_in_level = len(queue) - front
            print("Level", level, ":", end=" ")

            for _ in range(nodes_in_level):
                current = queue[front]
                front += 1
                print(current.data, end=" ")

                if current.left is not None:
                    queue.append(current.left)
                if current.right is not None:
                    queue.append(current.right)

            print()
            level += 1


def main():
    values = [2025, 2022, 2027, 2020, 2023, 2026, 2029]
    tree = BST()

    print("Inserting values:", values)
    for value in values:
        tree.insert(value)

    print("\nInorder traversal (ascending order):")
    tree.inorder(tree.root)

    print("\n\nLevel order traversal:")
    tree.level_order(tree.root)


if __name__ == "__main__":
    main()
