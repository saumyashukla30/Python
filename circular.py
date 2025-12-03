class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None

class CLL:
    def __init__(self):
        self.tail = None  # Only need tail for circular list

    def isempty(self):
        return self.tail is None

    def add_start(self, data):
        new_node = Node(data)
        if self.isempty():
            new_node.next = new_node
            self.tail = new_node
        else:
            new_node.next = self.tail.next
            self.tail.next = new_node

    def add_last(self, data):
        new_node = Node(data)
        if self.isempty():
            new_node.next = new_node
            self.tail = new_node
        else:
            new_node.next = self.tail.next
            self.tail.next = new_node
            self.tail = new_node

    def delete_first(self):
        if self.isempty():
            print("List is empty")
            return

        head = self.tail.next

        # Only one node in the list
        if self.tail == head:
            self.tail = None
        else:
            self.tail.next = head.next  # Skip over the head

    def display(self):
        if self.isempty():
            print("CLL is empty")
            return
        current = self.tail.next
        while True:
            print(current.data, end=" -> ")
            current = current.next
            if current == self.tail.next:
                break
        print("(back to start)")


obj = CLL()
obj.add_start(5)
obj.add_start(15)
obj.add_last(50)
obj.add_last(100)

print("Original list:")
obj.display()

obj.delete_first()
print("\nAfter deleting first:")
obj.display()
