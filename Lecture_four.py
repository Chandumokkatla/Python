
info = {
    "Name" : "Chandu",
    "Marks" : [32, 56, 43, 67],
    "Age" : 23,
    "Number" : 7095794280,
    "Today's_topic" : ("Python", "Coding"),
    "Day" : 2.5,
    "Bool" : True
}
# print(type(info))
# print(info)
# print(info["Name"])
# print(info.keys())
# print(info.values())

# info["Name"] = "Sudha"
# info["surname"] = "Rani"
# print(info)

student_details = {
    "name" : "Labbe",
    "subjects" : {
        "python" : 37,
        "java" : 32,
        "C++" : 56
    },
    "nationality" : "Hindu",
    12 : 23
}
# print(student_details["subjects"]["python"])

# print(list(student_details["subjects"]))
# print(list(student_details.keys()))
# print(list(student_details.values()))
# print(len(student_details))
# name = list(student_details)

# a = list(student_details.items())
# print(a[2])

# print(student_details.items())

# print(student_details["Subjects"])     # error
# print(student_details.get("Subjects"))    # None

# print(student_details["name"])
# print(student_details.get("name"))

# student_details.update({"num" : 8555860912})
# num = {"num" : 8555860912}
# student_details.update(num)
student_details.update({"name" : "Chandu"})
# print(student_details)


collection = {1, 2, 4, 4, 4, "chandu", "ashok", "smile", "smile", (3, 4, 1, 1),}
# print(type(collection))
# print(collection)
# print(len(collection))

null_set = set()
# print(type(null_set))

cutt = set()
cutt.add(1)
cutt.add(5)
cutt.add(5)
cutt.add(51)
cutt.add("i")
# print(cutt)
# print(len(cutt))
# cutt.remove(5)
# cutt.remove(51)

# print(cutt)

# cutt.clear()
# print(cutt)
# print(len(cutt))

# print(cutt.pop())
# print(cutt.pop())
# print(cutt)


coll1 = {"Chandu", "Ashok", 23, 67, "Smile"}
coll2 = {"Nikhil", "Labbe", "Amarnadh", "Damu", 99, 23, 67,}

# print(coll1.union(coll2))
# print(coll1.intersection(coll2))

# print(coll2.union(coll1))
# print(coll2.intersection(coll1))



# Practice Questions :


# 1. Store following word meanings in a python dict 
# table : "a piece of furniture", "lIST of facts & figures"
# cat : " a small animal"

# word_meanings = {
#     "table" : ["a piece of furniture", "list of facts & figures"],
#     "Cat" : "a small animal"
#     }

# print(word_meanings)
# print(type(word_meanings))


# 2. You are given a list of subjects for students. Assume one classroom is
# required for 1 subject. how many classrooms are needed by all studemts.

# sett = {"python",
# "java", "C++", "python", "javascript",
# "java", "python", "java", "C++", "C"}

# print(sett)
# print("No. of classrooms are required for all subjects :", len(sett))


# 3. WAP to ener marks of 3 subjects from the user and store them in a dict.start with 
# an empty dictionary and add one by one. Use subject name as key & marks as value

# dictionary = {}

# dictionary.update({input("Enter subject name : ") : int(input("Enter marks : "))})
# dictionary.update({input("Enter subject name : ") : int(input("Enter marks : "))})
# dictionary.update({input("Enter subject name : ") : int(input("Enter marks : "))})

# print(dictionary)


# 4. Figure out a way to store 9 & 9.0 separate values in a set.
# (You can taje help of built-in data types)

values = {9, "9.0"}      # one type 

# print(values)

value = {("float", 9.0), ("int", 9)}

print(value)