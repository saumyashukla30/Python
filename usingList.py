# queue implimentation using list
class Queue:
    def __init__(self,size):
        self.queue=[]
        self.size=size
    def is_empty(self):
        return len(self.queue)==0
    def is_full(self):
        return len(self.queue)==self.size
    
    def enqueue(self,data):
        if self.is_full():
            print("Queue is full")
        else:
            self.queue.append(data)
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            self.queue.pop(0)
    def peek(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            return self.queue[0]
    def display(self):
        print("Queue: ",self.queue)

obj=Queue(5)
obj.enqueue(10)
obj.enqueue(15)
obj.enqueue(12)
obj.enqueue(17)
obj.enqueue(18)
obj.display()
print(obj.dequeue())
obj.display()
print(obj.peek())
obj.display()