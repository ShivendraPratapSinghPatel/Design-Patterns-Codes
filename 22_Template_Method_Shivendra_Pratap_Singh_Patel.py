"""
Template Method Pattern
Author: Shivendra Pratap Singh Patel
"""

from abc import ABC, abstractmethod

class DataProcessor(ABC):
    # The template method defines the fixed steps.
    def process(self):
        self.read()
        self.transform()
        self.save()

    def read(self):
        return "Reading data"

    @abstractmethod
    def transform(self):
        pass

    def save(self):
        return "Saving data"

class CSVProcessor(DataProcessor):
    def transform(self):
        return "Transforming CSV data"

if __name__ == "__main__":
    processor = CSVProcessor()
    processor.process()
    print("CSV processing done")
