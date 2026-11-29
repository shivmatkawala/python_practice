# Lambda:
    # A Lambda is a small, anonymous (nameless) function
    # written in a single line.

    # Syntax:
    # lambda arguments: expression

    # It can take any number of arguments but has only one expression.
    # The result of the expression is returned automatically (no return keyword)

# Example:

# Write a lambda function to get a square of a number provided as 
# an argument.

# square = lambda num: num**2
# print(square(5))
# print(square(7))

# Write a lambda function to add two numbers.

# add = lambda num1, num2: num1+num2
# print(add(6, 9))
# print(add(123, 897))

# Write a lambda function to get the maximum number from provided numbers

# maximum = lambda *nums: max(nums)
# print(maximum(4, 1, 9, 12, 34, 2, 8, 45, 7, 11))

# minimum = lambda *nums: min(nums)
# print(minimum(12, 23, 34, 43, 32, 21, 1, 45, -12, 0, 45, 7))

# average = lambda *nums: sum(nums)/len(nums)
# print(average(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))


# write a lambda function to reverse a number
# 8456 => 6548

# reverse_num = lambda num: str(num)[::-1]
# print(reverse_num(8456))
# print(reverse_num("ATLEE"))


# Write a lambda function to know weather number is even or odd
# 7 ==> Odd
# 4 ==> Even

# check_even_or_odd = lambda num: "Even" if num%2==0 else "Odd"
# print(check_even_or_odd(5))
# print(check_even_or_odd(12))

# Write a lambda function to get the binary of any ascii charecter

# A, &, 9, q
# Convert char to ascii Code 
# convert ascii code to binary

# get_bin_of_char = lambda char: bin(ord(str(char)))
# print(get_bin_of_char("&"))
# print(get_bin_of_char(1))
# print(get_bin_of_char("R"))
# print(get_bin_of_char("q"))

