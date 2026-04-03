"""
Abstract Factory Pattern
Author: Shivendra Pratap Singh Patel
"""

from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def paint(self):
        pass

class Checkbox(ABC):
    @abstractmethod
    def paint(self):
        pass

class WinButton(Button):
    def paint(self):
        return "Windows Button"

class WinCheckbox(Checkbox):
    def paint(self):
        return "Windows Checkbox"

class MacButton(Button):
    def paint(self):
        return "Mac Button"

class MacCheckbox(Checkbox):
    def paint(self):
        return "Mac Checkbox"

class GUIFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass

    @abstractmethod
    def create_checkbox(self):
        pass

class WindowsFactory(GUIFactory):
    def create_button(self):
        return WinButton()
    def create_checkbox(self):
        return WinCheckbox()

class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()
    def create_checkbox(self):
        return MacCheckbox()

if __name__ == "__main__":
    factory = WindowsFactory()
    print(factory.create_button().paint())
    print(factory.create_checkbox().paint())
