"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20 File processing
Topic: Reading and writing text files

Description:
    Demonstrates the three common file modes:
        'w' — write (creates / overwrites the file)
        'a' — append (adds to the end)
        'r' — read
    Using 'with open(...)' automatically closes the file afterwards,
    which is good practice.

Expected output:
    Line 1: Habib Public School
    Line 2: Computer Science 9618
    Line 3: A2 Level
"""

FILENAME = "students.txt"


def write_lines():
    with open(FILENAME, "w") as file:
        file.write("The Binary Buzz\n")
        file.write("Computer Science 9618\n")


def append_line():
    with open(FILENAME, "a") as file:
        file.write("A2 Level\n")


def read_lines():
    with open(FILENAME, "r") as file:
        line_number = 1
        for line in file:
            print(f"Line {line_number}: {line.strip()}")
            line_number += 1


if __name__ == "__main__":
    write_lines()
    append_line()
    read_lines()
