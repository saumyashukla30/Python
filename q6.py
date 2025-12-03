class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CSLL:
    def __init__(self):
        self.head = None

   
    def add_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head

    def display(self):
        if not self.head:
            print("List is empty")
            return
        current = self.head
        print("Circular List:", end=' ')
        while True:
            print(current.data, end=' -> ')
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

    # check prime
    def isPrime(self, n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    #2. Count prime nodes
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

    # 3. Print nodes less than 10
    def print_L_10(self):
        print("Nodes less than 10:", end=' ')
        if not self.head:
            return
        current = self.head
        while True:
            if current.data < 10:
                print(current.data, end=' ')
            current = current.next
            if current == self.head:
                break
        print()

    #4. Sum of first 5 node values
    def sum_first(self):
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

    #5. Check if any node is zero
    def check_zero(self):
        if not self.head:
            print("List is empty")
            return
        current = self.head
        while True:
            if current.data == 0:
                print("There is at least one node with value 0.")
                return
            current = current.next
            if current == self.head:
                break
        print("No node with value 0 found.")


ll = CSLL()
ll.add_end(7)
ll.add_end(0)
ll.add_end(13)
ll.add_end(8)
ll.add_end(2)
ll.add_end(12)

ll.display()
ll.print_even()
ll.count_prime()
ll.print_L_10()
ll.sum_first()
ll.check_zero()
