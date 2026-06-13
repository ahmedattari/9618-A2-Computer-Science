"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Abstract Data Types (ADTs)
Topic: Binary Search Tree (BST)

Description:
    An ordered binary tree: for any node, all values in its LEFT
    subtree are smaller and all values in its RIGHT subtree are larger.
    Insertion and an in-order traversal (which visits nodes in sorted
    order) are shown using recursion.

    Note: Cambridge sometimes models trees as an array of nodes with
    left/right pointers and a root pointer. The object version below is
    easier to read; the logic (compare, then go left or right) is the
    same.

Expected output:
    In-order traversal: [2, 5, 8, 12, 18, 25, 30]
    Found 18? True
"""


class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            return Node(value)              # found the empty spot
        if value < node.data:
            node.left = self._insert(node.left, value)
        else:
            node.right = self._insert(node.right, value)
        return node

    def search(self, value):
        current = self.root
        while current is not None:
            if value == current.data:
                return True
            elif value < current.data:
                current = current.left
            else:
                current = current.right
        return False

    def in_order(self):
        result = []
        self._in_order(self.root, result)
        return result

    def _in_order(self, node, result):
        if node is not None:
            self._in_order(node.left, result)   # visit left subtree
            result.append(node.data)             # visit this node
            self._in_order(node.right, result)   # visit right subtree


if __name__ == "__main__":
    tree = BinaryTree()
    for v in [12, 5, 18, 2, 8, 25, 30]:
        tree.insert(v)
    print(f"In-order traversal: {tree.in_order()}")
    print(f"Found 18? {tree.search(18)}")
