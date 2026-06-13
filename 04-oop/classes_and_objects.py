"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20 Object-Oriented Programming
Topic: Classes and Objects

Description:
    A CLASS is a blueprint; an OBJECT is an instance created from it.
    This example defines a Student class with:
        - attributes (data) set in the constructor __init__
        - methods (behaviour) that act on the object
    Two Student objects are then created from the one class.

Expected output:
    Ali (Grade 12) has an average of 78.5
    Sara (Grade 13) has an average of 91.0
"""


class Student:
    def __init__(self, name, grade):
        self.name = name        # attribute
        self.grade = grade      # attribute
        self.marks = []         # attribute

    def add_mark(self, mark):   # method
        self.marks.append(mark)

    def average(self):          # method
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)

    def report(self):           # method
        print(f"{self.name} (Grade {self.grade}) "
              f"has an average of {self.average()}")


if __name__ == "__main__":
    ali = Student("Ali", 12)
    ali.add_mark(80)
    ali.add_mark(77)
    ali.report()

    sara = Student("Sara", 13)
    sara.add_mark(95)
    sara.add_mark(87)
    sara.report()
