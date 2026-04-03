"""
Singleton Pattern
Author: Shivendra Pratap Singh Patel
"""

class Logger:
    _instance = None

    def __new__(cls):
        # Only one object is ever created.
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def log(self, message):
        self.logs.append(message)

if __name__ == "__main__":
    a = Logger()
    b = Logger()
    a.log("First message")
    print(a is b)
    print(b.logs)
