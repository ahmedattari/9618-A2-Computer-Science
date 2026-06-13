"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Algorithms
Topic: Linear Search

Description:
    Searches an array one element at a time from the start until the
    target value is found or the end of the array is reached.
    Works on both sorted and unsorted data.

Time complexity: O(n)

Expected output:
    Found 23 at index 4
    19 was not found in the list
"""


def linear_search(data, target):
    """Return the index of target in data, or -1 if not present."""
    for index in range(len(data)):
        if data[index] == target:
            return index          # value found -> stop searching
    return -1                     # whole array checked, not found


if __name__ == "__main__":
    numbers = [8, 2, 15, 7, 23, 4, 16]

    result = linear_search(numbers, 23)
    if result != -1:
        print(f"Found 23 at index {result}")
    else:
        print("23 was not found in the list")

    result = linear_search(numbers, 19)
    if result != -1:
        print(f"Found 19 at index {result}")
    else:
        print("19 was not found in the list")
