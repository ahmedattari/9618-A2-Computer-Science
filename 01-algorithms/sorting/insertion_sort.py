"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Algorithms
Topic: Insertion Sort

Description:
    Builds the sorted list one item at a time. Each new item is
    compared backwards against the already-sorted portion and the
    larger items are shifted right to make room for it.

Time complexity: O(n^2)

Expected output:
    Before: [9, 5, 1, 4, 3]
    After:  [1, 3, 4, 5, 9]
"""


def insertion_sort(data):
    """Sort data in place into ascending order."""
    for i in range(1, len(data)):
        current = data[i]      # the item we are inserting
        j = i - 1
        # shift larger items one place to the right
        while j >= 0 and data[j] > current:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = current  # drop current into the gap
    return data


if __name__ == "__main__":
    values = [9, 5, 1, 4, 3]
    print(f"Before: {values}")
    insertion_sort(values)
    print(f"After:  {values}")
