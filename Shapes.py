from abc import ABC, abstractmethod  # abstraction

class Shape(ABC):
    def __init__(self, type):
        self.type = type

    @abstractmethod
    def getArea(self):
        pass

class Circle(Shape):
    def __init__(self, type, radius):
        super().__init__(type)
        self.radius = radius

    def getArea(self):
        print(f"The type of shape is {self.type}")
        print(f"The area is {3.14 * self.radius * self.radius}")

class Square(Shape):
    def __init__(self, type, length, breadth):
        super().__init__(type)
        self.length = length
        self.breadth = breadth

    def getArea(self):
        print(f"The type of shape is {self.type}")
        print(f"The area is {self.length * self.breadth}")

class Triangle(Shape):
    def __init__(self, type, base, height):
        super().__init__(type)
        self.base = base
        self.height = height

    def getArea(self):
        print(f"The type of shape is {self.type}")
        print(f"The area is {0.5 * self.base * self.height}")

shapes = [
    Circle('Circle', 2),
    Square('Square', 4, 5),
    Triangle('Triangle', 2, 4)
]

for shape in shapes:
    shape.getArea()
    print("---")
