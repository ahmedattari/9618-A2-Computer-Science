"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Abstract Data Types (ADTs)
Topic: Linked List — array of nodes with a free list

Description:
    Cambridge implements linked lists using a STATIC array of nodes
    rather than dynamic objects. Each node stores a data value and a
    'next pointer' (the array index of the following node). Two
    pointers are maintained:
        start_pointer — index of the first node in the list
        free_pointer  — index of the first node on the free list
    A null pointer is represented by -1.

    This file mirrors that exam model so students can map the code
    directly onto Cambridge pseudocode questions.

Expected output:
    List contents: 12 -> 25 -> 37 -> None
    Found 25? True
    Found 99? False
"""

MAX_NODES = 7
NULL = -1


class LinkedList:
    def __init__(self):
        # parallel arrays: data[i] and next_pointer[i] form one node
        self.data = [None] * MAX_NODES
        self.next_pointer = [0] * MAX_NODES
        self.start_pointer = NULL
        self.free_pointer = 0
        # link every node into the free list initially
        for i in range(MAX_NODES - 1):
            self.next_pointer[i] = i + 1
        self.next_pointer[MAX_NODES - 1] = NULL

    def insert(self, value):
        """Insert a value at the front of the list."""
        if self.free_pointer == NULL:
            print("List full — no free nodes")
            return
        new_node = self.free_pointer              # take a node off the free list
        self.free_pointer = self.next_pointer[new_node]
        self.data[new_node] = value
        self.next_pointer[new_node] = self.start_pointer
        self.start_pointer = new_node

    def search(self, value):
        """Return True if value is in the list."""
        current = self.start_pointer
        while current != NULL:
            if self.data[current] == value:
                return True
            current = self.next_pointer[current]
        return False

    def display(self):
        """Print the list by following the next pointers."""
        current = self.start_pointer
        parts = []
        while current != NULL:
            parts.append(str(self.data[current]))
            current = self.next_pointer[current]
        print("List contents: " + " -> ".join(parts) + " -> None")


if __name__ == "__main__":
    ll = LinkedList()
    ll.insert(37)
    ll.insert(25)
    ll.insert(12)
    ll.display()
    print(f"Found 25? {ll.search(25)}")
    print(f"Found 99? {ll.search(99)}")
