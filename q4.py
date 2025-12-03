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


    def sumN(self):
        total = 0
        count = 0
        current = self.head
        while current and count < 5:
            total += current.data
            count += 1
            current = current.next
        print("Sum of first 5 node values:", total)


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
dll.sumN()