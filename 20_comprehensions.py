# Comprehensions:
    # Single line expressions.
    # Very Concise and fast.
    # Comprehensions are used to generate collections with data.

# Lets write numbers in list manually
# Use loop (While / For)
# use list comprehension

    # What are the types of Comprehensions:
        # List Comprehension
        # Tuple Comprehension
        # Set Comprehension
        # Dictionary Comprehension

# List Comprehensions:

# Write a program to generate a list with table of 8

# table_of_8 = [8, 16, 24, 32, 40, 48, 56, 64, 72, 80]

# count = 1
# table_of_8 = []
# while count <= 10:
#     table_of_8.append(8*count)
#     count+=1
# print(table_of_8)


# table_of_8 = []
# for num in range(1, 11):
#     table_of_8.append(8*num)
# print(table_of_8)


# table_of_8 = [num*8 for num in range(1, 11)]
# print(table_of_8)

# ------------------------------------------
# Write a program to print all Capital letters from bellow string
# using list comprehension.

# str1 = "%8Qtu. Vsj@"

# cap_letters = [char for char in str1 if char.isalpha() and char.isupper()]
# print(cap_letters)


# Write a program to for a list of all those numbers which are
# divisible by 3, 4, 9 and 12 in between 100 and 200

# nums = [num for num in range(100, 200) if num % 3 == 0 and num % 4 == 0 and num % 9 == 0 and num % 12 == 0]
# print(nums)


# NOTE: It is good to use comprehension when the code is small
# Logic is simple.(Readibility of code wont be achieved if used comprehensions for complex problems)

# Tuple Comprehension:
    # Forms a generator

# Write a program which forms a tuple of all even numbers in between 
# 1 to 20

# tup1 = (num for num in range(1, 20) if num % 2 == 0)
# # print(tup1)   #<generator object <genexpr> at 0x00000250355AA4D0>

# for num in tup1:
#     print(num, end=" ")


# Set Comprehension:

# Write a program to get set of all those charecters
# which are non alphabetic from bellow string

# str2 = "7Fgl.  V12@#Cr"

# s1 = {char for char in str2 if not(char.isalpha())}
# print(s1)


# Dictionary Comprehension

# Create a dictionary of numbers from bellow list with values
# weather they are divisible by 5 or  not

l1 = [6, 9, 15, 0, 20, 3, 30, 55]

d1 = {num:("Divisible" if num % 5 == 0 else "Not Divisible") for num in l1}
print(d1)
