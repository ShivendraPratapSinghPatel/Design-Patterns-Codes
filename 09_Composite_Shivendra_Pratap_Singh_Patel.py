"""
Composite Pattern
Author: Shivendra Pratap Singh Patel
"""

class File:
    def __init__(self, name):
        self.name = name

    def show(self, indent=0):
        return "  " * indent + f"File: {self.name}"

class Folder:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, item):
        self.children.append(item)

    def show(self, indent=0):
        result = "  " * indent + f"Folder: {self.name}\n"
        for child in self.children:
            result += child.show(indent + 1) + "\n"
        return result.rstrip()

if __name__ == "__main__":
    root = Folder("Root")
    root.add(File("a.txt"))
    sub = Folder("Docs")
    sub.add(File("b.txt"))
    root.add(sub)
    print(root.show())
