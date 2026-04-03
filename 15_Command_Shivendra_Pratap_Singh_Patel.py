"""
Command Pattern
Author: Shivendra Pratap Singh Patel
"""

class Light:
    def on(self):
        return "Light is ON"

    def off(self):
        return "Light is OFF"

class OnCommand:
    def __init__(self, light):
        self.light = light

    def execute(self):
        return self.light.on()

class OffCommand:
    def __init__(self, light):
        self.light = light

    def execute(self):
        return self.light.off()

class RemoteControl:
    def __init__(self):
        self.command = None

    def set_command(self, command):
        self.command = command

    def press_button(self):
        return self.command.execute()

if __name__ == "__main__":
    light = Light()
    remote = RemoteControl()
    remote.set_command(OnCommand(light))
    print(remote.press_button())
