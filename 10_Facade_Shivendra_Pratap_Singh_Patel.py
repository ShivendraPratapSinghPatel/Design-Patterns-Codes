"""
Facade Pattern
Author: Shivendra Pratap Singh Patel
"""

class CPU:
    def freeze(self):
        return "CPU freeze"

class Memory:
    def load(self):
        return "Memory load"

class Disk:
    def read(self):
        return "Disk read"

class ComputerFacade:
    # Facade gives one simple interface over many subsystems.
    def __init__(self):
        self.cpu = CPU()
        self.memory = Memory()
        self.disk = Disk()

    def start(self):
        return [self.cpu.freeze(), self.memory.load(), self.disk.read()]

if __name__ == "__main__":
    computer = ComputerFacade()
    print(computer.start())
