# manually creation of tree
class Tree:
    def __init__(self,key):
        self.key=key 
        self.lchild=None
        self.rchild=None
root=Tree(50)
root.lchild=Tree(70)
root.rchild=Tree(30)
root.lchild.lchild=Tree(20)
root.lchild.rchild=Tree(40)
root.rchild.lchild=Tree(60)
root.rchild.rchild=Tree(80)
print(root.key)
print(root.lchild.key)
print(root.rchild.key)
print(root.lchild.lchild.key)
print(root.lchild.rchild.key)
print(root.rchild.lchild.key)
print(root.rchild.rchild.key)
