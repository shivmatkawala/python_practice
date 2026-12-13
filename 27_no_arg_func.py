# No Argument Function:
    # A function doesnt take any argument.
    # If The Data required to perform operation to this 
    # function it must be hardcoded into a function.

# Write a function to get the cube of 17.

def cube_of_17():
    print(17 ** 3)

# cube_of_17()

# Write a function to form a sentence using bellow list
# of words

words = ["Python", "is", "Awesome"]

def form_sentence_of_words():
    sentence = " ".join(words)
    return sentence

# print(form_sentence_of_words())

# NOTE: Write the same program using while loop, for loop, reduce

# Write a program to get the biggest string among all bellow
# from a list of strings

strings = ["My name is Amanda", "Black panther is from wakanda", "Daniel Craig is the best 007", "Thanks giving is in december"]

def biggest_string():
    from functools import reduce
    biggest = reduce(lambda s1, s2: s1 if len(s1) > len(s2) else s2, strings)
    print(f"'''{biggest}''' is the biggest string with {len(biggest)} letters.")

# biggest_string()

