 #!/usr/bin/env python3

class Coffee:
    """Represents a coffee sold at the bookstore."""

    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        # Only Small, Medium or Large are allowed
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        # Prints a thank-you and raises the price by 1
        print("This coffee is great, here’s a tip!")
        self.price += 1