"""
Proxy Pattern
Author: Shivendra Pratap Singh Patel
"""

class RealImage:
    def __init__(self, filename):
        self.filename = filename
        self.load_from_disk()

    def load_from_disk(self):
        return f"Loading {self.filename} from disk"

    def display(self):
        return f"Displaying {self.filename}"

class ImageProxy:
    # Proxy controls access to the real object.
    def __init__(self, filename):
        self.filename = filename
        self.real_image = None

    def display(self):
        if self.real_image is None:
            self.real_image = RealImage(self.filename)
        return self.real_image.display()

if __name__ == "__main__":
    image = ImageProxy("photo.png")
    print(image.display())
