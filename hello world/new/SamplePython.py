import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

circles = [Circle(3), Circle(5), Circle(7)]
for i, circle in enumerate(circles):
    print(f"Circle {i+1}: Radius={circle.radius}, Area={circle.area()}, Circumference={circle.circumference()}")
