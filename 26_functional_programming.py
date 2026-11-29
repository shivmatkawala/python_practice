# Functional Programming Paradigm:
    # Writing programs as independent block of codes.
    # To avoid execution of un-necessary programs we use functional programming paradigm
    # It also enhances the readibility of program.
    # Also it impoves maintainability of programmes
    # Reusibility of code increased
    # Duplication of code also reduced.

#--------------- Programs with procedural way:
# Write a program to to greet customer.
# print("Hello Dear Customer..!")

# Write a program to display table of 9.
# count = 1
# while count <= 10:
#     print(f"9 * {count} = {9*count}")
#     count+=1

# Write a program to get the area of circle.
from math import pi
# radius = eval(input("Enter the radius of circle: "))
# print(f"Area of a circle is {pi*(radius**2)}")

# -------------------- Programs with Functional way:

    # Syntax:
    # def function_name(arguments):
    #     operation

# Write a program to to greet customer.
# def greet_customer():
#     print("Hello Dear Customer..!")


# Write a program to display table of 9.
# def table_of_9():
#     count = 1
#     while count <= 10:
#         print(f"9 * {count} = {9*count}")
#         count+=1


# Write a program to get the area of circle.

# def area_of_circle(radius:eval):
#     from math import pi
#     print(f"Area of a circle is {pi * (radius**2)}")


# greet_customer()
# table_of_9()
# area_of_circle(5)


# greet_customer()
# greet_customer()
# greet_customer()
# greet_customer()

# Types of Functions (On the basis of Arguments):

    # No Argument Function
    # Single Argument Function
    # Positional Argument Function (Takes Multiple Arguments)
    # Default Argument Function
    # Keyword Argument Function
    # Variable Length Argument Function
    # Variable Length Keyword Argument Function