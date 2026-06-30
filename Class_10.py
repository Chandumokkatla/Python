
# LOOPS :
# - for loop
# - while loop



# for loop :
# - used to iterate over a sequence (like a list, tuple, string) or other iterable objects
# - executes a block of code for each item in the sequence

# - syntax :
# for variable in sequence:
#     # code to execute for each item 


# for i in (1, 2, 3, 4, 5) :
#     print(f"Round : {i}")

# items = (1, 2, 3, 4, "hi")
# for item in items :
#     print(f"Round : {item}")


# items = " Python"
# for item in items:
#      print (f"Round: {item}")

# range () : it is a built-in function

# for item in range(5) :
#     print(f"Round : {item} ")

# for item in range(1, 5) :
#     print(f"Round : {item} ")

# for item in range(0, 10, 2) :
# for item in range(1, 10, 2) :
#     print(f"Round : {item} ")

# real world applications :

# scores = [50, 70, 90, 66]
# total = 0
# for score in scores :
#     total += score
#     print(f"current value: {total} ")
# print(f"Final total : {total}")    

# Clean the data :

# files = [' Report.csv ', 'DATA.csv ', ' final. TXT']
# for file in files :
#     file = file.strip().lower().replace(' txt', 'csv')
    # print(file)

# Challenge : 1
# Print the 7-times table from 1 to 10 using a for loop

# for i in range(1, 11) :
#     print(f"7 X {i} = {7*i}")

 
# Challenge : 2  completed


# pyramids = ['*', '**', '***', '****', '*****', '******']
# for pyramid in pyramids :
#     print(f"{pyramid}")



# BREAK
# - used to exit a loop prematurely when a certain condition is met
# CONTINUE
# - used to skip the current iteration of a loop and move to the next one
# PASS
# - used as a placeholder for code that is not yet implemented or to create an empty block


# Break example :

# names = ['Ashok', 'Chandu', 'John', '', 'Labbe']
# for name in names :
#     if name == '' :
#         print('Empty space detected')
#         break
#     print(name)


# Continue example :

# names = ['Ashok', 'Chandu', 'John', '', 'Labbe']
# for name in names :
#     if name == '' :
#         print('Its ok continue')
#         continue
#     print(name)

# Pass example :

# names = ['Ashok', 'Chandu', 'John', '', 'Labbe']
# for name in names :
#     if name == '' :
#           name = name.replace('', 'Unknown')
#           pass               # todo : handle empty value
#     print(name)


# real life applications example :
# Loop through a list of days and print only the working days, skipping the weekends

# days = ['mon', 'sun', 'tue', 'fri', 'thur']
# weekend = ['sun', 'sat']
# for day in days :
#     if day in weekend :
#         continue 
#     print(f'day : {day}')

#  scan emails to block unsafe data

# emails = [
# 'data@gmail.com',
# 'baraa@outlook.de',
# 'DROP TABLE USERS;',
# 'maria@gmail.com' ]
# for email in emails :
#     if ';' in email :
#         print('SQL Injection: Hacker Attack')
#         break
#     print(f"processing Email: {email}")



# Else in for loop 

# Check for even number

# a = [2, 0, 4, 7, 1, 9]
# for a in a :
#     if a % 2 == 1:
#         print('Odd num', a)
#         break
# else :
#     print('Even number')



# real life application :

# names = ['boy', 'girl', 'women', '', 'men']
# for name in names :
#     if '' in names :
#         print('Error is there:')
#         break
# else :
#     print('all re true')    


# Scenario : 2 example 

# files = ['data1.csv', 'report.txt', 'data2.pdf', 'report2.csv']
# files = ['data1.csv', 'report.pdf', 'data2.txt', 'report2.csv']
# for file in files :
#     if not file.endswith('.csv') :
#         print('fault :', file)
#         break
# else :
#     print('all are ok')    



# Challenge :

# file_list = ['report.csv', 'data.xlsx', 'summaary.docx', 'report.csv', 'data.csv']
# for file in file_list :
#     if file_list.count(file) > 1  :
#         print('Duplicate found :', file)
#         break
# else :
#     print('all files are unique')    








