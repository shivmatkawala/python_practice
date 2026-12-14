# Polymorphism:
    # Def: It means "Many Forms". The same interface (method name, operator)
    # behaves differently depending on object its used.
    # You write code once and it works with many types.


# Polymorphism with Inheritance:(Method Overriding)

# A child class provides its own version of a parents method.

class Animal:
    def speak(self):
        return "Some Sound"


class Dog(Animal):
    def speak(self):
        return "woof"


class Cat(Animal):
    def speak(self):
        return "Meow"
    
# a1 = Animal()
# print(a1.speak())

# d1 = Dog()
# print(d1.speak())

# c1 = Cat()
# print(c1.speak())


# animals = [Dog(), Cat(), Animal()]
# for a in animals:
#     print(a.speak())


# Duck Typing:
# Pyhton doesnt require any shared parent class.
# if an object has the method you need, it works: 
# "If it walks like a duck, and quacks like a duck, its duck"


class Duck:
    def speak(self):
        return "Quack"


class Robot:
    def speak(self):
        return "Beep"

def make_sound(obj):
    print(obj.speak())

# make_sound(Duck())
# make_sound(Robot())


# Built-In Polymorphism:

# Function Polymorphism
# print(len("Hello"))
# print(len([1, 2, 3, 4, 5, 6 , 7]))

# Operator Polymorphism
# print(5+3)
# print("Hello" + " World")



# Operator Oveloading:

# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         return Vector(self.x+other.x, self.y+other.y)

#     def __str__(self):
#         return f"({self.x}, {self.y})"

# v1 = Vector(2, 4)
# v2 = Vector(3, 5)

# print(v1+v2)



# Method Overloading:

class Calculator:
    def add(self, a, b, c=0):
        return a+b+c

# cal1 = Calculator()
# print(cal1.add(2, 3, 5))


# Abstract Base Classes (Enforcing the interface)

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r **2

class Rectangle(Shape):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w


# shapes = [Circle(3), Rectangle(4, 5)]
# for s in shapes:
#     print(s.area())