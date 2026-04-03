"""
Factory Method Pattern
Author: Shivendra Pratap Singh Patel
"""

from abc import ABC, abstractmethod

class Product(ABC):
    @abstractmethod
    def operation(self):
        pass

class ConcreteProductA(Product):
    def operation(self):
        return "Result from Product A"

class ConcreteProductB(Product):
    def operation(self):
        return "Result from Product B"

class Creator(ABC):
    # Factory method is defined here, but subclasses decide the product.
    @abstractmethod
    def factory_method(self) -> Product:
        pass

    def some_operation(self):
        product = self.factory_method()
        return f"Creator works with {product.operation()}"

class ConcreteCreatorA(Creator):
    def factory_method(self):
        return ConcreteProductA()

class ConcreteCreatorB(Creator):
    def factory_method(self):
        return ConcreteProductB()

if __name__ == "__main__":
    creator = ConcreteCreatorA()
    print(creator.some_operation())
