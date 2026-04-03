"""
Visitor Pattern
Author: Shivendra Pratap Singh Patel
"""

class Visitor:
    def visit_circle(self, circle):
        pass

    def visit_square(self, square):
        pass

class AreaVisitor(Visitor):
    def visit_circle(self, circle):
        return 3.14 * circle.radius * circle.radius

    def visit_square(self, square):
        return square.side * square.side

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def accept(self, visitor):
        return visitor.visit_circle(self)

class Square:
    def __init__(self, side):
        self.side = side

    def accept(self, visitor):
        return visitor.visit_square(self)

if __name__ == "__main__":
    visitor = AreaVisitor()
    print(Circle(5).accept(visitor))
    print(Square(4).accept(visitor))
