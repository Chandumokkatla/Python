
# f = open("/Users/chandu/Documents/python/Class_1.py", "r")
# data = f.read()
# # data = f.read(10)
# print(data)
# print(type(data))
# f.close()

# line1 = f.readline()
# print(line1)

# line2 = f.readline()
# print(line2)

# f.close()

# f = open("sample.txt", "w")
# f.write("My name is Chandu and I am from Andhra pradesh.")
# f.close()


# f = open("sample.txt", "a")
# f.write(" Age of Chandu is 23 ")
# f.close()


# f = open("sample.txt", "r+")
# f.write("fuck you")


# f = open("sample.txt", "w+")
# print(f.read())
# f.write("Chandu")
# f.close()

# f = open("sample.txt", "a+")
# print(f.read())
# f.write("Chandu")
# f.close()

# with open("sample.txt", "r") as f :
#     print(f.read())

# with open("sample.txt", "w") as f :
#     f.write("Macbook Air")

# import os

# os.remove("dem.txt")



# f = open("practice.txt", "w")
# f.write("Hi everyone\nwe are learning File I/O\nusing Java.\nI like programming in Java.")
# f.close()

# f = open("practice.txt", "r")
# data = f.read()
# new_data = data.replace("Java", "Python")
# print(new_data)
# f = open("practice.txt", "w")
# f.write(new_data)


# word = "learning"
# with open("practice.txt", "r") as f :
#     data = f.read()
#     if(data.find(word) != -1) :
#         print("Found")
#     else :
#         print("Not found")



# def check_for_word() :
#     word = "learning"
#     with open("practice.txt", "r") as f :
#         data = f.read()
#         if(data.find(word) != -1) :
#             print("Found")
#         else :
#             print("Not found")

# check_for_word()


# def check_for_line() :
#     word = "name"
#     data = True
#     line_no = 1
#     with open("practice.txt", "r") as f :
#         while data :
#             data = f.readline() 
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no += 1

    
#     return -1
# print(check_for_line())




# count = 0
# with open("practice.txt", "r") as f :
#     data = f.read()

#     nums = data.split(",")
#     for val in nums :
#         if(int(val) % 2 == 0) :
#             count += 1

# print(count)


    