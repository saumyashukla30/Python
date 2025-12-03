class node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LL:
    def __init__(self):
        self.head=None

    def add_end(self,data):
        new_node=node(data)
        if self.head is None:
            self.head=new_node
        
        else:
            current=self.head
            while current.next is not None:
                current=current.next
            current.next=new_node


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

    def del_value(self, data):
        if self.head is None:
            print("empty")
            return
        if data == self.head.data:
            self.head = self.head.next
            return
        current = self.head
        while current.next is not None:
            if data == current.next.data:
                break
            current = current.next
        if current.next is None:
            print("out of bound")
        else:
            current.next = current.next.next

    def display(self):
        current = self.head
        while current:
            print(current.data, end='->')
            current = current.next
        print("None")

    def Reverse(self):
        prev = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def search(self, data):
        current = self.head
        while current is not None:
            if current.data == data:
                print("found")
                return
            current = current.next
        print("not found")

    def display_recursive(self, node=None):
        if node is None:
            node = self.head
        if node is None:
            print("None")
            return
        print(node.data, end='->')
        if node.next is not None:
            self.display_recursive(node.next)
        else:
            print("None")

    # remove duplicate        
    def remove_duplicates(self):
        current = self.head
        prev = None
        seen = set()

    while current:
        if current.data in seen:
            # Duplicate found; remove it
            prev.next = current.next
        else:
            seen.add(current.data)
            prev = current
        current = current.next


# Test
ll = LL()

ll.add_end(10)
ll.add_end(20)
ll.add_end(30)

ll.display()              # 10->20->30->None
ll.display_recursive()    # 10->20->30->None
ll.display()              # 10->20->30->None

ll.Reverse()
ll.display()              # 30->20->10->None

ll.search(30)             # found

ll.del_value(20)
ll.display()              # 30->10->None
