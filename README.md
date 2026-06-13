# 9618 A2 Computer Science — Code Reference

Worked Python examples for the **Cambridge International A Level Computer Science (9618)** A2 practical content (Paper 4). Every file is self-contained: it can be run on its own and prints sample output so you can see exactly what the code does.

Maintained by **Sir Ahmed** for A2 students.

## How to use

1. Make sure you have Python 3 installed.
2. Open any folder and run a file, for example:
   ```bash
   python 01-algorithms/searching/binary_search.py
   ```
3. Read the comment block at the top of each file — it states the syllabus reference, what the program does, and the expected output.

## Contents

| Folder | Syllabus area | Topics covered |
|--------|---------------|----------------|
| `01-algorithms` | 19.1 Algorithms | Linear & binary search, bubble & insertion sort |
| `02-abstract-data-types` | 19.1 ADTs | Stack, queue, linked list, binary tree, hash table |
| `03-recursion` | 20.1 Recursion | Factorial, Fibonacci, recursive binary search |
| `04-oop` | 20 OOP | Classes/objects, inheritance, polymorphism, encapsulation |
| `05-file-handling` | 20 File processing | Text files, serialization, exception handling |

## Notes for students

- The ADT implementations (stack, queue, linked list) use the **array + pointer** model that Cambridge uses in its pseudocode, not just Python's built-in list methods — this is what exam questions expect.
- Each recursive function clearly marks its **base case** and **recursive case**.
- Read the code top to bottom; the `if __name__ == "__main__":` block at the bottom is the demo that runs when you execute the file.
