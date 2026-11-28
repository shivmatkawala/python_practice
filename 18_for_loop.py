# For Loop:

# Write a program to print "Hello World" 5 times using for loop

# for num in range(1, 6):   # 0, 1, 2, 3, 4
#     print("Hello World")

# Write a program to print table of 7

# for i in range(1, 11):
#     print(f"7 * {i} = {7*i}")


# Write a program to print all numbers from bellow string.
# str1 = 'G*1Op7&@J2'  # 172

# for i in range(0, len(str1)):
#     if str1[i].isdigit():
#         print(str1[i], end="--")

# Write a program to print all those numbers from bellow list
# which are negative and odd

# numbers = [12, -45, 90, 10, -34, -11, -9, 30, -66, -21]

# for num in numbers:
#     if num < 0 and num % 2 != 0:
#             print(num)
    
# Write a program to print the ascii codes of each charecter 
# from bellow tuple

# t1 = (3, "*", "?", "R", "!")

# for char in t1:
#     print(f"{char}  => {ord(str(char))}")


# Write a program to print table of 5 in reverse order

# for i in range(10, 0, -1):
#     print(5*i, end=" ")


# Write a program to print all those names which are
# containing more than 2 unique vowels (treat capital and small letters equal)
# from bellow list of names.

# names = [
#     "Bob", "Alan", "Pranjali", 
#     "DavidOff", "Christin", 
#     "Amanda", "Lucifer"
#     ]

# for name in names:
#     vowels = set()
#     for char in name:
#         if char.lower() in "aeiou":
#             vowels.add(char.lower())
#     if len(vowels) > 2:
#         print(name)
#     vowels.clear()


# Write a program to print those words in reverse 
# from bellow list which are containing more than
# 2 unique vowels else have the word as it is.

# names = [
#     "Bob", "Alan", "Pranjali", 
#     "DavidOff", "Christin", 
#     "Amanda", "Lucifer"
#     ]

# for name in names:
#     vowels = set()
#     for char in name:
#         if char.lower() in "aeoiu":
#             vowels.add(char.lower())
#     if len(vowels) > 2:
#         print(name[::-1])
#     else:
#         print(name)
#     vowels.clear()