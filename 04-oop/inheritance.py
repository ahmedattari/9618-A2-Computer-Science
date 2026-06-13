"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20 Object-Oriented Programming
Topic: Inheritance

Description:
    Inheritance lets a SUBCLASS (child) reuse the attributes and methods
    of a SUPERCLASS (parent) and add its own. Here Teacher and Student
    both inherit shared behaviour from Person, avoiding duplicate code.
    super().__init__() calls the parent constructor.

Expected output:
    Ali is a person.
    Ms Khan teaches Computer Science.
    Bilal studies in grade 12.
"""


class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"{self.name} is a person.")


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)     # run the parent constructor
        self.subject = subject

    def introduce(self):           # overrides Person.introduce
        print(f"{self.name} teaches {self.subject}.")


class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def introduce(self):           # overrides Person.introduce
        print(f"{self.name} studies in grade {self.grade}.")


if __name__ == "__main__":
    p = Person("Ali")
    p.introduce()

    t = Teacher("Ms Khan", "Computer Science")
    t.introduce()

    s = Student("Bilal", 12)
    s.introduce()
