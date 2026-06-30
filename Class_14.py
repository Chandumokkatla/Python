
# Functions :  
# A small, reusable block of code that does one specific job
# Note :
# Only defining a function does not execute it, we have to call it!

# def baby () :
#     print('Hello and Hii baby')
# print('Bye')
# baby ()
  

# Parameters : Names used in function definition that describe what data the function expects .  

# Arguments : Actual values passed in a function call that are assigned to parameters

# def clean_name(name) :
#     print(name.strip().lower())

# clean_name(' Maria  ')   
# clean_name('CHandu ') 
# clean_name('')

# Global variable : Created outside the function Can be accessed Anywhere
# Local variable : Created Inside the function Can be accessed Only Inside the function

# def clean_name (name) :
#     cleaned = name.strip().lower()
#     print('Raw :', name)
#     print('Cleaned :', cleaned)

# clean_name(' MariA ')


# def add_values(num1, num2) :
#     result = num1 + num2
#     print(num1, 'and' ,num2)
#     print('Addition of two_values :', result)
    
# add_values(1, 5)


# case_rule = "n/a"  # global variable

# def clean_name(name): # Parameter
#     cleaned = name.strip() # local variable
#     if case_rule == 'lower':
#         cleaned = cleaned.lower ()
#     print("Cleaned:", cleaned)

# clean_name (" MariA ")
# print('The Rule is :', case_rule)



# def clean_name(first_name, last_name):
#     first = first_name.strip().lower()
#     last = last_name.strip().lower()
#     full_name = first + ' ' + last
#     print(full_name) 

# clean_name('MariA ', ' JoHN ')


# Positional Arguments :
# Values pass to the function based on their Order
# Keyword Arguments :
# Values pass to the function based on their Names


# def name(first, last, country, pincode) :
#     a = first.strip().lower()
#     b = last.strip().lower()
#     x = a + ' ' + b
#     print(x, 'pincode of ', pincode ,'from' , country )

# name(first = ' lAbbe ',last = 'Boy ',pincode = 516101, country= 'India' )


# def name(first, last, country, pincode= 516101) :
#     a = first.strip().lower()
#     b = last.strip().lower()
#     x = a + ' ' + b
#     print(x, 'pincode of ', pincode ,'from' , country )

# # name('Chandu ', ' Smart ','India')        # default
# name(first = ' lAbbe ',last = 'Boy ',pincode = 516101, country= 'India' )


# def num(a, b = 5) :
#     print(a - b)
#     print(a + b)
#     print(a * b)

# num(10)


# *args : When you pass similar values
# **kwargs : When you pass different tyoe of values
# allow functions to accept a unknown number of arguments


# def total(*args) :
#     print(type(args))
#     print("sum =",sum(args))

# total(1, 2)  
# total(2, 4, 6)  
# total(9, 8, 7, 6, 1)


# def user_details(**kwargs) :
#     print(type(kwargs))
#     print(kwargs)

# user_details(name = 'Labbe',
#                 Age = 23,
#                 Number = 7095794289,
#                 Email = 'Chandu2@gmail.com')    
# user_details(name = 'Chandu')                



# return
# If a function has no return statement, Python returns None


# def a(name) :
#     b = name.strip().lower()
#     return b                        # None

# x = a(' Chandu ')  
# print(x)  



# def a(name) :
#     if not name :
#         return None
#     else :
#         b = name.strip().lower()
#         return b                       

# x = a('')  
# print(x)


# def a(name) :
#     lo = name.strip().lower()
#     up = name.strip().upper()
#     return lo, up

# # l= a(' Master ')
# # print(type(l))
# # print(l)

# # l, p = a('master ')
# # print(l)
# # print(p)



# Action Function : Designed to perform an operation in the system instead of returning values.

# Task : Stores application log messages in a file whenever an event occurs

# def write_log(message) :
#     with open(r"C:\Main\Python\app.log", "a") :
#         file.write(message + "\n")

# write_log("I'M in the middle")


# Transformation Function : Raw data goes in gets transformed and returns processed data


# Task : Cleans email addresses and splits them into structured data(username and domain)


# def mail(email) :
#     clean = email.strip().lower()
#     username, domain = email.split('@')
#     return {'A':username, 'B':domain}

# a = mail(' Chandu@gmail.com' ) 
# print(a)  


# Validation function : Validates a condition and returns a boolean result(True or False)  


# Task : Checks whether the password meets the minimum requirement of 8 characters


# def check(password) :
#    return len(password) >= 8

# print(check('52672'))
# print(check('9865234567'))


# Task2 : Checks whether an email has a basic valid format 

# def check(email) :
#     return '@' in email and '.' in email

# print(check('chandu@gmail.com'))   
# print(check('chandugamil.com')) 


# Orchestrator Function : Controls program flow by calling other functions in the correct order.

