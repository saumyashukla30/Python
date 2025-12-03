class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DCLL:
    def __init__(self):
        self.head = None

    def add_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            tail = self.head.prev
            tail.next = new_node
            new_node.prev = tail
            new_node.next = self.head
            self.head.prev = new_node

    def display(self):
        if not self.head:
            print("List is empty")
            return
        current = self.head
        print("Doubly Circular List:", end=" ")
        while True:
            print(current.data, end=" <-> ")
            current = current.next
            if current == self.head:
                break
        print("(head)")

    # 1. Print even nodes
    def print_even(self):
        print("Even nodes:", end=' ')
        if not self.head:
            return
        current = self.head
        while True:
            if current.data % 2 == 0:
                print(current.data, end=' ')
            current = current.next
            if current == self.head:
                break
        print()

    # Helper: Prime check
    def isPrime(self, n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    # 2. Count prime nodes
    def count_prime(self):
        count = 0
        if not self.head:
            print("Number of prime nodes: 0")
            return
        current = self.head
        while True:
            if self.isPrime(current.data):
                count += 1
            current = current.next
            if current == self.head:
                break
        print("Number of prime nodes:", count)

    # 3. Print nodes greater than 3
    def print_N_3(self):
        print("Nodes greater than 3:", end=' ')
        if not self.head:
            return
        current = self.head
        while True:
            if current.data > 3:
                print(current.data, end=' ')
            current = current.next
            if current == self.head:
                break
        print()

    # 4. Sum of first 5 node values
    def sum_first_5(self):
        total = 0
        count = 0
        if not self.head:
            print("Sum of first 5 node values: 0")
            return
        current = self.head
        while count < 5:
            total += current.data
            current = current.next
            count += 1
            if current == self.head:
                break
        print("Sum of first 5 node values:", total)

    # 5. Check if all nodes are positive
    def check_positive(self):
        if not self.head:
            print("List is empty")
            return
        current = self.head
        while True:
            if current.data <= 0:
                print("Not all nodes are positive.")
                return
            current = current.next
            if current == self.head:
                break
        print("All nodes are positive.")

dcll = DCLL()
dcll.add_end(4)
dcll.add_end(7)
dcll.add_end(1)
dcll.add_end(11)
dcll.add_end(8)
dcll.add_end(3)

dcll.display()
dcll.print_even()
dcll.count_prime()
dcll.print_N_3()
dcll.sum_first_5()
dcll.check_positive()
