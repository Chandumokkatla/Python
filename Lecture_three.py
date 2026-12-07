
marks = [99.5, 78.3, 89.4, 70.8, 56.4]
# print(marks)
# print(type(marks))
# print(len(marks))
# print(marks[0])
# print(marks[-1])
marks[-1] = 100
# print(marks)


student_info = ["Chandu", 92.9, 23, "Kadapa"]
# print(student_info)
# print(student_info[-1])
student_info[-1] = "Hyderabad"
# print(student_info)

# print(marks[1:len(marks)])
# print(marks[:2])
# print(marks[-4:-1])


list = [2, 1, 3]
# list = ['a', 'g', 'c', 'i', 'b']
# list.append(0)
# list.sort()
# list.sort(reverse =  True)
# list.reverse()
# print(list.sort())       # None
# list.insert(0, 9)
# print(list)

list = [2, 1, 3, 1]

# list.remove(1)
# list.remove('g')
# list.pop(-3)
# print(list)


tup = (2, 3, 6, 4, 1, 2, 1, 2)
# print(tup)
# print(type(tup))
# tup[0] = 10

# tup = ("Chandu",)
# print(type(tup))
# print(tup[2:])

# tup.index(6)      # not valid
# tup.count(2)      # not valid

# print(tup.index(1))

# print(tup.count(2))


# PRACTICE questions :

# 1.WAP to ask the user to enter names of their 3 favourite movies & store them in a list

# name1 = input("Enter your first favourite movie : ")
# name2 = input("Enter your second favourite movie : ")
# name3 = input("Enter your three favourite movie : ")
# list = [name1, name2, name3]
# print(list)

# movies = []
# mov1 = input("enter 1st name: ")
# mov2 = input("enter 2nd name: ")
# mov3 = input("enter 3rd name: ")

# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)

# print(movies)

# movies = []
# movies.append(input("enter 1st movie name : "))
# movies.append(input("enter 2nd movie name : "))
# movies.append(input("enter 3rd movie name : "))
# print(movies)

# 2.WAP to check if a list contains a palindrome of elements.(Hint: use copy() method)
# [1, 2, 3, 2, 1]          [1, "abc", "abc", 1]

# list1 = [1, 2, 1]
# list2 = [1, "abc", "abc", 1]
# if(list1 == list1[::-1]) :
#     if(list2 == list2[::-1]) :
#         print("It is a palindrome")
#     else :
#         print("One is ok another is not")
# else :
#     print("Not a palindrome")    


# list1 = [1, 2, 1]

# copy_list1 = list1.copy()
# copy_list1.reverse()

# # print(copy_list1)
# # print(list1)

# if(copy_list1 == list1) :
#     print("It is")
# else :
#     print("not")    



# 3. WAP to count the number of students with the "A" grade in the following tuple
# ("C", "D", "A", "A", "B", "B", "A")

num_of_students = ("C", "D", "A", "A", "B", "B", "A")

# print(type(num_of_students))
# print("Number of students in A grade : ", num_of_students.count("A"))


# 4. Store the above values in alist & sort them from "A" to "D"

grade = ["C", "D", "A", "A", "B", "B", "A"]
grade.sort()
print(grade)
