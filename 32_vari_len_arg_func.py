# Variable Length Argument Function:

    # *args collects any number of extra positional arguments into 
    # a tuple. The name args is only a convention; the * is what matters

# Example

def add_all(*args):
    return sum(args)

# print(add_all(2, 3, 4, 5, 6, 7, 8, 9, 10))
# print(add_all(123, 345))
# print(add_all(120))

def show(*args):
    print(args, type(args), len(args))

# show(1, "A", "M", True, 123)


# Regular parameters plus *args
# NOTE: Regular parameters are filled first; 
# the rest go into *args

def team(leader, *members):
    print(f"Leader: {leader}")
    for m in members:
        print(" - member:", m)

team("Asha", "Ravi", "Sam", "Priya", "Sara")

# Unpacking a list or tuple inot a call with *

def multiply(a, b, c):
    return(a*b*c)

values = [2, 3, 4]
# print(multiply(*values))

# Find biggest

def biggest(first, *rest):
    result = first
    for x in rest:
        if x > result:
            result = x
    return result

# print(biggest(3, 9, 2, 7, 5))


# String Joining:

def join_words(*words, sep=" "):
    return sep.join(words)

print(join_words("Python", "is", "fun"))
print(join_words('a', 'b', 'c', 'd', 'e', 'f', sep="-"))
