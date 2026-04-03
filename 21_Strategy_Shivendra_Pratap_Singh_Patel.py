"""
Strategy Pattern
Author: Shivendra Pratap Singh Patel
"""

class PaymentStrategy:
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Paid {amount} using Credit Card"

class UpiPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Paid {amount} using UPI"

class Checkout:
    def __init__(self, strategy):
        self.strategy = strategy

    def process_payment(self, amount):
        return self.strategy.pay(amount)

if __name__ == "__main__":
    checkout = Checkout(UpiPayment())
    print(checkout.process_payment(500))
