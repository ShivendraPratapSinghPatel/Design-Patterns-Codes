"""
Interpreter Pattern
Author: Shivendra Pratap Singh Patel
"""

class Expression:
    def interpret(self, context):
        pass

class TerminalExpression(Expression):
    def __init__(self, data):
        self.data = data

    def interpret(self, context):
        return self.data in context

class OrExpression(Expression):
    def __init__(self, expr1, expr2):
        self.expr1 = expr1
        self.expr2 = expr2

    def interpret(self, context):
        return self.expr1.interpret(context) or self.expr2.interpret(context)

class AndExpression(Expression):
    def __init__(self, expr1, expr2):
        self.expr1 = expr1
        self.expr2 = expr2

    def interpret(self, context):
        return self.expr1.interpret(context) and self.expr2.interpret(context)

if __name__ == "__main__":
    john = TerminalExpression("John")
    mary = TerminalExpression("Mary")
    is_male = TerminalExpression("male")
    is_married = TerminalExpression("married")

    rule = AndExpression(john, is_male)
    print(rule.interpret("John is male"))
