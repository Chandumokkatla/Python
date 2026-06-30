
# Data structures :
# list


# List : means to store multiple items in a single variable
# List is ordered, changeable and allows duplicate values
# List is defined by square brackets []

empty = []
letters = ['a', 'b', 'c', 'a']
# nums = [1, 2, 3, 4, 4, 5, 1]
mixes = [1, 'a', True, None]
# print(mixes)
# print(type(mixes))



# empty = list()
# print(empty)

# letters = list('chandu')
# print(letters)

# nums = list(range(10))
# print(nums)


# nested list (matrix) :
# matrix = [['a', 'b', 'c'],
#           ['d', 'e', 'f']]
# matrix = [['a', 'b'],
#           [1, 2, 3],
#           [True]]
# print(matrix)



# Read :


# a = list(input())
# print(a)

# lst = ['a', 'b', 'c', 'd', 'e']
# print(lst[-1])
# print(lst[:3])

matrix = [['a', 'b', 'c'],
          ['d', 'e', 'f'],
          ['g', 'h', 'i']]
# print(matrix[2][0])  
# print(matrix[-1]) 
# print(matrix[:])       



# Unpacking :
# Rule : Nr. of variables must match the values exactly — not less,not more
# Note : * Asterisk collects leftovers, and it's fine if there are none



# person = ['Chandu', 23, 'Data Analyst', 'Hyderabad']
# name, Age, role, place = person
# print(name)
# print(Age)

# person = ['Chandu', 23, 'DA', 'Hyderabad']
# name, *details, place = person
# print(name)
# print(details)
# print(place)

# person = ['Chandu', 23, 'Data Analyst', 'Hyderabad']
# name, *details = person
# print(details)

# person = ['Chandu', 23, 'Data Analyst', 'Hyderabad']
# *details, place = person
# print(details)
# print(place)

nums = [1]
# nums = 'hi'
# first, *rest = nums
# print(first)
# print(rest)


# person = ['Chandu', 23, 'data analyst', 'hyd']
# name, _, role, _ = person
# print(name)
# print(role)

person = ['name', 23, 'role', 'place']
name, *_, place = person
# *_, place = person
# print(place)
# print(name)


# Analyse :


numbers = [1, 2, 5, 8, 9, 1]
# print(max(numbers))
# print(min(numbers))
# print(len(numbers))
# print(sum(numbers))

# print(all(numbers))
# print(all([1, 0, 1]))

# print(any(numbers))
# print(any([1, 0, 2]))
# print(any(['', 'hi', 'bye']))
# print(any([0, 0, 0]))


# index()  :  returns the position of the first occurrence
# print(numbers.count(1))
# print(numbers.index(9))

# list1 = [1,2,4,8,9,6]
# print(6 in list1)
# print(10 in list1)
# print(10 not in list1)

num1 = [5, 2, 3, 4]
num2 = [5, 2, 3, 4]
# print(num1 != num2)
# print(num1 == num2)
# print(num1 < num2)       # it check always first and then rest of those if first was not true
# print(num1 is num2)        # it checks addresses of the variable


# add, remove and update :


# letters = ['a', 'b', 'c']
# letters.append('d')           # always last 
# letters.insert(0, 'x')
# letters.insert(2, 'y')
# print(letters)


matrix = [['a', 'b', 'c'],
          ['d', 'e', 'f'],
          ['g', 'h', 'i']]
# matrix.append(['j', 'k', 'l'])  
# matrix.insert(1, ['x', 'y', 'z']) 
# matrix[1].append('x')
# matrix[0].insert(0, 'u')
# print(matrix)       


ggg = [1, 6, 3, 9, 2, 5, 6]
# ggg.clear()             # clear all
# ggg.remove(6)
# ggg.remove(6)
# ggg.pop()               # default last time
a = ggg.pop(1)
# print(ggg)
# print(a)

matrix = [['a', 'b', 'c'],
          ['d', 'e', 'f'],
          ['g', 'h', 'i']]
# matrix.remove(['a', 'b', 'c'])   
# matrix.pop()
# matrix[1].remove('e')
# matrix[0].pop()
# matrix[0].pop(0)
# print(matrix)      


letters = ['q', 'g', 'v', 'l']
letters[0] = 'a'
letters[1] = 'b'
# letters = 'z'
# print(letters)
# print(type(letters))



matrix = [['a', 'b', 'c'],
          ['d', 'e', 'f'],
          ['g', 'h', 'i']]
# matrix[-1] =  ['x', 'y', 'z']    
# matrix[0][0] = 'z'
# print(matrix)    



