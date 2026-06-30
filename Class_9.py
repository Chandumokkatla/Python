

# Conditional Statements :



# if condition:
#     # code to execute if condition is true otherwise skip

# score = 10
# if score >= 90 :
#       print('A')


# number = 5
# if number > 0:
#       print('Positive number')



# else condition:   
     # code to execute if the condition is false

# score = 10
# if score >= 90 :
#       print('A')
# else :
#       print('F')    


# number = 5
# if number > 6 :
#       print('Positive')
# else :
#       print('Negative')    



# elif condition:
#     # code to execute if the previous condition is false and this condition is true   

# score = 88
# if score >= 90 :
#       print('A')
# elif score >= 80 :
#       print('B')
# else :
#       print('F') 


# number = -6
# if number > 0 :
#       print('Positive')
# elif number < 0 :
#       print('negative')      
# else :
#       print('invalid')     


# Branching elif :


# score = 67
# if score >= 90 :
#       print('A')
# elif score >= 80 :
#       print('B')
# elif score >= 70 :
#       print('c')   
# elif score >= 60 : 
#       print('D')  
# elif score >= 50 :
#       print('E')  
# else :
#       print('Fail')  


# nested if :
    #   means if statement inside another if statement is called nested if statement

# score = 55
# project_completed = False
# if score >= 90 :
#       if project_completed :
#             print('A++')
#       else :   
#             print('A')
# elif score >= 80 :
#       print('B')
# elif score >= 70 :
#       print('c')   
# elif score >= 60 : 
#       print('D')  
# elif score >= 50 :
#       print('E')  
# else :
#       print('Fail')  


# Logical operators :
# And
# or
# Not


# score = 44
# project_completed = False
# if score >= 90 and project_completed :
#       print('A++')
# elif score >= 90 :
#         print('A')
# elif score >= 80 :
#       print('B')
# elif score >= 70 :
#       print('c')   
# elif score >= 60 : 
#       print('D')  
# elif score >= 50 or project_completed :
#       print('E')  
# else :
#       print('Fail') 



# Independent if statements :
    # means multiple if statements that are not connected to each other


# score = 92
# project_submitted = False

# if score >= 90 :
#       print('High score')
# else :
#       print('Low score')  

# if project_submitted :
#       print('yes it is')
# else :
#       print('Not submitted')   



# Challenge :
# Validate the Quality and Correctness of Email Values
# - Must not be empty
# - Must contain '.' and '@'
# - Must contain exactly one '@' symbol
# - Must end with 'com', org', or 'net'
# - Must not be longer than 254 characters
# - Must start and end with a letter or digit


# email = ' test@gmail.com'
# email = email.strip()
# if email == '' :
#     print('Must not be empty')
# elif not ('.' in email and '@' in email) :
#     print('must contain . and @ ')    
# elif email.count('@') != 1 :
#     print('must contain only one @ ') 
# elif not (email.endswith('.com') or email.endswith('.net') or email.endswith('.org'))  :
#     print('must end')    
# elif len(email) > 254 :
#     print('longer than')
# elif not(email[0].isalnum() or email[-1].isalnum()) :
#     print('Must start and end with letter or digit')   
# else :
#     print('It is valid')



# Challenge 2 :
# Validate the Quality and Correctness of Passwords
# - Must not be empty
# - Must be at least 8 characters
# - Must include at least 1 uppercase
# - Must include at least 1 lowercase
# - Must not be same as the email
# - Must not contain any spaces
# - Must start and end with a letter or digit


    
# password = 'aAaaaaaaa'
# email = 'chandu@gmail.com'

# if password == '':
#     print('Password cannot be empty')
# elif len(password) < 8:
#     print('Password must be at least 8 characters')
# elif not any(char.isupper() for char in password):
#     print('Password must include at least 1 uppercase')
# elif not any(char.islower() for char in password):
#     print('Password must include at least 1 lowercase')
# elif ' ' in password:
#     print('Password must not contain any spaces')
# elif not (password[0].isalnum() and password[-1].isalnum()):
#     print('Password must start and end with a letter or digit')
# elif password == email:
#     print('Password must not be same as email')
# else:
#     print('Password is valid')



# Inline if statement :
        # condition_if_true if condition else condition_if_false
# It is for simple logic not complicated one 


# score = 10
# grade = 'A' if score >= 90 else 'F'
# print(grade)

# score = 87
# rank = 'A' if score >= 90 else 'B' if score >= 80 else 'Fail'
# print(rank)



# MATCH CASE : 

# for example :
# Convert the full country names into 2-letter abbreviations


# country = "Egypt"
# if country == "United States":
#      print("US")
# elif country == "India":              # to overcome this complexity we use match case
#      print("IN")                        
# elif country == "Egypt":
#      print("EG")
# elif country == "Germany":
#     print ("DE")
# else:
#     print ("Unknown Country")



# Note : only can be used for matching values

# country = 'India'
# match country :
#     case 'United states' :       # case 'united states' | 'USA' :
#         print('US')
#     case 'India' :
#         print('IN') 
#     case 'united kingdom' :
#         print('UK') 
#     case 'France'   :
#         print('FN')  
#     case 'Egypt' :
#         print('EG')   
#     case _ :
#         print('Unknown Country')       



# sweet = 'Pista laddu'
# match sweet :
#     case 'Mothichur laddu' :
#         print('ML')
#     case 'Dry fruit laddu' :
#         print('DFL')  
#     case 'Pista laddu' :
#         print('PL')
#     case _ :
#         print('No laddu')   



# Challeng :
# Palindrome

# value = input('Enter a word or number : ')
# if value == value[::-1] :
#     print('It is that')
# else :
#     print('Not')


# summary :
# Conditional Statements
# • if
# Starts the ist condition
# • elif
# Adds a follow-up condition if the previous is false
# • else
# "fallback" if none of the conditions are true



