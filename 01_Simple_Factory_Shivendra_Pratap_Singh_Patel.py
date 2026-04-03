"""
Simple Factory Pattern
Author: Shivendra Pratap Singh Patel
"""

class Circle:
    def draw(self):
        return "Drawing a Circle"

class Square:
    def draw(self):
        return "Drawing a Square"

class ShapeFactory:
    # The factory decides which object to create.
    @staticmethod
    def create_shape(shape_type: str):
        shape_type = shape_type.lower()
        if shape_type == "circle":
            return Circle()
        elif shape_type == "square":
            return Square()
        else:
            raise ValueError("Unknown shape type")

if __name__ == "__main__":
    shape = ShapeFactory.create_shape("circle")
    print(shape.draw())
