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

    def isPrime(self, n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5)+1):
            if n % i == 0:
                return False
        return True

   
    def count_prime(self):
        count = 0
        current = self.head
        while current:
            if self.isPrime(current.data):
                count += 1
            current = current.next
        print("Number of prime nodes:", count)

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
dll.count_prime()