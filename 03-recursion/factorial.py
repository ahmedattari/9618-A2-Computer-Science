"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20.1 Recursion
Topic: Factorial

Description:
    n! = n * (n-1) * ... * 1.  Defined recursively as:
        factorial(0) = 1                  (base case)
        factorial(n) = n * factorial(n-1) (general / recursive case)
    Every recursive solution needs a BASE CASE to stop the recursion.

Expected output:
    factorial(5) = 120
    factorial(0) = 1
"""


def factorial(n):
    if n == 0:                     # base case — stops the recursion
        return 1
    return n * factorial(n - 1)    # recursive case


if __name__ == "__main__":
    print(f"factorial(5) = {factorial(5)}")
    print(f"factorial(0) = {factorial(0)}")
