
# String :

# Types        Math      Transformation     Cleaning       search           validation
# type ()      len()      replace()          lstrip()      startswith()     isalpha()    
# str ()       count()    'h'+'i'            rstrip()      endswith()       isnumeric()   
                        # f {}               strip()       find()           
#                         split()            lower()       'a'in'cat'
#                         'ha'* 2            upper()               
#                         Extraction :
#                         'cat' [0]                
#                         'cat'[1:3]


# Type() : It is a built-in function that returns the type of a variable or value. It can be used to check the data type of a variable or value, such as int, float, str, list, etc.

# name = 'Chandu'
# print(type(name))
# print(name)


# str () : A sequence of characters enclosed in single quotes (' '), double quotes (" "), or triple quotes (''' ''' or """ """). 

age = 23
# print(type(age))
# print('My age is :'+ age)          # it is not possible to concatenate a string and an integer, it will give an error
# print('My age is :' + str(age))
# print(type(age))
# age = age + 2
# print(age)
# age = str(age)         # it is not possible to add 2 to a string value, it will give an error
# age = age + 2
# print(age)


# len() : It is also a built-in function that returns the number of characters in a string, including spaces and special characters. 

# password = "Chan2du@123 "
# a = len(password)
# print(a)

# if a < 8 :
    # print('It is not valid')


# count() :      # It is a built-in method that counts the number of occurrences of a specified substring in a string and returns the count as an integer.

# summary = """
# hi  babe so boring.
# python is very easy to learn like someone said on earlier.
# python is a one of the programming language. """
# print(summary.count('is'))     


# Replace() : It is a built-in method that replaces all occurrences of a specified substring with another substring in a string.

# number = '1234-567-890'
# price = '1234,56'
# print(number.replace('-',''))
# print(price.replace(',', '-'))




# price = '$1,299.99-00'
# print(price.replace('$', '').replace(',','').replace('.','').replace('-','.'))



# challenge : Clean the phone number and make it in the format of 00491761234567

# ccc = '+49 (176) 123-4567'
# print(ccc.replace('+','00').replace('(','').replace(')','').replace(' ','').replace('-',''))


# Join = (+) : It is a string operator that concatenates two or more strings together to create a new string.


# a = 'Chandu'
# b = 'Mokkatla'.upper()
# c = a + b
# c = a + ' ' + b
# print(c)

# r = 10
# s = 20 
# # f = r + s
# r = str(r)
# s = str(s)
# f = r + " " + s
# f = r + "\n" + s
# f = r + " \t" + s
# print(f)

# f string : 
# modern, super-easy way to format and build strings
# "f" stands for "formatted"
# let you easily put variables and expressions directly inside string value

# name = 'labbe'
# age = 23
# is_student_in_college = False
# print(f"My name is {name} and Iam {age} old and Iam not a student in SDTN {is_student_in_college} .")
# print("My name is " + name + " Iam "  +  str(age)+ " old Iam not a student " + str(is_student_in_college) + " .")
# print(f"a + b = {2 + 3}")


# split () : It is a built-in method that splits a string into a list of substrings .
# output: list of strings
# breaks a string into smaller

# stamp = '2026-06-29'
# a = stamp.split('-')
# print(a)

# csv_file = 'baby,boy,34,m-usa'
# print(csv_file.split(','))


# 'string' * number : It is a string operator that repeats a string a specified no. of times.
# repeats the string multiple times

# c = 'ha'
# print(c * 10)
# print('=' * 10)   

# indexing and slicing :

# indexing : is a way to access individual characters in a string using their position (index). 
# 'string'[ index ]
# Indexing: extracts one character by position 

text = 'Chandu'
# print(text[4])
# print(text[-1])


# 'string'[start: end: step]
# Slicing: extracts a part of the string 


date = '2020-05-19'
# print(date[0:4])
# print(date[:4])
# print(date[5:7])
# print(date[0:7:2])
# print(date[1:])
# print(date[0:9:1])


# WHITE SPACES 

# rstrip () : 
# removes spaces from the right side of a string
# lstrip () :
# removes spaces from the left side of a string
# strip() :
# removes space from both ends


# text = ' Engineering'
# a = text.lstrip()
# print(a)
# print(text)

# b = 'Fcuking  '
# c = b.rstrip()
# print(b)
# print(c)

# text = ' boss  '
# a = text.strip()
# print(text)
# print(a)

# text = 'Data Analyst'            # it does not remove space from the mmiddle
# print(text.strip())

# tech = '###It sol#####'            # it removes any characters you want from the start and end .
# print(tech.strip('#'))

 
# text = '  Thiruvananthapuram '        # without looking the text we decide using len()
# print(len(text))
# print(len(text.strip()))
# print(len(text) - len(text.strip()))
# print(len(text) == len(text.strip()))


# upper ()
# lower ()

language = 'Python pROGRAMMING'
# print(language.upper())
# print(language.lower())

# search = 'Email '.lower().strip()
# data = ' email'.lower().strip()
# print(search == data)


# Advanced challenge : Turn the messy string into a single clean summary with name, role, and age
# "968-Maria, (Data Engineer );;  27y  "

# a = "968-Maria, ( D@t@ Engineer  );; 27y  "
# b = a.strip("968-").rstrip()
# b = b.replace("@","a").replace(";","").replace("(","").replace(")","").replace(",","")
# print(f"Name : {b[:5]}, Role : {b[7:20]}, Age : {b[-3:-1]}")


 
# SEARCH
# startswith ()
# endswith ()


phone = '+91-70957-280'
# print(phone.startswith('+97'))
# print(phone.endswith('980'))
# print(phone.find('5'))

# find ()
# find() is great when combined with other methods to add dynamics

# phone1 = "+48-176-12345"
# phone2 = "48-654-16548"
# phone3 = "0048-654-16548"
# print(phone1[phone1.find("-")+2 :])
# print(phone2[phone2.find("-") +3 :])
# print(phone3[phone3.find('-')+5: ])


#  In 
# 'substring' in' string' Operator
# output: bool
# checks if a word exists in the string

email = 'missyoudarling@gmail.com'
# print('@' in email)
# print('yu' in email)


# VALIDATION 
# isalpha ()
# str method output: boolean
# checks if the string has only letters

# text = 'Fuckyou'
a = 'bye6'
# print(a.isalpha())
# print(a.isalnum())

# isnumeric ()
# str method output: boolean
# checks if the string has only numbers

num = '234567890'
num1 = '6.777'
# print(num.isnumeric())
# print(num1.isnumeric())