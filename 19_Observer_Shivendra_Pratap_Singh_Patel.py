"""
Observer Pattern
Author: Shivendra Pratap Singh Patel
"""

class Subject:
    def __init__(self):
        self.observers = []
        self.state = None

    def attach(self, observer):
        self.observers.append(observer)

    def set_state(self, state):
        self.state = state
        for observer in self.observers:
            observer.update(self.state)

class Observer:
    def update(self, state):
        pass

class ConcreteObserver(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, state):
        return f"{self.name} received: {state}"

if __name__ == "__main__":
    subject = Subject()
    subject.attach(ConcreteObserver("Observer1"))
    subject.attach(ConcreteObserver("Observer2"))
    subject.set_state("New State")
    print("Observers notified")
