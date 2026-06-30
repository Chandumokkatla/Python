
# Number-1 :
# Create a Python script that prints a multi-line learning path 
# using a triple-quoted string and escape sequences, 
# then add a module-level docstring explaining what the script does.

# textbook_summary = """My name is chandu.
# I'm from Ap and I currently staying in Hyd.
# I'm here to learn something new that helps me in my future."""
# print(textbook_summary)


# Number-2
# Write a program that prints a file path like C:\Users\Chandu\Documents 
# correctly using escape sequences, and then print the same path using a raw string.

# file_path = ('C:\\Users\\Chandu\\Documents')
# # raw_path = r'C:\Users\Chandu\Documents'
# print(f'File path : {file_path}')


# Number-3
# Define variables for name, age, and email.
#  Print a sentence using both string concatenation and an f-string.

# Name = 'Chandu'
# Age = 23
# Email = 'chandu@gmail.com'
# print("Name :",Name + ' ' + '|' + ' ' + "Age :",str(Age) + ' ' + '|' + ' ' + "Email :",Email)
# print(f'Name : {Name} | Age : {Age} | Email : {Email}')


# Number-4
# Build an interactive program that asks the user for their name and age, then prints:
# Hello <name>, you are <age> years old.
# If age is numeric, also print the age next year.

# name = input('Enter your name :')
# age = int(input('Enter your Age :'))
# print(f'Hello {name}, you are {age} years old')
# print('next year :', age+1)


# Number-5
# Create variables for an integer, float, string, and boolean.
# Print each value and its type. Then convert the integer 
# to a string and print the combined result.

text = 'Chandu'
num = 23
num2 = 23.6
is_Chandu_a_good_boy = True
# print(text)
# print(type(text))
# print(num)
# print(type(num))
# print(num2)
# print(type(num2))
# print(is_Chandu_a_good_boy)
# print(type(is_Chandu_a_good_boy))
# # type casting int to string
# a = str(num)
# print(f"str = {a} , num = {num} ")

# for v in (text, num, num2, is_Chandu_a_good_boy) :
#     print(v, type(v))


# Number-6 :
# Given a messy string like "+49 (176) 123-4567", clean it into 00491761234567 using string methods.
# Also create a second challenge: 
# split a CSV string like "apple,banana,orange" into a list and print each fruit on a new line

# messy = "+49 (176) 123-4567"
# a = messy.replace('+', '00').replace('(','').replace(')','').replace('-','').replace(' ','')
# print("messy : ", a)

# csv = "apple,banana,orange"
# fruits = csv.split(',')
# for fruit in fruits :
#     print(fruit)


# Number-7 :
# generates a random integer from 1 to 100,
# checks if it is even or odd,
# prints the result
# Bonus: print the square root of that number using math.sqrt()

# import random
# import math
# a = random.randint(1, 100)
# print(a)
# result = "Even" if a % 2 == 0 else "odd" 
# print(result)
# print(math.sqrt(a))


# Number-8
# Validate a user record with:
# name not empty,
# email contains @ and ends with .com,
# age is at least 18,
# role is either "admin" or "moderator".
# Print Valid only if all conditions pass.

# user_name = ' '
# email = 'baby@gmail.com'
# age = 19
# role = ''
# user_name = user_name.strip()
# if user_name == '' :
#     print('name not empty')
# elif not ('@' in email and email.endswith('.com')) :
#     print('email contains @ and ends with .com')  
# elif age < 18 :
#     print('age is at least 18')
# elif role not in ('admin', 'moderator'):    
#     print('role is either "admin" or "moderator"')
# else :
#     print('Print Valid only if all conditions pass')



# Number-9 
# Build an email/password validator:
# email must contain exactly one @, end with .com, and not start/end with special chars
# password must be at least 8 characters, contain uppercase and lowercase, and not equal the email
# print a specific failure message for each rule


# email = 'baby@gmail.com'
# password = 'Chandu@18'
# if email.count('@') != 1  :
#      print('Ashok')
# elif not email.endswith('.com') :
#      print('power')     
# elif not (email[0].isalnum() and email[-1].isalnum()) :
#      print('good') 
# elif len(password) < 8 :
#      print('Age')   
# elif not (any(c.isupper() for c in password) and
#           any(c.islower() for c in password)):   
#      print('literally')   
# elif password == email :
#      print('finally')    
# else :
#      print('try again')    


# Number-10
# Use a loop to:
# print the 7 times table from 1 to 10,
# then process a list of filenames and skip any that are not .csv,
# finally detect duplicates in the list and print the first duplicate found


# for i in range(1, 11) :
#     a = (f"7 x {i} = {7 * i} ")
#     print(a)
# files = ['Chandu.csv', 'ravi.csv', 'muni.csv', 'ashok.txt', 'damu.csv']  
# for file in files :
#     if file.endswith('.csv') :
# #         print(file)
#         continue
# print('finally detect duplicates in the list and print the first duplicate found')    



# # Print 7 times table
# for i in range(1, 11):
#     print(f"7 x {i} = {7 * i}")

# # Process filenames and skip non-csv files
files = ['Chandu.csv', 'ravi.csv', 'muni.csv', 'ashok.txt', 'ravi.csv', 'damu.csv']

# for file in files:
#     if not file.endswith('.csv'):
#         continue
#     print(file)

# Detect first duplicate
seen = set()

# for file in files:
#     if file in seen:
#         print("First duplicate found:", file)
#         break
#     seen.add(file)



   





    
 

