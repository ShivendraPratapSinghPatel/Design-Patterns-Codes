"""
Chain of Responsibility Pattern
Author: Shivendra Pratap Singh Patel
"""

class Handler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, amount):
        if self.next_handler:
            return self.next_handler.handle(amount)
        return "No one can handle this request"

class Manager(Handler):
    def handle(self, amount):
        if amount <= 1000:
            return "Manager approved"
        return super().handle(amount)

class Director(Handler):
    def handle(self, amount):
        if amount <= 5000:
            return "Director approved"
        return super().handle(amount)

if __name__ == "__main__":
    chain = Manager(Director())
    print(chain.handle(3000))