# Sort () : it sort the list in ascending order by default
# sorted () :
# reverse () :
# reversed () :


nums = [23, 8, 0, 12, 1, 5, 2]
# nums.sort()
# nums.sort(reverse = True)
# print(nums)

# matrix = [['a', 'b', 'c'],
#           ['d', 'z', 'f'],
#           ['g', 'h', 'i']]
# matrix.sort()
# matrix[1].sort()
# print(matrix)


letters = ['d', 'a', 'e', 'c', 'b']
# new_list = sorted(letters)
# new_list = sorted(letters, reverse = True)
# print(new_list)
# print(letters)


letters = ['b', 'c', 'a']
# letters.reverse()
# new_list = reversed(letters)
# new_list = list(reversed(letters))
# print(letters)
# print(new_list)


# copy as reference : assignment


letters = ['a', 'b' ,'c']
letters_copy = letters               # if original changes copy also changes and vice-versa to overcome this we use the following one
# letters.pop()
# # letters_copy.append('z')
# print('Original:', letters)
# print('Copy:', letters_copy)


# Shallow copy : A shallow copy creates a new object, but does not create copies of the nested objects inside it. 
# Instead, the nested objects are shared between the original and the copy.

# letters = ['a', 'b' ,'c']
# let = letters.copy()
# letters.pop()
# let.append('z')
# print('Original:', letters)
# print('Copy:', let)


# deep copy : A deep copy creates a completely independent copy of an object, including all nested objects inside it


# matrix = [['a', 'b'],
#           ['d', 'z']]
# matrix_copy = matrix.copy()
# matrix.pop()
# # matrix[1].append('c')         # changes in both original and copy one and to overcome this
# print(matrix)
# print(matrix_copy)          



# note : copy.deepcopy() creates a true, independent copy for all levels

# import copy 
# matrix = [['a', 'b'],
#           ['d', 'z']]
# matrix_copy = copy.deepcopy(matrix)
# matrix.pop()
# matrix_copy[0].append('e')
# print(matrix)
# print(matrix_copy) 

# is operator 
# tip = Use the is operator to check if the copies are truly independent


import copy
original = [['a', 'b'],['c', 'd']]

#Assigment
# copy1 = original
# print("Same Object?", "\n" , original is copy1)

#Shallow Copy
# copy2 = original.copy()
# print("Same Object?", original is copy2) 
# print("Shared Lists?", original[0] is copy2[0], "In")

#Deep Copy
# copy3 = copy.deepcopy(original)
# print("Same Object?", original is copy3)
# print ("Shared Lists?", "\n", original[0] is copy3[0])


# Combine in one perfect list 

letters = ['a', 'b', 'c']
numbers = [1, 2, 3, 4]
# comb = [letters,numbers]
# comb = letters + numbers
# print(letters * 2)
# print(comb)

# letters = ['a', 'b', 'c']
# numbers = [1, 2, 3, 4]
# numbers.extend(letters)           # extend () : 
# print(numbers)
# print(letters)



letters = ['a', 'b', 'c']
numbers = [1, 2, 3, 4]
# # comb = list(zip(letters, numbers, 'hi'))      # zip ()
# comb = list(zip(letters, numbers))
# print(comb)



# Iterable : means an object that can be looped over (iterated) using a for loop or other iteration tools.
#  Examples include lists, tuples, sets, dictionaries, strings, and more. An iterable is any object that implements the __iter__() method or the __getitem__() method.

# Iterator : means an object that represents a stream of data and can be iterated over using the next() function. 
# An iterator is created from an iterable by calling the iter() function on it. 
# The iterator keeps track of its current position in the iterable and returns the next item when next() is called, 
# until there are no more items to return, at which point it raises a StopIteration exception.


# letters = ['a', 'b', 'c']
# new_list = []
# for letter in letters:
#     new_list.append(letter.upper())
#     print(new_list)


# Enumerate () : is a built-in Python function that lets you loop through a sequence while also getting the index (position) of each item.

# letters = ['a', 'b', 'c']
# print(type(enumerate(letters)))
# print(list(enumerate(letters, start = 1)))


# letters = ['a', 'b', 'c']
# for index, value in enumerate(letters) :               # enumerate ()
#     print(index, value)



# letters = ['a', 'b', 'c']
# numbers = [1, 2, 3]
# print(list(reversed(letters)))
# print(list(zip(letters, numbers)))

# for l, n in zip(letters, numbers) :
#     print(l, n)



