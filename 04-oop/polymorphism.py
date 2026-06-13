"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20 Object-Oriented Programming
Topic: Polymorphism

Description:
    Polymorphism means 'many forms'. Objects of different classes that
    share a method name can be used interchangeably — the correct
    version runs automatically based on the object's actual type.
    Here every Shape has an area() method, so one loop can handle a
    mix of shapes without knowing each exact type.

Expected output:
    Area = 12
    Area = 28.26
    Area = 25
"""


class Shape:
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


if __name__ == "__main__":
    shapes = [Rectangle(3, 4), Circle(3), Square(5)]
    for shape in shapes:
        # the correct area() runs for each object — that is polymorphism
        print(f"Area = {shape.area():g}")
