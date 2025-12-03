# doint manually
class TreeNode:
    def __init__(self):
        self.left=None
        self.right=None
        self.data=data 
tree=TreeNode(8)
tree.left=TreeNode(5)
tree.left.left=TreeNode(3)
tree.left.left.left=TreeNode(4)
tree.right=TreeNode(9)
tree.right.right=TreeNode(10)
print(tree.right.right.data)

