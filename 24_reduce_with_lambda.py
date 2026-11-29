# Reduce:

    # reduce() repetedly applies a function to "pairs of items"
    # collapsing the iterable into a single value.

    # It lives in the functools module, so we dont install it.
    # just import it.

from functools import reduce

    # Syntax:
    # reduce(function, iterable)

# How it works:
# nums = [1, 2, 3, 4, 5]

# total = reduce(lambda num1, num2: num1+num2, nums)
# print(total)

# step1 :  num1 = 1, num2 = 2 => 3
# step2 :  num1 = 3, num2 = 3 => 6
# step3 :  num1 = 6, num2 = 4 => 10
# step4 :  num1 = 10, num2 = 5 => 15
# Result => 15

# Product of Numbers using reduce()
# nums  = [2, 8, 1, 4, 6, 3]
# product = reduce(lambda n1, n2: n1*n2, nums)
# print(product)


# Find the maximum number
# nums = [0, -12, 5, 3, -230, 45, 8, 1, -1, 45]
# maximum = reduce(lambda num1, num2: num1 if num1 > num2 else num2, nums)
# print(maximum)

# Find the minimum number
# nums = [0, -12, 5, 3, -230, 45, 8, 1, -1, 45]
# minimum = reduce(lambda n1, n2: n1 if n1 < n2 else n2, nums)
# print(f"{minimum} is the minimum among all.")


# nums = [1, 2, 3, 4, 5]
# sum_with_initial_100 = reduce(lambda n1, n2: n1+n2, nums, 100)
# print(sum_with_initial_100)


# Joining Strings using reduce
# words = ["python", "is", "fun"]
# joined_words = reduce(lambda s1, s2: s1+" "+s2, words)
# print(joined_words)

# Flatten a list of lists
arr1 = [[1, 2], [3, 4], [5, 6], [7, 8]]
# [1, 2, 3, 4, 5, 6, 7, 8]

flattened_arr1 = reduce(lambda a, b: a+b, arr1)
print(flattened_arr1)

# Find the string with highest numer of unique vowels
words = ["apple", "capital", "Traumetize", "Deadlist", "Amanoreail"]
that_one_string_with_high_unq_vowels = reduce(lambda s1, s2: s1 if len({char for char in s1 if char.lower() in "aeiou"})>len({char for char in s2 if char.lower() in "aeiou"}) else s2, words)
print(that_one_string_with_high_unq_vowels)
