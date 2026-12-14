# # Classes:

# class Shapes:
#     def area(self):
#         pass
    
#     def perimeter(self):
#         pass


# # Write a class for Rectangle

# class Rectangle(Shapes):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         ans = self.length * self.width
#         return ans

#     def perimeter(self):
#         ans = (self.length*2) + (self.width*2)
#         return ans


# # Write a class for Square

# class Square(Shapes):
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         ans = self.side **2
#         return ans
    
#     def perimeter(self):
#         ans = self.side * 4


# # Write a class for Circle

# class Circle(Shapes):
#     from math import pi

#     def __init__(self, redius):
#         self.redius = redius

#     def area(self):
#         ans = (self.pi/4) * (self.redius **2)
#         return ans

#     def perimeter(self):
#         ans = 2 * self.pi * self.redius
#         return ans

# # Rectangle,  Square,  Circle ==> Same Methods
# # 2D Shapes

# r1 = Rectangle(length=5, width=3)
# print(r1.area())

# c1 = Circle(7)
# print(c1.area())

# s1 = Square(9)
# print(s1.area())



#------------------------- Inheritance:

# class A:
#     def method_a(self):
#         print("from class A")

# class B(A):
#     def method_b(self):
#         print("from class B")

# class C(B):
#     def method_c(self):
#         print("from class C")


# obj_C = C()
# obj_C.method_a()
# obj_C.method_b()
# obj_C.method_c()


# class A:
#     def method_a(self):
#         print("from class A")


# class B(A):
#     def method_b(self):
#         print("from class B")


# class C(A):
#     def method_c(self):
#         print("from class C")


# class D(A):
#     def method_d(self):
#         print("from class D")



# # obj_a = A()
# # obj_a.method_a()

# print("---------Class B")
# obj_b = B()
# obj_b.method_a()
# obj_b.method_b()

# print("---------Class C")

# obj_c = C()
# obj_c.method_a()
# obj_c.method_c()

# print("---------Class D")
# obj_d = D()
# obj_d.method_a()
# obj_d.method_d()


# class E(B, C, D):
#     def method_e(self):
#         print("from class E")


# obj_e = E()
# obj_e.method_a()    # From Class A
# obj_e.method_b()    # From Class B
# obj_e.method_c()    # From Class C
# obj_e.method_d()    # From Class D
# obj_e.method_e()    # From Class E


#------------ Inheritance Real Time Example

class ArithOps:

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def addition(self):
        ans = self.num1 + self.num2
        return ans
    
    def substraction(self):
        ans = self.num1 - self.num2
        return ans

    def division(self):
        ans = self.num1 / self.num2
        return ans

    def multiplication(self):
        ans = self.num1 * self.num2
        return ans


class Result(ArithOps):
    def __init__(self, num1, num2):
        super().__init__(num1, num2)

        self.num1 = num1
        self.num2 = num2

    def power(self):
        ans = self.num1 ** self.num2
        return ans

    def mod(self):
        ans = self.num1 % self.num2
        return ans

    def percent(self):
        ans = (self.num2/self.num1) * 100
        return ans


r1 = Result(45, 12)
print(r1.addition())
print(r1.substraction())
print(r1.division())
print(r1.multiplication())

print(r1.mod())
print(r1.power())
print(r1.percent())