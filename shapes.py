class Shape:
    def get_area(self):
        pass  



class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def get_area(self):
        return 3.14 * self.radius * self.radius


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def get_area(self):
        return self.side * self.side



class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def get_area(self):
        return self.length * self.width



circle = Circle(6)
square = Square(8)
rectangle = Rectangle(4, 2)


print("Area of Circle:", circle.get_area())
print("Area of Square:", square.get_area())
print("Area of Rectangle:", rectangle.get_area())
