
#  CONTROL FLOW :

# Conditional statements    loops types               boolean expressions 
# if                         for                       values :
# else                       while                     true
# elif                                                 false
# Loops                     control statements :
#                            break                    functions :     
#                            continue                   bool ()
#                            pass                       any ()
#                                                       all ()                                               
#                                                     isinstance () 

                                                    # comparison operators :
                                                    # ==  : equal to
                                                    # !=  : not equal to
                                                    # >   : greater than
                                                    # <   : less than
                                                    # >=  : greater than or equal to
                                                    # <=  : less than or equal to

                                                    # membership operators :
                                                    # in  : checks if a value exists in a sequence 
                                                    # not in : checks if a value does not exist in a sequence

                                                    # identity operators :
                                                    # is  : checks if two variables refer to the same object
                                                    # is not : checks if two variables do not refer to the same object




# boolean expressions : 
# built-in function output: boolee
# True → if the value is non-empty or non-zero
# False → if the value is empty or zero

# print(True)
# print(False)
# print(type(True))
# print(bool(123))
# print(bool('hi'))
# print(bool())
# print(bool(0))
# print(bool(None))
# print(bool(''))

# any ()
# all ()

email = ''
name = 'ddd'
phone = 999
# print(any([email, name, phone]))
# print(all(['', '', '']))


# print (isinstance (123, int))
# print (isinstance(True, str))
# print("Hello". endswith("o"))
# print("Hello".startswith("o"))


#   comparision operator :

# print(2 == 3)
# print(2 != 3)
# print(2 > 3)
# print(2 < 3)
# print(2 >= 3)
# print(2 <= 3)
# print(2 == 2.0)   # it is true because both are equal in value but not in type
# print(2 is 2.0)   # it is false because both are not same
# print(2 is not 2.0)   # it is true because both are not same
# print('a' == 'a')
# print('a' == 'A')
# print('a' != 'A')
# print('a' > 'A')   # it is true because in ASCII value 'a' is greater than 'A'
# print('a' < 'A')   # it is false because in ASCII value 'a' is greater than 'A'


#  Chained comparision :

# print(1 < 9 < 10)
# print(10 >= 5 >= 5)
# print('a' > 'A' < 'B')
# print('a' > 'A' > 'B')

#  Logical operators :
# And
# or
# Not

# print(2 == 2 and 3 == 2)
# print(3 > 2 and 1 < 11)
# print(1 == 1 or 1 != 1)
# print(5 > 10 or 15 < 10)
a = 100
# print( not a != 100)
# print( not a == 100)

# real life scenario : > 90 it will heat

# cpu_usage = 50
# memory_usage = 70
# c = cpu_usage < 90 or memory_usage < 90
# print(c)

# email = True
# password = False
# print(email and password)

# print(not True)
# print(not 3 != 3)
# print(not 5 == 10)

# a = 'aa'
a = ''
# print(not a)


# Allow access only if the user is logged in 
# or they are guest but they must not banned

is_logged_in = True
is_guest =  False
is_banned = False
# print(is_logged_in or is_guest and not is_banned)
# print((is_logged_in or is_guest) and is_banned)

# Challenge : 
# Check if a user's name is not empty and the age is greater than or equal to 18
# Check if the password is at least 8 characters long and does not contain spaces
# Check if a user's email is not empty, contains '@', and ends with'.com
# Check if a username is a string, is not None, and is longer than 5 characters
# Check if the user is either an admin or a moderator, and either they're not banned or they've verified their email

# name = 'dd '.strip()
# age = 20
# print(name and age >= 18)

# password = '123456789'
# print(len(password) >= 8 and ' ' not in password)

# email = 'missyoudarling@gmail.com '.strip()
# a = email.endswith('.com')
# print('@' in email and a)

# user = 'Chanduu'
# print(isinstance(user, str) and user is not None and len(user) > 5)


# is_admin = True
# is_moderator = False
# is_banned = False
# email_verified = True
# print((is_admin or is_moderator) and (not is_banned or email_verified))  # True

# Membership operators :
# in  : checks if a value exists in a sequence
# not in : checks if a value does not exist in a sequence

# print('@' not in '@gmail.com')
# a = 'ch@ndu'
# print('a' in a)

# real life examples:
# domain = 'gmail.com'
# banned_domain = ['spam.com', 'bot.net', 'fake.org']
# a = (domain not in banned_domain)
# print(a)


# Identity operator :
# is
# is not


# a = [1, 2, 3]
# b = [1, 2, 3]
# print(a is b)
# a = [1, 2, 3]
# b = a
# print(a is b)
 

# a = 'chandu' 
# b = 'chandu'
# print(a is not b)

# Example :

# email = None
# print(email is not None and email != '')