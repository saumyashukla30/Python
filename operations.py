class node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LL:
    def __init__(self):
        self.head = None

    def add_start(self, data):
        new_node = node(data)
        new_node.next = self.head
        self.head = new_node

    def add_end(self, data):
        new_node = node(data)  
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
            
    def del_start(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head = self.head.next


    def del_end(self):
        if self.head is None:
            print("empty")
        elif self.head.next is None:
            self.head = None
        else:
            current = self.head
            while current.next.next:
                current = current.next
            current.next = None

    def display(self):
        current = self.head
        while current:
            print(current.data, end='->')
            current = current.next
        print("None")


ll = LL()
ll.add_start(10)
ll.add_start(20)
ll.add_start(40)
ll.add_start(50)
ll.add_end(10)
ll.add_end(20)
ll.add_end(30)

ll.display()
