class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DLL:
    def __init__(self):
        self.head = None

    def add_node(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def print_greater(self):
        print("Nodes greater than 5:", end=" ")
        current = self.head
        while current:
            if current.data > 5:
                print(current.data, end=" ")
            current = current.next
        print()

    def display(self): 
        current = self.head
        while current:
            print(current.data, end=' -> ')
            current = current.next
        print("None")

dll = DLL()
dll.add_node(7)
dll.add_node(4)
dll.add_node(9)
dll.add_node(2)
dll.add_node(11)
dll.add_node(3)

dll.display()
dll.print_greater()