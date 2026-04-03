"""
Memento Pattern
Author: Shivendra Pratap Singh Patel
"""

class Memento:
    def __init__(self, state):
        self.state = state

class Originator:
    def __init__(self, state):
        self.state = state

    def save(self):
        return Memento(self.state)

    def restore(self, memento):
        self.state = memento.state

if __name__ == "__main__":
    editor = Originator("Version 1")
    backup = editor.save()
    editor.state = "Version 2"
    editor.restore(backup)
    print(editor.state)
