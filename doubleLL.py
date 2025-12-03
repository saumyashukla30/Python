class Node:
    def __init__(self,data):
        self.data=data 
        self.prev=None
        self.next=None
class DLL:
    def __init__(self):
        self.head=None

# add at start

    def add_start(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
        else:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node

# creating object of new node
# add at end
    def add_last(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
        current=self.head
        while current.next is not None:
            current=current.next
        current.next=new_node
        new_node.prev=current

# del at start

    def del_start(self):
        if  self.head is None:
            print("DLL is empty")
            return
        if self.head.next is None:
            # 2 node rahe toh last wale se connection tute jayega
            self.head=None
        else:
            self.head=self.head.next
            self.head.prev=None
#  del at last       
    def del_end(self):
        if  self.head is None:
            print("DLL is empty")
            return
        if self.head.next is None:
            # 2 node rahe toh last wale se connection tute jayega
            self.head=None
        else:
            current=self.head
            while current.next is not None:
                current=current.next
            current.prev.next=None

    def display(self):
        if  self.head is None:
            print("DLL is empty")
        else:
            current=self.head
            while current is not None:
                print(current.data,"->",end=" ")
                current=current.next

obj=DLL()
obj.add_start(10)
obj.add_start(20)
obj.add_start(30)
obj.add_start(30)
obj.add_start(40)
# obj.display()
# print(end='')
# obj.add_last(50)
# obj.display()
# print(end='')
# obj.del_start()
obj.del_end()
obj.display()






