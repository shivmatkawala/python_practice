# Dictionary:
    # A collection of "Key-value pairs" is a dictionary.

    # What type of datatype is Dictionary:
        # Dictionary is a collection.
        # Dictionary is mutable
        # Dictionary is heterogeneous.
        # Dictionary is unordered
        # Dictionary can be Indexed using its keys.
        # In Dictionary keys must be unique.
        # Dictionary is initialized using {}, dict()

#------ Dictionary Initialization:

# dict1 = {}
# print(dict1, type(dict1))

# dict2 = {"fruit": "Apple", "furniture": "Chair", "Stationary":"Notebook", "Electronics": "Mobile"}
# print(dict2, type(dict2))

# dict3 = {
#     1: 4,
#     "A": 65,
#     2.2:4.4,
#     'isMale': True,
#     'marks': [12, 23, 34, 45],
#     'weights': (78, 56, 66, 76, 70),
#     'names': {'vijay', 'andrew', 'karan'},
#     'info': {
#         'firstname': 'David',
#         'lastname': 'Clark',
#         'age':34
#     }
# }

# print(dict3, type(dict3))

# What if there are two lists, 
# one is for keys and another for values
# Form a dictionary using those two lists:

students = ["Anand", 'Jaya', 'Krishna', 'Govind']
# marks = [89, 56, 99, 100]

# students_marks = dict(zip(students, marks))
# print(students_marks, type(students_marks))


# What if all the students from class Passed,
# and want to create a dictionary where we have
# list of students, and common value "Pass"

# student_results = dict.fromkeys(students, "pass")
# print(student_results, type(student_results))


# dict4 = dict(empID="EMP1001", firstName="Kiran", lastName="Jadhav")
# print(dict4, type(dict4))

#---------------------------------------------
# Accessing Values using Keys as Indices:

dict5 = {
    "fruits":["Apple", "Banana", "Grapes"],
    "marks": (23, 34, 45, 56),
    "position": "Senior Manager",
    "my_info": {
        "name": "Ajay Jadeja",
        "age": 43,
        "school": "St Merry"
    }
}

# print(dict5["position"])
# print(dict5["my_info"])
# print(dict5["fruits"])

# print(dict5["fruits"][1][0])
# print(dict5["my_info"]["name"][0:4:1][-1])

#----------------------------------------------------
# Built-In Methods of Dictionary:
    # .get()
# print(dict5.get("fruit"))
# print(dict5["fruit"])  #KeyError: 'fruit'

    # .copy()
dict6 = dict5.copy()
# print(dict5)
# print(dict6)

# print(id(dict5))
# print(id(dict6))

    # .keys()
# print(list(dict6.keys()))  #dict_keys(['fruits', 'marks', 'position', 'my_info'])
#['fruits', 'marks', 'position', 'my_info']

    # .values()
# print(list(dict6.values()))

    # .items()
# print(dict6.items())

    # .pop()
# dict6.pop("position")
# print(dict6)

    # .popitem()
# dict6.popitem()
# print(dict6)

    # .clear()
# dict6.clear()
# print(dict6)

    # .update()
# dict5.update({"singer": "Alan Walker", "Dancer": "Michael Jackson", 1:True})
# print(dict5)

    # .setdefault()

# dict5.setdefault("Alan", 0)
# print(dict5)

