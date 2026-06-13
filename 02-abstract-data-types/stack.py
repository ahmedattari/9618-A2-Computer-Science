"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Abstract Data Types (ADTs)
Topic: Stack (LIFO) — array + top pointer implementation

Description:
    A stack is a Last-In-First-Out structure. This version mirrors the
    Cambridge model: a fixed-size array with a 'top' pointer and
    explicit overflow / underflow checks, rather than relying on
    Python's built-in list methods.

Operations:
    push(value) — add to the top
    pop()       — remove and return the top
    peek()      — view the top without removing it
    is_empty() / is_full()

Expected output:
    Pushed 10, 20, 30
    Top item is 30
    Popped 30
    Popped 20
    Stack empty? False
"""

MAX_SIZE = 5


class Stack:
    def __init__(self):
        self.items = [None] * MAX_SIZE
        self.top = -1                 # -1 means the stack is empty

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == MAX_SIZE - 1

    def push(self, value):
        if self.is_full():
            print("Stack overflow — cannot push")
            return
        self.top += 1
        self.items[self.top] = value

    def pop(self):
        if self.is_empty():
            print("Stack underflow — cannot pop")
            return None
        value = self.items[self.top]
        self.top -= 1
        return value

    def peek(self):
        if self.is_empty():
            return None
        return self.items[self.top]


if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    s.push(30)
    print("Pushed 10, 20, 30")
    print(f"Top item is {s.peek()}")
    print(f"Popped {s.pop()}")
    print(f"Popped {s.pop()}")
    print(f"Stack empty? {s.is_empty()}")
