# Print the vallues
class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def buildBST():
    root = Node(5)
    root.left = Node(3)
    root.right = Node(7)
    root.left.left = Node(1)
    root.right.right = Node(9)
    return root

def printLevels(root):
    if not root:
        return
    current_level = [root]
    while current_level:
        next_level = []
        for node in current_level:
            print(node.val, end=' ')
            if node.left:
                next_level.append(node.left)
            if node.right:
                next_level.append(node.right)
        print()  # Move to the next line after each level
        current_level = next_level

# Build the BST and print its levels
root = buildBST()
printLevels(root)
