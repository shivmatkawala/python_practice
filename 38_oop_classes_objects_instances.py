# OOP: 

    # Class:
        # What class contains:
                # Header
                # Body:
                    # Variables (class variables / Propertise)

                    # Constructor / Initializer / init_method / Function (Magic, Dunder)
                        # Take the Variables / Propertise / Arguments 
                        # Initilize them.

                    # Contrete Methods / Function wrtten in a clss (static,  class)



#-------- Class:

# NOTE: class header start with keyword 'class'
# NOTE: then meaningful name of a class in Title case
# NOTE: then () if current class inheriting.

# Write a class to perform arithmetic operations of two, numbers.

class ArithmeticOperations:
    def __init__(self, num1, num2):             # self is the first argument of a instance method
        self.num1 = num1
        self.num2 = num2

    def addition(self):
        print(f"Addition of {self.num1} and {self.num2} => {self.num1 + self.num2}")

    def substraction(self):
        print(f"Substraction of {self.num1} and {self.num2} => {self.num1 - self.num2}")

    def multiplication(self):
        print(f"multiplication of {self.num1} and {self.num2} => {self.num1 * self.num2}")

    def division(self):
        print(f"division of {self.num1} and {self.num2} => {self.num1 / self.num2}")


obj1 = ArithmeticOperations(23, 12)
# obj1.addition()
# obj1.substraction()
# obj1.multiplication()
# obj1.division()



# Write a class for circle

    # Area                   Radius
    # Perimter


class Circle:
    pi = 3.14                     # Class Variable

    def __init__(self, radius):   # Constructor / # Instance Method
        self.radius = radius      # Instance Variable

    def area(self):               # Instance Method
        print(f"Area of a circle with radius {self.radius} is {self.pi * self.radius**2}")

    def perimeter(self):          # Instance Method
        print(f"Perimter of a circle with radius {self.radius} is {2 * self.pi * self.radius}")



c1 = Circle(5)
c1.area()

c2 = Circle(7)
c2.perimeter()
