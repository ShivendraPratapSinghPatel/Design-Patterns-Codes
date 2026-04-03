"""
Decorator Pattern
Author: Shivendra Pratap Singh Patel
"""

class Coffee:
    def cost(self):
        return 50

    def description(self):
        return "Plain Coffee"

class CoffeeDecorator:
    def __init__(self, coffee):
        self.coffee = coffee

class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return self.coffee.cost() + 10

    def description(self):
        return self.coffee.description() + ", Milk"

class SugarDecorator(CoffeeDecorator):
    def cost(self):
        return self.coffee.cost() + 5

    def description(self):
        return self.coffee.description() + ", Sugar"

if __name__ == "__main__":
    coffee = Coffee()
    coffee = MilkDecorator(coffee)
    coffee = SugarDecorator(coffee)
    print(coffee.description(), coffee.cost())
