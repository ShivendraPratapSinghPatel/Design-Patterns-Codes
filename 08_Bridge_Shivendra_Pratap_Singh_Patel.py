"""
Bridge Pattern
Author: Shivendra Pratap Singh Patel
"""

from abc import ABC, abstractmethod

class Device(ABC):
    @abstractmethod
    def on(self):
        pass

    @abstractmethod
    def off(self):
        pass

class TV(Device):
    def on(self):
        return "TV is on"
    def off(self):
        return "TV is off"

class Radio(Device):
    def on(self):
        return "Radio is on"
    def off(self):
        return "Radio is off"

class Remote:
    # Abstraction is separated from implementation.
    def __init__(self, device: Device):
        self.device = device

    def turn_on(self):
        return self.device.on()

    def turn_off(self):
        return self.device.off()

if __name__ == "__main__":
    remote = Remote(TV())
    print(remote.turn_on())
