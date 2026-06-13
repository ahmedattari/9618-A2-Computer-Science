"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Algorithms
Topic: Binary Search

Description:
    Searches a SORTED array by repeatedly halving the search range.
    Compares the target with the middle element and discards the half
    that cannot contain the target.

Important: the data MUST be sorted in ascending order first.

Time complexity: O(log n)

Expected output:
    Found 23 at index 6
    19 was not found in the list
"""


def binary_search(data, target):
    """Return the index of target in a sorted array, or -1 if absent."""
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2      # integer division -> middle index
        if data[mid] == target:
            return mid               # found
        elif data[mid] < target:
            low = mid + 1            # target is in the upper half
        else:
            high = mid - 1           # target is in the lower half
    return -1                        # not found


if __name__ == "__main__":
    numbers = [2, 4, 7, 8, 15, 16, 23]   # must be sorted

    result = binary_search(numbers, 23)
    print(f"Found 23 at index {result}" if result != -1
          else "23 was not found in the list")

    result = binary_search(numbers, 19)
    print(f"Found 19 at index {result}" if result != -1
          else "19 was not found in the list")
