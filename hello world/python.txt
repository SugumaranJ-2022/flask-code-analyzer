# Import necessary modules
import math

# Empty line for space

# Class definition: Base class
class Shape:
    def __init__(self, name):
        self.name = name
    
    def area(self):
        raise NotImplementedError("Subclasses should implement this method")

    def perimeter(self):
        raise NotImplementedError("Subclasses should implement this method")

# Class definition: Rectangle subclass
class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

# Class definition: Circle subclass
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
    
    def area(self):
        return math.pi * (self.radius ** 2)
    
    def perimeter(self):
        return 2 * math.pi * self.radius

# Class definition: Triangle subclass
class Triangle(Shape):
    def __init__(self, a, b, c):
        super().__init__("Triangle")
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        # Using Heron's formula
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    
    def perimeter(self):
        return self.a + self.b + self.c

# Function definition: Utility to print shape details
def print_shape_details(shape):
    """
    This function prints the area and perimeter of a shape.
    It expects a Shape object as the argument.
    """
    print(f"{shape.name} Area: {shape.area()}")
    print(f"{shape.name} Perimeter: {shape.perimeter()}\n")

# Main script
def main():
    # Creating instances of shapes
    rectangle = Rectangle(4, 6)
    circle = Circle(5)
    triangle = Triangle(3, 4, 5)

    # Calling the function to display details
    print_shape_details(rectangle)
    print_shape_details(circle)
    print_shape_details(triangle)

# Calling main function if the script is run as main
if __name__ == "__main__":
    main()
