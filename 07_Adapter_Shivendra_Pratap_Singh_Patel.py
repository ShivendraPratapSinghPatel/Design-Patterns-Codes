"""
Adapter Pattern
Author: Shivendra Pratap Singh Patel
"""

class USSocket:
    def plug_in(self):
        return "Plugged into US socket"

class EuropeanPlug:
    def connect(self):
        return "European plug connected"

class Adapter:
    # Adapter converts one interface into another.
    def __init__(self, european_plug):
        self.european_plug = european_plug

    def plug_in(self):
        return self.european_plug.connect() + " through adapter"

if __name__ == "__main__":
    plug = EuropeanPlug()
    adapter = Adapter(plug)
    print(adapter.plug_in())
