"""
Iterator Pattern
Author: Shivendra Pratap Singh Patel
"""

class NumberCollection:
    def __init__(self, numbers):
        self.numbers = numbers

    def __iter__(self):
        return NumberIterator(self.numbers)

class NumberIterator:
    def __init__(self, numbers):
        self.numbers = numbers
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.numbers):
            value = self.numbers[self.index]
            self.index += 1
            return value
        raise StopIteration

if __name__ == "__main__":
    collection = NumberCollection([1, 2, 3])
    for number in collection:
        print(number)
