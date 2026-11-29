# Filter:
# filter() keeps only the items for which the function returns
# True

# Syntax:
    # filter(funtion: iterable)
# Output size <= Input Size (Items are selected, not changed)

# Write a program using filter() to get the only even numbers 
# from bellow list of numbers.

# nums = [1, 2, 3, 4, 5, 6, 7, 8]
# evens = list(filter(lambda x: x%2==0, nums))
# print(evens)


# Filter numbers which are greater than 10
# nums = [12, 8, 4, 19, 3, 10, 33, 50, 5]
# nums_greater_than_10 = list(filter(lambda num: num>10, nums))
# print(nums_greater_than_10)

# Filter Words longer than 4 letters using filter function
# words = ["cat", "elephant", "dog", "giraffe", "ant"]
# words_greater_than_4_letters = list(filter(lambda word: len(word) > 4, words))
# print(words_greater_than_4_letters)

# Students who passed (marks >= 40) using filter()

# students = [
#     {"name": "Ravi", "marks":85},
#     {"name": "Anil", "marks": 30},
#     {"name": "Sita", "marks": 92}
# ]

# passed = list(filter(lambda student: student["marks"]>= 40, students))
# print(passed)


# Remove Empty Strings using filter()
# data = ["hello", "", "world", "", "python"]
# data_with_content = list(filter(lambda s: s!="", data))
# print(data_with_content)

# Write a program to filter those customers which are male
# and spent more than 5000 rs.

# customers_data = [
#     {"username": "jason miller", "email": "json@gmail.com", "gender": "Male", "expenditure": 4200},
#     {"username": "Rashmi Shah", "email": "rashmi@outlook.com", "gender": "Female", "expenditure":7000},
#     {"username": "Kiran rao", "email": "kiran@gmail.com", "gender": "Female", "expenditure":3400},
#     {"username": "Sachil Lodha", "email": "sachin143@gmail.com", "gender": "Male", "expenditure":8900},
#     {"username": "David Clark", "email": "david111@outlook.com", "gender": "Male", "expenditure":5500},
#     {"username": "Sandra Gupta", "email": "sandra@gmail.com", "gender": "Female", "expenditure":6600},
# ]

# male_customers_who_spent_more_than_5000 = list(filter(lambda customer: customer["gender"] == "Male" and customer["expenditure"]>5000, customers_data))
# print(male_customers_who_spent_more_than_5000)
# print(f"Total {len(male_customers_who_spent_more_than_5000)} customers.")
