# Keyword Argument Functions:
    # A keyword argument is passed as "name=value".
    # Python matches by parameter name.
    # Position doesnt matter, oreder doesnt matter.

# Example:

def introduce(name, age, city):
    print(f"{name} is {age} years old and lives in {city}")

# introduce(age=34, name="Andrew Siamond", city="Melbourne")


# Mixing Positional and Keyword Arguments.

def order(item, quanity, price):
    print(f"{quanity} X {item} at ${price} each = ${quanity * price}")

# order(item="Pen", quanity=12, price=7)  # keyword
# order("notebook", 24, 45)  # positional

# NOTE: First provide all positional and at end provide keyword
# order("Mango", quanity=12, price=45)
# order(item="flower", 10, 3)  # SyntaxError: positional argument follows keyword argument


# Default values(keyword and positional)

def greet(name, greeting="Hello", punctuation="!"):
    print(f"{greeting}, {name}{punctuation}")

greet("Sam")
greet("Tina", greeting="Namaste")
greet("Ravi", punctuation=".", greeting="Hi")
