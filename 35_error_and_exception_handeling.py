# Error & Exception Handeling:

    # Errors:
        # Syntax Errors are detectedbefore the program runs,
        # and the code cant execute until they are fixed.

    # Exceptions:
        # Exceptions are Error's raised while the program runs.
        # If they are not handled, the program crashes with 
        # traceback.

# NOTE: Syntax Error (Caught at Parse Time)
# print("Hello)  # SyntaxError: unterminated string literal (detected at line 13)

# NOTE: Exception (Caught at runtime)
# print(10 / 0)

    # Exceptions can be of:
            # Built In:
                # ZeroDivisionError: Division by Zero
                # ValueError: Right Type, Value is Wrong (int('abc'))
                # TypeError: Wrong type ("2" + 2)
                # IndexError: List index out of range
                # KeyError: Missing Dictionary Key
                # AttributeError: Object has no such attribute
                # FileNotFoundError: File doesnt exist
                # ImportError/ ModuleNotFoundError: import fails
                # NameError: variable is not defined
                # PermissionError: Insifficient permissions
                # StopIteration: Iterator is exhausted
                # RecursionError: Max recursion depth exceeds.

            # User-defined


# Examples:

# ---------- Not Excption Handeling
# numerator = eval(input("Enter a numerator: "))
# denominator = eval(input("Enter a denominator: "))

# division = numerator / denominator
# print(f"Division of {numerator}/{denominator} is {division}")


#------ Basic try/ except

# try:
#     numerator = eval(input("Enter a numerator: "))
#     denominator = eval(input("Enter a denominator: "))
#     division = numerator / denominator
#     print(f"Division of {numerator}/{denominator} is {division:.2f}")

# except ZeroDivisionError:
#     print("You cant divide by zero.")
# except NameError:
#     print("Only Numeric values accepted.")
# except SyntaxError:
#     print("Thats not a valid number.")


#------- Catching Multiple Exceptions Together

# try:
#     numerator = eval(input("Enter a numerator: "))
#     denominator = eval(input("Enter a denominator: "))
#     division = numerator / denominator
#     print(f"Division of {numerator}/{denominator} is {division:.2f}")

# except (ValueError, ZeroDivisionError, SyntaxError, NameError):
#     print("Something went wrong..!")


#--------- Accessing the Exception Object (as e)

# try:
#     numerator = eval(input("Enter a numerator: "))
#     denominator = eval(input("Enter a denominator: "))
#     division = numerator / denominator
#     print(f"Division of {numerator}/{denominator} is {division:.2f}")

# except ZeroDivisionError as e:
#     print("Type:", type(e).__name__)
#     print("Message", e)

# ------ Accessing Multiple Excption objects (as e)
# try:
#     numerator = eval(input("Enter a numerator: "))
#     denominator = eval(input("Enter a denominator: "))
#     division = numerator / denominator
#     print(f"Division of {numerator}/{denominator} is {division:.2f}")

# except (ValueError, ZeroDivisionError, SyntaxError, NameError) as e:
#     print("Type:", type(e).__name__)
#     print("Message:", e)


#------- The Full Structure: try/ except/ else/ finally

# try:
#     numerator = eval(input("Enter a numerator: "))
#     denominator = eval(input("Enter a denominator: "))
#     division = numerator / denominator
# except (SyntaxError, ZeroDivisionError, NameError) as e:
#         print("Type:", type(e).__name__)
#         print("Message:", e)
# else:
#     print(f"Division of {numerator}/{denominator} is {division:.2f}")
# finally:
#      print("Program executed successfully.")

# NOTE: else holds code that should run only on success.
# Keeping it out of try avoids accidentally catching unrelated
# Exceptions.

# NOTE: finally is for cleanup such as closing files
# and connections or releasing locks. It runs even if there is
# a return or an uncaught exception.

