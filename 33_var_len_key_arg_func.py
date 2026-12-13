# Variable length Keyword Argument Function:
    # **kwargs collects any number of extra keyword arguments
    # into a dictionary, where keys are the argument names
    # and values are what was passed

# Example:

def show(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# show(name="Ravi", age=25, city="Hyderabad")

def inspect(**kwargs):
    print(kwargs, type(kwargs))


# inspect(a=1, b=2, c=3, d=4)


# Combining regular, default and **kwargs

def build_profile(name, role="student", **extras):
    profile = {"name": name, "role":role}
    profile.update(extras)
    return profile

bp1=build_profile("Ajith Kumar", role="Teacher", city="Karimnagar", skills="python")
# print(bp1)

# Unpacking a dictionary into a call with **

def book_ticket(name, seat, destination):
    print(f"{name} booked seat {seat} to {destination}")

book_ticket("Raj moulli", "12A", destination="Jagityal")

details = {"name":"Kiran Bedi", "seat":"5C", "destination":"Ongol"}
book_ticket(**details)
