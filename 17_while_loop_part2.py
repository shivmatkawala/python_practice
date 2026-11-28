# while loop part2:

# Write a program to print fibonacci series upto user defined
# number of numbers.

# num_of_nums = int(input("How many fibonacci series numbers do you want: "))
# num1 = 0
# num2 = 1
# print(num1)
# print(num2)

# count = 2

# while count < num_of_nums:
#     new_num = num1 + num2
#     print(new_num)
#     num1, num2 = num2, new_num
#     count+=1

#------------------------------------------------
# Write a program to get all prime numbers in between 
# 100 to 500
# primes = []
# no_primes = []
# num = 100
# while num < 201:
#     divisior = 2
#     flag = False

#     while divisior < (num//2)+1:
#         if num % divisior == 0:
#             flag = False
#             break
#         else:
#             flag = True
#         divisior+=1

#     if flag:
#         # print(f"Prime Number: {num}")
#         primes.append(num)
#     else:
#         # print(f"No Prime Number: {num}")
#         no_primes.append(num)
#     num+=1

# print(f"Primes: {primes}")
# print(f"No Primes: {no_primes}")


#--------------------------------------------------------------
# Write a program to print Armstrong numbers 
# in between 100 to 10000


# num = 100
# while num <= 10000:
#     str_num = str(num)
#     total = 0
#     power = len(str_num)
#     indx = 0
#     while indx < power:
#         total += int(str_num[indx]) ** power
#         indx +=1
#     if total == num:
#         print(num)
#     num+=1


