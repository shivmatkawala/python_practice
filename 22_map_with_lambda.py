# Map:
    # map() applies a function to every item of an iterable
    # and returns a new iterator with the results.

    # Syntax:
    # map(function, iterable)
    # Output size = Input Size (Each Element is Transformed)

# Example:
# Write a program using map() to square every number of collection
# nums = [2, 3, 4, 5, 6, 7, 8]

# squares = list(map(lambda num: num**2, nums))
# print(squares)

# Write a program using map() to get the double of each number
# from collection
# nums = [2, 3, 4, 5, 6, 7, 8]

# doubles = list(map(lambda num: num+num, nums))
# print(doubles)


# Write a program which is displayin the collection of ascii 
# codes of bellow strings charecters

# str1 = "ALIBABA"

# ascii_of_chars = list(map(lambda char: ord(char), str1))
# print(ascii_of_chars)

# Write a program to convert strings to uppercase using map()

# names = ["alice", "bob", "marley"]

# upper_names = list(map(lambda name: name.upper(), names))
# print(upper_names)


# Write a program to convert temperatures from celsius to farenhite
# celsius_temps = [0, 20, 37, 100]
# farenhite_temps = list(map(lambda temp: (temp* 9/5)+32, celsius_temps))
# print(farenhite_temps)


# a = [1, 2, 3]
# b = [10, 20, 30]

# axis0_addition = list(map(lambda x, y: x+y, a, b))
# print(axis0_addition)


# Write a program to extract names from a list of dictionaries

students = [
    {"name": "Ravi", "marks": 85},
    {"name": "Sara", "marks": 92}
]



extract_field = list(map(lambda record: record["name"], students))
print(extract_field)
 