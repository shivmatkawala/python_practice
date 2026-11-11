# Conditional Statements:
    # if    ==> Always programs any but first condition must be started with "if"
    # elif  ==> Rest of the conditions will be defined using "elif"
    # else  ==> for default 

# write a program to to get the grades by analyzing marks
# of student.

# 0<=marks<40 ==> Fail, 
# 40<=marks<60 ==> Second class
# 60<=marks <80 ==> First class
# 80<=marks <100 ==> Merit

# marks = int(input("Enter marks: "))


# if 0<=marks<40:
#     print("Fail")
# elif 40<=marks<60:
#     print("second class")
# elif 60<=marks<80:
#     print("first class")
# elif 80<=marks<100:
#     print("merit")
# else:
#     print("invalid marks")


#---------------------------------------
# Write a program where indian user will enter his/ her age
# and gender. then you have to tell user that wether he/ she
# is eligible for marriage.

# -- male => 21
# -- female => 18  

# age = int(input("Enter your age: "))
# gender = input("Enter your gender[male/female]: ")

# if age >= 21 and gender.lower() == "male":
#     print("Eligible to get married.")
# elif age >= 18 and gender.lower() == "female":
#     print("Elible to get marriend.")
# else:
#     print("Not eligible to get married.")

#--------------------------------------------------

# Write a progrm to display the meaning of favourate primary
# color.

# fav_prim_color = input("Enter favourate primary color: ")

# if fav_prim_color.upper() == "RED":
#     print("Sacrifice")
# elif fav_prim_color.upper() == "BLUE":
#     print("Peace")
# elif fav_prim_color.upper() == "GREEN":
#     print("Nature")
# else:
#     print("Invalid Color")


#NOTE: Common Mistake to avoid==>

# fav_prim_color = input("Enter favourate primary color: ")

# if fav_prim_color.upper() == "RED":
#     print("Sacrifice")
# if fav_prim_color.upper() == "BLUE":
#     print("Peace")
# if fav_prim_color.upper() == "GREEN":
#     print("Nature")
# if fav_prim_color.upper() not in ("RED", "BLUE", "GREEN"):
#     print("Invalid Color")

#--------------------------------------------------

# Write a program where use enters a number in between 
# -10 to 10
# you should display what type of numbe is this.
    # +ve 
        # even
        # odd
    # -ve
        # even
        # odd

    # zero
        # even

number = int(input("Enter a number[-10 to 10]: "))

if number > 0 and number < 10:
    print("+ve Number")
    if number % 2 == 0:
        print("even")
    else:
        print("odd")

elif number < 0 and number >= -10:
    print("-ve Number")
    if number % 2 == 0:
        print("even")
    else:
        print("odd")
else:
    print("zero, neither +ve nor -ve")
    print("even")
