class Queue:
    def __init__(self, max):
        self.max = max
        self.polozky = []

    def is_empty(self):
        return len(self.polozky) == 0

    def is_full(self):
        return len(self.polozky) == self.max

    def enqueue(self, item):
        if not self.is_full():
            self.polozky.append(item)
        else:
            print("Queue je plná!")

    def dequeue(self):
        if not self.is_empty():
            return self.polozky.pop(0)
        else:
            print("Queue je prázdna!")
            return None

    def show(self):
        print(self.polozky)

q = Queue(5)
q.enqueue("A")
q.enqueue("B")
q.enqueue("C")
print(q.polozky)
print(q.is_full())

removed = q.dequeue()
print(removed)
print(q.polozky)
print(q.is_empty())

q.enqueue("D")
q.enqueue("E")
q.enqueue("F")
print(q.polozky)
print(q.is_full())