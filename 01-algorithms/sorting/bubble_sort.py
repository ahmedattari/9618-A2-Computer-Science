"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Algorithms
Topic: Bubble Sort (optimised with a swap flag)

Description:
    Repeatedly steps through the list, compares adjacent pairs and
    swaps them if they are in the wrong order. After each pass the
    largest remaining value 'bubbles' to its correct position.
    The swap flag stops the algorithm early if a pass makes no swaps
    (i.e. the list is already sorted).

Time complexity: O(n^2)

Expected output:
    Before: [5, 1, 4, 2, 8]
    After:  [1, 2, 4, 5, 8]
"""


def bubble_sort(data):
    """Sort data in place into ascending order."""
    n = len(data)
    for i in range(n - 1):
        swapped = False
        # the last i items are already in place, so stop earlier each pass
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]   # swap
                swapped = True
        if not swapped:        # no swaps this pass -> already sorted
            break
    return data


if __name__ == "__main__":
    values = [5, 1, 4, 2, 8]
    print(f"Before: {values}")
    bubble_sort(values)
    print(f"After:  {values}")
