"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20.1 Recursion (applied to 19.1 Algorithms)
Topic: Recursive Binary Search

Description:
    The same binary search idea expressed recursively. The function
    calls itself on a smaller half of the array each time. The base
    cases are: the value is found, or the search range becomes empty.

Expected output:
    Found 16 at index 5
    23 not found (-1)
"""


def binary_search(data, target, low, high):
    if low > high:                 # base case — range empty, not found
        return -1
    mid = (low + high) // 2
    if data[mid] == target:        # base case — found
        return mid
    elif data[mid] < target:
        return binary_search(data, target, mid + 1, high)   # upper half
    else:
        return binary_search(data, target, low, mid - 1)    # lower half


if __name__ == "__main__":
    numbers = [2, 5, 7, 9, 11, 16, 20]
    result = binary_search(numbers, 16, 0, len(numbers) - 1)
    print(f"Found 16 at index {result}")

    result = binary_search(numbers, 23, 0, len(numbers) - 1)
    print(f"23 not found ({result})")
