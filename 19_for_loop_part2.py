# Write a  program to check entered number is Palindrome
# or not using for loop

# 12321 => 12321
# BOB => BOB
# MADAM => MADAM

# num = input("Enter your number: ")
# rev_num = ""
# for indx in range(-1, -len(num)-1, -1):
#     rev_num+=num[indx]
# if num == rev_num:
#     print(f"{num} is Palindrome")
# else:
#     print(f"{num} is not a Palindrome")


#--------------------------------------
# num = 5

# for i in range(1, num+1):
#     for j in range(1, i+1):    # 1+1 = 2
#         print(j, end="")
#     print()


# num = 5

# for i in range(num, 0, -1):
#     for j in range(1, i+1):
#         print(j, end="")
#     print()


num = 5

for i in range(1, num+1):
    content = ""
    for j in range(1, i+1):
        content = str(j) + content
    print(content.rjust(5))