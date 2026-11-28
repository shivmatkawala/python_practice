# while loop:

    # Iterable => string, list, tuple, set, dictionary, range
            #  => bytes, bytearray, frozenset

    # counter => manages the history of iteration (using number)

#--------------------------------------------------------------------

# Write  a program to print "Hello World" 5 times.

# counter = 0

# while counter < 5:  # if counter value is less than 0 then True else False.
#     print("Hello World")    # Infinite Loop
#     counter+=1  


#----------------------------------------------------------------

# Write a program to print 1 to 10 numbers
# 1 2 3 4 5 6 7 8 9 10

# counter = 1

# while counter < 11:
#     print(counter)
#     counter+=1

#----------------------------------------------------------------

# Write a program to print table of 7 using while loop

# counter = 7

# while counter < 71:
#     print(counter)
#     counter+=7


# counter = 1

# while counter <= 10:
#     print(f"7 * {counter} = {counter*7}")
#     counter+=1


#---------------------------------------------------------------

# Write a program to print even numbers from bellow list
# numbers = [23, 12, 77, 90, 33, 55, 67, 88]
# 12, 90, 88

# index = 0
# while index < len(numbers):
#     if numbers[index] % 2 == 0:
#         print(numbers[index], end=" ")
#     index+=1
#--------------------------------------------------------------

# Write a program to print the vowels from bellow string.

str1 = "GHILKEa"

index = 0
while index < len(str1):
    if str1[index].upper() in "AEIOU":
        print(str1[index], end=" ")
    index+=1
