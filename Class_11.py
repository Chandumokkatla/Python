
# Nested Loops :
# A loop inside another loop is called a nested loop. 
# The inner loop will be executed one time for each iteration of the outer loop.


# Example 1 :

# for x in range(3) :
#     for y in range(2) :
#         for z in range(2) :
#             print(x, y, z)


# real life application : crossing data
  
# fruits = ['apple', 'banana', 'jack fruit']
# prices = [20, 4, 10]
# for price in prices :
#     for fruit in fruits :
#         print(f'{price} - {fruit}')


# heirarchy : example 

# years = [2025, 2026]
# months = ['jan', 'feb']
# days = range(1,29)
# for y in years :
#     for m in months :
#         for d in days :
#             print(f"report_{y}_{m}_{d}.csv")

# example 3
# SELECT count(*) FROM customers where id IS null ;

# tables = ['customers', 'products', 'orders', 'sales']
# columns = ['id', 'created_date']
# for t in tables :
#     for c in columns :
#         print(f"SELECT count(*) FROM {t} where {c} IS null")



# WHILE LOOP :
# It repeats the code over and over until the condition is true

# count = 1
# while count < 5 :
#     print(count)
#     count += 1


# answer = " "
# while answer != "yes":
#     answer = input ("Do you agree? (yes/no): ")
# print ("Thank you")


# attempts = 0
# while attempts < 3 :
#     answer = input("Do you agree? (yes/no):")
#     if answer == 'yes' :
#         print("Glad we are on the same page")
#         break
#     attempts += 1
# else :
#     print("3 strikes you are out")




# 1 Write a program to print a multiplication table for numbers 1 to 5 using nested for loops

# for x in range(1, 6)  :
#     for y in range(1, 11) :
#         print(f'{x} x {y} = {x*y}')


# Given two lists colors = ['red', 'green', 'blue'] and shapes = ['circle', 'square'], print all color-shape combinations

# list_colors =  ['red', 'green', 'blue']
# list_shapes =  ['circle', 'square']
# for ls in list_colors :
#     for lsh in list_shapes :
#         print(f'color shape combination = {ls} - {lsh}')


# Create a pattern using nested loops:
# *
# **
# ***
# ****

# pins = ['*','**', '***', '****']
# for pin in pins :
#     print(pin)



# 6

# while True :
#     num = int(input())
#     if num < 0 :
#         print('nega')
#         break
#     print(num)

# 7

# attempts = 0
# while attempts < 4:
#     ans = input()
#     if ans == 'pass' :
#         print('access granted')
#         break
#     attempts += 1
# else :
#     print('access denied')    



# 8 

# sum_total = 0
# number = 1

# while number <= 10:
#     sum_total += number
#     number += 1

# print(f"Sum of numbers from 1 to 10: {sum_total}") 
        







