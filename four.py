class BST:
    def __init__(self, key):
        self.key = key
        self.lchild = None
        self.rchild = None

    def insert(self, data):
        if data < self.key:
            if self.lchild:
                self.lchild.insert(data)
            else:
                self.lchild = BST(data)
        elif data > self.key:
            if self.rchild:
                self.rchild.insert(data)
            else:
                self.rchild = BST(data)

    def search(self, data):
        if self.key == data:
            return True
        elif data < self.key and self.lchild:
            return self.lchild.search(data)
        elif data > self.key and self.rchild:
            return self.rchild.search(data)
        else:
            return False

    def preorder(self):
        print(self.key, end=" ")
        if self.lchild:
            self.lchild.preorder()
        if self.rchild:
            self.rchild.preorder()

    def inorder(self):
        if self.lchild:
            self.lchild.inorder()
        print(self.key, end=" ")
        if self.rchild:
            self.rchild.inorder()

    def postorder(self):
        if self.lchild:
            self.lchild.postorder()
        if self.rchild:
            self.rchild.postorder()
        print(self.key, end=" ")

    def levelorder(self):
        from collections import deque
        queue = deque([self])
        while queue:
            node = queue.popleft()
            print(node.key, end=" ")
            if node.lchild:
                queue.append(node.lchild)
            if node.rchild:
                queue.append(node.rchild)

# ✅ Execution block
root = BST(10)
for value in [5, 15, 3, 7, 12, 18]:
    root.insert(value)

print("In-order:")
root.inorder()

print("\nPre-order:")
root.preorder()

print("\nPost-order:")
root.postorder()

print("\nLevel-order:")
root.levelorder()

print("\nSearch 7:")
print(root.search(7))
