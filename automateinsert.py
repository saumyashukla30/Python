# automate the insertion process
class Tree:
    def __init__(self, key):
        self.key = key
        self.lchild = None
        self.rchild = None

    def insert(self, data):
        if data < self.key:
            if self.lchild:
                self.lchild.insert(data)
            else:
                self.lchild = Tree(data)
        elif data > self.key:
            if self.rchild:
                self.rchild.insert(data)
            else:
                self.rchild = Tree(data)
        # If data == self.key, do nothing (no duplicates)

    def search(self,data):
        if self.key ==data:
            print("Found")
            return
        elif self.key>data: 
            if self.lchild:
                self.lchild.search(data)
            else:
                print("Not found")
        elif self.key<data:
            if self.rchild:
                self.rchild.search(data)
            else:
                print("not found")

    # def search(self,data):
    #     if self.key ==data:
    #         print("Found")
    #         return
    #     elif self.key>data: 
    #         if self.lchild:
    #             self.lchild.search(data)
    #     elif self.key<data:
    #         if self.rchild:
    #             self.rchild.search(data)
    #     return "not Found"

    def preorder(self):
        print(self.key,end=" ")
        if self.lchild:
            self.lchild.preorder() 
        if self.rchild:
            self.rchild.preorder()
    print("\n ")

    def postorder(self):
        if self.lchild:
            self.lchild.postorder() 

        if self.rchild:
            self.rchild.postorder()
        print(self.key,end=" ")
    print(" \n")

    def inorder(self):
        if self.lchild:
            self.lchild.inorder() 
        print(self.key,end=" ")
        if self.rchild:
            self.rchild.inorder()
    print("\n")

    def levelorder(self):
        from collections import deque
        queue=deque([self])
        # jo bhi element queue se pop krwa rahe hai ussko yaha store karrahe hai
      
        while queue:
            node=queue.popleft()
            print(node.key,end=" ")
            if node.lchild:
                queue.append(node.lchild)
            if node.rchild:
                queue.append(node.rchild)

    def delete(self, data):
        """
        Deletes a node with the given data from the BST.
        Returns the root of the modified subtree.
        """
        if data < self.key:
            if self.lchild:
                self.lchild = self.lchild.delete(data)
            else:
                print("Given node is not present")
        elif data > self.key:
            if self.rchild:
                self.rchild = self.rchild.delete(data)
            else:
                print("Given node is not present")
        else:
            # Node found — handle deletion cases
            # Case 1: Node with only one child or no child
            if self.lchild is None:
                return self.rchild
            if self.rchild is None:
                return self.lchild

            # Case 2: Node with two children
            # Find the in-order successor (smallest in right subtree)
            successor = self.rchild
            while successor.lchild:
                successor = successor.lchild

            # Replace key with successor's key
            self.key = successor.key

            # Delete the successor node
            self.rchild = self.rchild.delete(successor.key)

        return self
    def count_nodes(self):
        count=1
        if self.lchild:
            count+=self.lchild.count_nodes()
        if self.rchild:
            count+=self.rchild.count_nodes()
        return count
    def count_leaf_count(self):
        if self.lchild is None and self.rchild is None:
            return 1
        leaves=0
        if self.lchild:
            leaves+=self.lchild.count_nodes()
        if self.rchild:
            leaves+=self.rchild.count_nodes()
        return leaves
    def sum_nodes(self):
        total=self.key
        if self.lchild:
            total+=self.lchild.sum_nodes()
        if self.rchild:
            total+=self.rchild.sum_nodes()
        return total


root=Tree(50)
list=[30,70,20,40,60,80]
for value in list:
    root.insert(value)
print(root.key)
root.search(10)
root.preorder()
print("\n")
root.postorder()
print("\n")
root.inorder()
print("\n")
root.levelorder()

print(root.delete(50))

print(root.count_nodes())
print()
print(root.count_leaf_count())
print()
print(root.sum_nodes())

# root1=Tree(70)
# list=[20,50,20,30,60,25]
# for value in list:
#     root.insert(value)
# print(root1.key)
