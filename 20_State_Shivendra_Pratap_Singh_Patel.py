"""
State Pattern
Author: Shivendra Pratap Singh Patel
"""

class State:
    def handle(self, machine):
        pass

class IdleState(State):
    def handle(self, machine):
        machine.state = RunningState()
        return "Switching from Idle to Running"

class RunningState(State):
    def handle(self, machine):
        machine.state = IdleState()
        return "Switching from Running to Idle"

class Machine:
    def __init__(self):
        self.state = IdleState()

    def request(self):
        return self.state.handle(self)

if __name__ == "__main__":
    machine = Machine()
    print(machine.request())
    print(machine.request())
