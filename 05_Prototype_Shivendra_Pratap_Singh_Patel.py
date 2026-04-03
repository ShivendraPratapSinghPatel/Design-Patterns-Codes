"""
Prototype Pattern
Author: Shivendra Pratap Singh Patel
"""

import copy

class Document:
    def __init__(self, title, content):
        self.title = title
        self.content = content

    def clone(self):
        # deepcopy makes a full copy of the object.
        return copy.deepcopy(self)

    def __str__(self):
        return f"Document(title={self.title}, content={self.content})"

if __name__ == "__main__":
    original = Document("Report", "Original content")
    copied = original.clone()
    copied.title = "Copy of Report"
    print(original)
    print(copied)
