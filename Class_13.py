

# tuple : means to store multiple items in a single variable
# Tuple is ordered, unchangeable and allows duplicate values
# Tuple is defined by parentheses ()


# my_tuple = (10, 30, 20, 40)
# print(my_tuple)
# print(my_tuple[1])
# print(sorted(my_tuple))             # It gives output in list not tuple




# set : means to store multiple items in a single variable
# Set is unordered, changeable and does not allow duplicate values
# Set is defined by curly braces {}


my_set = {10, 30, 20, 10, 50}
# print(my_set)
# my_set.remove(10)
# print(my_set)
# print(my_set[2])     # It is not subscriptable
# my_set = list(my_set)
# print(my_set[1])


# SET METHODS :

# a = {10, 40, 30, 50, 20}
# a.add(100)
# a.update({1, 3, 6})
# a |= {200, 700}          # One type of update
# a.remove(200)
# a.discard(30)      # The value exist it removes otherwise it will stay as it is
# print(a)



# Mathmatical operations :

# union ()             # a | b
# intersection ()      # a & b
# difference ()        # a - b
# symmetric_difference ()      # a ^ b


# a = {10, 30, 50, 70}
# b = {40, 70, 20, 10}
# print(a.union(b))
# print(a | b)

# print(a.intersection(b))
# print(a & b)

# print(a.difference(b))
# print(b.difference(a))
# print(a - b)
# print(b - a)

# print(a.symmetric_difference(b))
# print(a ^ b)




# Relationships


# issubset ()
# issuperset ()
# isdisjoint ()

a = {10, 30}
b = {30, 39, 50, 10}
# print(a.issubset(b))         # all values of a exist in b
# print(b.issuperset(a))         # vice versa
# print(a.isdisjoint(b))          # both must be different




# dict : means to store multiple items in a single variable
# Dict is ordered, changeable and it allow duplicate values and not duplicate keys
# Dict is defined by curly braces {} with key-value pairs


# my_dict = {'a': 10, 'b': 50, 'c': 10, 'd': 20}
# print(my_dict)
# print(my_dict['a'])


# METHODS :

# user = {'Id' : 101, 'Age':23, 'City': 'Tirupati'}
# print(user['Id'])
# print(user['name']) 

# Access :

# print(user.get('name'))      # if exist it will show otherwise None 
# print(user.get('Age'))

# Checks :

# print('Age' in user)
# print('name' not in user)

# View objects :

# print(user.keys())
# print(user.values())
# print(user.items())      # perfect when you need key and value together
                           # for looping, transforming data, building new dicts, comparing, and more

# Looping :

# for u in user :          # It is complex so 
#     print(u, user[u])


# for key, value in user.items() :
#     print(key, value)


# add, remove, update : 

user = {'Id' : 101, 'Age':23, 'City': 'Tirupati'}
# user['name'] = 'Chandu'         # add
# user['Age'] = 25                # update

# user.update({'Age': 20, 'Name': 'labbe'})
# # print(user)

# name = user.pop('Name') 
# print(name)
# user.pop()           # it will not work so we use
# user.pop('sal', 'not found')   # it is for not key value exist in dict we use this

# user.popitem()
# print(user)


# Creation :

# c = {'age': None, 'Name': None, 'id': None}     # fromkeys () :
# print(c)  


# c = dict.fromkeys(['age', 'name', 'id'], None)
# print(c)


# Challenge :
# dictionary comprehension :

# user = {"id": 1, "name": "John", "age": 30, "city": "Berlin"}
# user_str = {
#     key.upper() : value
#     for key, value in user.items()
#     if isinstance(value, int)
# }
# print(user_str)



print('Hello')
