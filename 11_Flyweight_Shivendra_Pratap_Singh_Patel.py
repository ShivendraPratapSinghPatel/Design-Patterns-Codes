"""
Flyweight Pattern
Author: Shivendra Pratap Singh Patel
"""

class TreeType:
    # Shared state that can be reused.
    def __init__(self, name, color):
        self.name = name
        self.color = color

class Tree:
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y
        self.tree_type = tree_type

    def draw(self):
        return f"Tree {self.tree_type.name} at ({self.x}, {self.y}) with color {self.tree_type.color}"

if __name__ == "__main__":
    oak = TreeType("Oak", "Green")
    tree1 = Tree(10, 20, oak)
    tree2 = Tree(30, 40, oak)
    print(tree1.draw())
    print(tree2.draw())