# Map (): is a Python built-in function that applies a function to every item in an iterable (list, tuple, etc.) and returns a map object (iterator)

# letters = ['a', 'b', 'c']
# print(list(map(str.upper, letters)))
# numbers = ['1', '2', '3']
# print(list(map(int, numbers)))

# names = ['Chandu  ', ' Maria ', 'Pulli ']
# for n in map(str.strip, names) :
#     print(n)


# Filter (): is a Python built-in function that selects only the items that satisfy a condition

letters = ['a', '', 'b',None, False,  'c']
# print(list(filter(None, letters)))
# print(list(filter(bool, letters)))

items = ['sql', '123', 'python', '43']
# print(list(filter(str.isalpha, items)))
# for i in filter(str.isnumeric, items) :
#     print(i)




# Lambda : A lambda function is a small, anonymous (nameless) function in Python that can have any number of arguments but only one expression.
 
# multiple = lambda x : x * 2
# print(multiple(2)) 

# add = lambda x, y : x + y
# print(add(2, 5))

# check = lambda i : i in 'Python'
# print(check('o'))


# defa = lambda m : m * 5 + 10 
# print(defa(1))



# A lambda function is an anonymous, single-expression function created using the lambda keyword,
#  commonly used with functions like map(), filter(), and sorted().

# lambda + map :

# prices = ['$12.50', '$99.8', '$1.77']
# print(list(map(lambda p :(float(p.replace('$', ''))), prices)))
# p = '$12.50'
# print((float(p.replace('$', ''))))


# names = [' Labe@', '  King ', 'Babu-roy']
# a = list(map(lambda n : n.replace('@', '').replace('-', '').strip(),  names))
# print(a)

# Lambda + filter :

# prices = [120, 30, 300, 80]
# print(list(filter(lambda p : p >= 100, prices)))


# students = [['Maria', 90],
#             ['Kumar', 80],
#             ['Max', 60]]
# print(list(filter(lambda row : row[1] >= 70, students)))            
# print(list(filter(lambda row : row[0].startswith('M'), students)))


# lambda + sorted :

# nums = [5, 2, 9, 1, 5, 6]
# print(list(sorted(nums, key = lambda x : x)))     # sorted with lambda


# Comprehension : p>= 50 print(p*2)


# prices = [80, 20, 100]
# cleaned = [
#     p * 2
#     for p in prices 
#     if p >= 50
# ]
# print(cleaned)



# nums = [100, 50, 20, 15, 10]
# result = [
#     n * 0
#     for n in nums
#     if n > 20
# ]
# print(result)




# domains = ['www.google.com',
#            'openai.com',
#            'localhost',
#            'WWW.DATAWITHBARAA.COM']
# perfect = [
#     d.lower().replace('www.', '')
#     for d in domains
#     if '.' in d
# ]           
# print(perfect)


# question that covers all in class_12.py :

# Convert the list of tuples into a list of dictionaries with keys: name, age, scores, school, average, passed
# Compute average as the mean of scores
# Set passed to True if average >= 70, else False
# Create a list of all unique schools using a set
# Using filter, get only passed students
# Using map, create a list of student names in uppercase
# Using comprehension, build a list of names of passed students whose school is "St. Mary"
# Print the final processed data and the counts of passed and failed students




# students = [
#     ("Maria", 17, [90, 85, 92], "St. Mary"),
#     ("Kumar", 18, [78, 82, 80], "Govt High"),
#     ("Max", 17, [60, 65, 58], "St. Mary"),
#     ("Priya", 18, [100, 95, 98], "Govt High")
# ]


# def average(scores):
#     return sum(scores) / len(scores)

# processed = [
#     {
#         "name": name,
#         "age": age,
#         "scores": scores,
#         "school": school,
#         "average": average(scores),
#         "passed": average(scores) >= 70
#     }
#     for name, age, scores, school in students
# ]

# unique_schools = set(student["school"] for student in processed)
# passed_students = list(filter(lambda s: s["passed"], processed))
# uppercase_names = list(map(lambda s: s["name"].upper(), processed))
# st_mary_passed = [
#     s["name"]
#     for s in processed
#     if s["passed"] and s["school"] == "St. Mary"
# ]

# print("Processed students:")
# for student in processed:
#     print(student)

# print("\nUnique schools:", unique_schools)
# print("Passed students:", [s["name"] for s in passed_students])
# print("Uppercase names:", uppercase_names)
# print("Passed students from St. Mary:", st_mary_passed)
# print("Passed count:", len(passed_students))
# print("Failed count:", len(processed) - len(passed_students))