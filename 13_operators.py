# Operator:
    # Expression => x+y = 7
    # x, y => variables
    # 7 => constant
    # +, = => Operators

    # NOTE: Operators define the type of operation on operands.

# Types of Operators:
    # Arithmetic Operators:
        # Addition [Add's two numbers or concatenats strings, collections]+
        # Substraction [Substracts one number from another]-
        # Multiplication [To get the product of two numbers, also used for repetation]*
        # True Division [Dividing number until we dont get 0 or very close 0 as remainder]/
        # Floor Division [Dividing number, stop division once remainder is smaller than divisior] //
        # Power [To perform Exponentiation]**
        # Modulus [To get the remainder after Floor division] %
# num1 = 5
# num2 = 3
# print(f"Addition:{num1+num2}")
# print(f"Substraction:{num1-num2}")
# print(f"MUltiplication:{num1*num2}")
# print(f"True Division:{num1/num2}")
# print(f"Floor Division:{num1//num2}")
# print(f"Power:{num1**num2}")
# print(f"Modulus:{num1%num2}")

    # Assignment Operators:
        # Assign =
        # Add and Assign +=
        # Substract and Assign -=
        # Multiply and Assign *=
        # True Divide and Assign /=
        # Floor Divide and Assign //=
        # Power and Assign **=
        # Modulus and Assign %=

# num = 10
# # num = num + 2
# num+=2
# num-=4
# num*=5
# num/=2
# num //=3
# num**=2
# num%=8
# print(num)

    # Comparision Operators:  Return answers in booleans
        # Equal to ==
        # Not Equal to !=
        # Greater than >
        # Lesser than <
        # Greater than or Equal to >=
        # Lesser than or Equal to <=

x = 5
y = 3
z = 2
# print(x == y)
# print(x != y)
# print(y > x)
# print(y > z)
# print(x >=y)
# print(x >= 5)
# print(x <= 5)
# print(x <=y)
# print(x>y>z)
# print(z<x>y)
# print(y<x>z)
# print(x<z<y)

    # Membership Operators: only for iterables
        # in
        # not in

name = "ASDFGHJghjhgfdty765ehjw7dtfsbnkieu789qoskncb"
# print('z' in name)
# print('i' in name)
# print('t' not in name)

l1 =[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
# print(7 in l1)
# print(100 in l1)
# print(10 not in l1)

    # Identity Operators:
        # is 
        # is not

# list1 = [1, 2.2, True, [100, 200, 300]]
# list2 = list1
# print(list1, id(list1))
# print(list2, id(list2))
# print(list1 is list2)


# Shallow Copy:
# list1 = [1, 2.2, True, [100, 200, 300]]
# list2 = list1.copy()

# print(list1, id(list1))
# print(list2, id(list2))
# print(list1 is list2)

# print(list1[3], id(list1[3]))
# print(list2[3], id(list2[3]))
# print(list1[3] is list2[3])

from copy import deepcopy

list1 = [1, 2.2, True, [100, 200, 300]]
list2 = deepcopy(list1)

# print(list1, id(list1))
# print(list2, id(list2))

# print(list1[3], id(list1[3]))
# print(list2[3], id(list2[3]))

# print(list1 is list2)

#---------------------------------------------
    # Logical  Operators:
        # and   => True and True => True; True and False => False; False and False => False
        # or
        # not

x = 5
y = 3
z = 2
# print((x > y) and (y > z) and (z < x) and (y < x) and (x>y>z))
# # True and True  => True

# print((x > y) and (y > z) and (z < x) and (y > x) and (x>y>z))
# # True and False  => False

# print((x > y) or (y > x))  # True or True = > True;  True or False => True; False or False => False
# True or False

# print(not(x > y))


# --------------------------------------------------------
# Ternary Operators:
    # Single line expressions.
    # To get the conditional output.
    # if, else are used in ternary operatory

# Ex: Write a program where you can check eligibility 
# of a citizen to get the voter card on the basis of age.

# age = 22

# eligibility = "eligible" if age >= 18 else "not eligible"
# print(eligibility)


# Ex: Write a program to get an information if a person 
# needs umbrella or not on  the basis of weather.

# weather = "rainy"

# info = "Take Umbrella" if weather == "rainy" else "Dont take Umbrella"
# print(info)


# Ex: Write a program to print a meaning of favorate primary color 

# fav_prim_color = input("What is your favourate primary color: ").lower()

# meaning = "Sacrifice" if fav_prim_color == "red" else "Peace" if fav_prim_color=="blue" else "Nature" if fav_prim_color=="green" else "invalid color"
# print(meaning)


#------------------------------------------------------------
# Bitwise Operators:
    # &  --> AND
    # |  --> OR
    # ^  --> XOR

print(54 & 67)
print(54|67)
print(54^67)

