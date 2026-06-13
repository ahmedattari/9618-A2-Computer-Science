"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20.1 Recursion
Topic: Fibonacci sequence

Description:
    Each term is the sum of the previous two:
        0, 1, 1, 2, 3, 5, 8, 13, ...
    Recursive definition:
        fib(0) = 0, fib(1) = 1            (base cases)
        fib(n) = fib(n-1) + fib(n-2)      (recursive case)

    Note: the recursive version re-computes the same values many times,
    so it is elegant but inefficient for large n. It is shown because
    Cambridge expects students to be able to trace recursive calls.

Expected output:
    First 8 Fibonacci numbers: [0, 1, 1, 2, 3, 5, 8, 13]
"""


def fibonacci(n):
    if n == 0:                                  # base case
        return 0
    elif n == 1:                                # base case
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)  # recursive case


if __name__ == "__main__":
    sequence = [fibonacci(i) for i in range(8)]
    print(f"First 8 Fibonacci numbers: {sequence}")
