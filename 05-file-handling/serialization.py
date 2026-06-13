"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20 File processing
Topic: Serialization of objects (saving whole objects to a file)

Description:
    Serialization converts an object into a stream of bytes that can be
    saved to a file and later 'deserialized' back into an object.
    Python provides the 'pickle' module for this. It is the practical
    equivalent of writing records to a random / binary file.

Expected output:
    Saved student to file.
    Loaded: Ahmed, grade 13
"""

import pickle

FILENAME = "student.dat"


class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade


def save(student):
    with open(FILENAME, "wb") as file:    # 'wb' = write binary
        pickle.dump(student, file)
    print("Saved student to file.")


def load():
    with open(FILENAME, "rb") as file:    # 'rb' = read binary
        return pickle.load(file)


if __name__ == "__main__":
    save(Student("Ahmed", 13))
    s = load()
    print(f"Loaded: {s.name}, grade {s.grade}")
