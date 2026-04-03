"""
Builder Pattern
Author: Shivendra Pratap Singh Patel
"""

class House:
    def __init__(self):
        self.walls = None
        self.roof = None
        self.floor = None

    def __str__(self):
        return f"House(walls={self.walls}, roof={self.roof}, floor={self.floor})"

class HouseBuilder:
    # Builder creates a complex object step by step.
    def __init__(self):
        self.house = House()

    def build_walls(self):
        self.house.walls = "Brick Walls"
        return self

    def build_roof(self):
        self.house.roof = "Tiled Roof"
        return self

    def build_floor(self):
        self.house.floor = "Concrete Floor"
        return self

    def get_result(self):
        return self.house

if __name__ == "__main__":
    house = HouseBuilder().build_walls().build_roof().build_floor().get_result()
    print(house)
