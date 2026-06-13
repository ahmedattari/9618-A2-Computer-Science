"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20 Exception handling
Topic: try / except / else / finally and raising exceptions

Description:
    Exception handling lets a program deal with run-time errors
    gracefully instead of crashing. The structure is:
        try     — code that might fail
        except  — runs only if a matching error occurs
        else    — runs only if NO error occurred
        finally — always runs (e.g. clean-up)
    'raise' lets you trigger your own exception for invalid input.

Expected output:
    Error: cannot divide by zero
    10 / 2 = 5.0
    Error: age cannot be negative
    Done.
"""


def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: cannot divide by zero")
    else:
        print(f"{a} / {b} = {result}")


def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    print(f"Age set to {age}")


if __name__ == "__main__":
    safe_divide(10, 0)
    safe_divide(10, 2)

    try:
        set_age(-5)
    except ValueError as e:
        print(f"Error: {e}")
    finally:
        print("Done.")
