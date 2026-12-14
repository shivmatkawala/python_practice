# Abstraction:

    # Abstraction means hiding the complex internal details.
    # And exposing only the user wants to know.


# In python we have a class called ABC, inheriting it child 
# class becomes abstractclass

# there is one decorator abstractmethod, using it method also becomes
# abstractmethod.

# Both ABC, abstractmethod are available in module called 'abc'

# in order to perform abstraction we need to import and use it.


from abc import ABC, abstractmethod

class Shape(ABC):
    dimensions = '2D'
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    @staticmethod
    def greet(name):
        ans = f"Hello {name}"

    @classmethod
    def get_dim(cls):
        ans = f"Shapes are {cls.dimensions} Diamensional"

    def just_method(self):
        pass





# NOTE: When a class contains only abstractmethods, then it is 
# called Interface. If a class contains abstractmethods and 
# concrete methods then it is called Abstractclass


class Circle(Shape):
    from math import pi
    def __init__(self, radius):
        super().__init__()
        self.radius = radius

    def diameter(self):
        ans = 2 * self.radius
        return ans

    def area(self):
        ans = self.pi/4 * (self.radius**2)
        return ans

    def perimeter(self):
        ans = 2 * self.pi * self.radius 
        return ans

    

# c1 = Circle(5)
# print(c1.diameter())
# print(c1.area())
# print(c1.perimeter())

class Hexagon(Shape):

    def __init__(self, side, apothem):
        super().__init__()
        self.s = side
        self.a = apothem

    def perimeter(self):
        ans = 6*self.s
        return ans

    # def area(self):
    #     ans = 0.5 * self.perimeter() * self.a
    #     return ans

# obj_h = Hexagon(6, 4)
# print(obj_h.area())
# print(obj_h.perimeter())

