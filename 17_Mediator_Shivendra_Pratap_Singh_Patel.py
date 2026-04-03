"""
Mediator Pattern
Author: Shivendra Pratap Singh Patel
"""

class ChatRoom:
    def show_message(self, user, message):
        return f"{user.name}: {message}"

class User:
    def __init__(self, name, room):
        self.name = name
        self.room = room

    def send(self, message):
        return self.room.show_message(self, message)

if __name__ == "__main__":
    room = ChatRoom()
    alice = User("Alice", room)
    print(alice.send("Hello everyone"))
