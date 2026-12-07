
# str1 = "This ia a Macbook."
# str2 = 'Chandu'
# str3 = """These are the words,\nI'm using in vs code in python."""

# print(str3)
# escape sequence :

# new tab = \t
# new line = \n

# print(str3)


# Concatenation : join two strings

# str1 = "This is Chandu's Macbook"
# str2 = "Using Vscode"
# final_str = str1 + " " + str2
# print(final_str)

# len :

str1 = "chandu"
len1 = len(str1)
str2 = "Macbook"
len2 = len(str2)
final_str = str1+ " " +str2
len3 = len(final_str)

# print(final_str)
# print(len1)
# print(len2)
# print(len3)



# Indexing :

name = "Visual code"
# print(name[-1])

# Slicing :

# print(name[1:5])
# print(name[7:len(name)])
# print(name[:7])
# print(name[7:])
# print(name[-4:-1])

# STRING FUNCTIONS :

str = "i am studying python from Shradha Kapra"

# print(str.endswith("pra"))

# str = str.capitalize()
# print(str.capitalize())
# print(str)

# print(str.replace("Shradha Kapra", "Apna college"))

# print(str.find("p"))
# print(str.find("c"))

# print(str.count("a"))



# Practice Questions :

# 1. WAP to input user's first name & print its length .
# 2, WAP to find the occurence of 's' in s string.


# first_name = input("Enter your first name : ")
# len = len(first_name)
# print("Length of my name ", len)

str = "Hi, $Iam the $ symbol $99.99"
# print(str.count("$"))




# Conditional statements :


# age = 23
# if(age >= 18) :
#     print("He is a matured guy")
#     print("He can do whatever he wants to do")

# age = 18
# if(age >= 18):
#     print("He is a matured guy")
# elif(age <= 18):
#     print("He can't do whatever he wants to do")

# Traffic_light = "pink"

# if(Traffic_light == "Red"):
#     print("stop")
# elif(Traffic_light == "Yellow"):
#     print("Look")  
# elif(Traffic_light == "Green"):
#     print("No one will stop you")  
# else:
#     print("light is broken")
# print("End of the code.")      


# diff b/w if and elif :


# Two statements will be printed :

# num = 5
# if(num > 2):                  
#     print("num is greater than 2")
# if(num > 3):
#     print("num is greater than 3")   

# One statement will be printed which is first true :

# num = 5
# if(num > 2):                  
#     print("num is greater than 2")
# elif(num > 3):
#     print("num is greater than 3")


# age = 9
# if(age >= 18):         
    # print("can vote")   #Indentation = proper spacing      
# else : 
#     print("cannot vote")    


# marks = int(input("Enter the marks : "))

# if(marks >= 90) :
#     Grade = "A"
# elif(marks >= 80 and marks < 90)  :
#     Grade = "B"
# elif(marks >= 70 and marks < 80)  :
#     Grade = "C"   
# else :
#     Grade = "D" 

# print("Grade of the students -- ", Grade)



# nested if :

# age = int(input("Enter your age : "))

# if(age >= 18) :
#     if(age >= 80) :
#         print("cannot drive")
#     else :
#         print("can drive")
# else :
#     print("cannot drive")    



# Practice Questions :

# 1. WAP to check if a number entered by the user is odd or even
# 2. WAP to find the greatest of 3 numbers entered by the user
# 3. WAP to check if a number is a multiple of 7 or not






# num = int(input("Enter a number : "))

# # rem = num % 2
# if(num % 2 == 0):
#     print("Even")
# else :
#     print("Odd")


# a = int(input("a is :"))
# b = int(input("b is :"))
# c = int(input("c is :"))
# d = int(input("d is :"))

# if(a > b and a > c and a > d):
#     print("a is greater")
# elif(b > c and b > d) :
#     print("b is greater")
# elif(c > d):
#     print("c is greater")
# else :
#     print("d is greater")



# num = int(input())

# if(num % 7 == 0) :
#     print("It is a multiple of 7")
# else :
#     print("NOT")



