# Combining map(), filter() and reduce()

# Problem:
# From a list of numbers, take the even ones, square them,
# and sum the result.

# To get Evens => filter()
# To square them up => map()
# To get the Sum of them => reduce()

from functools import reduce
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# evens = list(filter(lambda num: num%2 == 0, nums))
# squares = list(map(lambda num: num**2, evens))
# total = reduce(lambda n1, n2: n1+n2, squares)
# print(evens)
# print(squares)
# print(total)


# Real World Example:
# Total Salary of Employees in the IT department with 10% bonus

from functools import reduce

employees = [
    {"name": "A", "dept": "IT", "salary": 50000},
    {"name": "B", "dept": "HR", "salary": 40000},
    {"name": "C", "dept": "IT", "salary": 60000}
]

it_staff = filter(lambda emp: emp["dept"] == "IT", employees)
with_bonus = map(lambda emp: emp["salary"]*1.10, it_staff) 
total = reduce(lambda a, b: a+b, with_bonus)
print(f"Total Salary of IT Employees with 10% of Bonus is {total}")
