class BST:
    def __init__(self,key):
        self.key=key
        self.lchild=None
        self.rchild=None

    def insert(self,data):
        if data < self.key:
            if self.lchild:
                self.lchild.insert(data)
            else:
                self.lchild=BST(data)
        elif data > self.key:
            if self.rchild:
                self.rchild.insert(data)
            else:
                self.rchild=BST(data)
    def search(self,data):
        if self.key==data:
            return True
        elif data <self.key and self.lchild:
            return self.lchild.search(data)
        elif data>self.key and self.rchild:
            return self.rchild.search(data)
    def level_order(self):
        from collections import deque
        queue=deque([self])
        while queue:
            node=queue.popleft()
            print(node.key,end=" ")
            if node.lchild:
                queue.append(node.lchild)
            if node.rchild:
                queue.append(node.rchild)
obj=BST(10)
for value in [5,15,3,7,12,18]:
    obj.insert(value)





 