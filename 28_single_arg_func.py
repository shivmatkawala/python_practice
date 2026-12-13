# Single Argument Function:
    # A function which takes a single argument.

# Write a function to check wheather a number is even or odd

def check_num_even_or_odd(num:int):
    ans = "Even" if num % 2 == 0 else "Odd"
    return ans

# print(check_num_even_or_odd(8))
# print(check_num_even_or_odd(13))
# print(check_num_even_or_odd(0))

# Write a program to get the list of vowels from a string.

def get_list_of_vowels_from_word(word:str):
    vowels = list(filter(lambda char: char.lower() in "aeiou", word))
    return vowels

# print(get_list_of_vowels_from_word("Amazon"))
# print(get_list_of_vowels_from_word("Santacruse"))


# Write a function which will greet the person with its name.

def greet(name:str):
    print(f"Hello {name}")

# greet("Sara")
# greet("Sanjay")

