# Default Argument Function:
    # The Argument provided for function also comes with default value
    # but it can be overwritten by other value on call of function.

# Write a function to greet a customer.

def greet(name="customer"):
    print(f"Hello {name}")

# greet()
# greet("Rahul")

# Write a function to perform an addition of two numbers

def addition(num1=0, num2=0):
    print(num1+num2)

# addition(3, 4)
# addition()  # TypeError: addition() missing 2 required positional arguments: 'num1' and 'num2'

# addition(17)
# addition(12, 89)

# Write a function which performs concatination of two strings

def concat_strings(str1="", str2=""):
    string = str1 +" "+str2
    return string

print(concat_strings("Hello", "World"))

print(concat_strings())
print(concat_strings("Daniel"))

