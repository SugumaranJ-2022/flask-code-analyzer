# Importing necessary module
import sys

# Sample class definition
class Sample:
    def __init__(self):
        """Constructor method"""
        self.message = "Hello, Python!"

    def greet(self):
        """Returns greeting message"""
        return self.message

    def add_numbers(self, a, b):
        """Adds two numbers"""
        return a + b

# Creating an object of Sample class
obj = Sample()
print(obj.greet())
print(obj.add_numbers(5, 10))
