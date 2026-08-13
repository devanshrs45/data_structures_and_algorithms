
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        node = Node(value)
        if self.root is None:
            self.root = node

        else:
            temp = self.root
            while True:
                if value < temp.data:
                    if temp.left is None:
                        temp.left = node
                        break
                    else:
                        temp = temp.left
                elif value >= temp.data:
                    if temp.right is None:
                        temp.right = node
                        break
                    else:
                        temp = temp.right


    def preorder(self):
        pass
                