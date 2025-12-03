# automate the insertion process
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def insert(self, data):
        if data < self.data:
            if self.left is None:
                self.left = TreeNode(data)
            else:
                self.left.insert(data)
        elif data > self.data:
            if self.right is None:
                self.right = TreeNode(data)
            else:
                self.right.insert(data)
        # If data == self.data, we do nothing to avoid duplicates

# Example usage:
tree = TreeNode(12)
tree.insert(9)
tree.insert(3)
tree.insert(4)
tree.insert(14)
tree.insert(17)

print(tree.left.left.right.data)

