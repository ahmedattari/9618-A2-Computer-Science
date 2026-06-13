"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Abstract Data Types (ADTs)
Topic: Queue (FIFO) — circular array implementation

Description:
    A queue is a First-In-First-Out structure. This is a CIRCULAR queue
    using a fixed-size array with front and rear pointers and a size
    counter. The pointers wrap around to the start of the array using
    modulo arithmetic, so freed space at the front can be reused.

Operations:
    enqueue(value) — add to the rear
    dequeue()      — remove and return from the front

Expected output:
    Enqueued A, B, C
    Dequeued A
    Dequeued B
    Front is now C
"""

MAX_SIZE = 5


class Queue:
    def __init__(self):
        self.items = [None] * MAX_SIZE
        self.front = 0
        self.rear = -1
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == MAX_SIZE

    def enqueue(self, value):
        if self.is_full():
            print("Queue full — cannot enqueue")
            return
        self.rear = (self.rear + 1) % MAX_SIZE   # wrap around
        self.items[self.rear] = value
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            print("Queue empty — cannot dequeue")
            return None
        value = self.items[self.front]
        self.front = (self.front + 1) % MAX_SIZE  # wrap around
        self.size -= 1
        return value

    def peek(self):
        if self.is_empty():
            return None
        return self.items[self.front]


if __name__ == "__main__":
    q = Queue()
    for item in ["A", "B", "C"]:
        q.enqueue(item)
    print("Enqueued A, B, C")
    print(f"Dequeued {q.dequeue()}")
    print(f"Dequeued {q.dequeue()}")
    print(f"Front is now {q.peek()}")
