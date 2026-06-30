
# NUMBER SYSTEMS AND MATH OPERATORS

# Types              Math operators     Rounding           Advanced Math       Random                   Validation
# type ()               3 + 2            abs ()             math.sqrt ()       random.random ()         is_integer ()
# int ()                3 - 2            round ()           math.sin ()        random.randint ()        isinstance ()
# float ()              3 * 2            ceil ()            math.cos ()
# complex ()            3 / 2            floor ()           math.log ()
#                       3 // 2           trunc ()           math.pi
#                       3 % 2
#                       3 ** 2



x = 10
y = 2.33
z = 2 + 3j

# print(type(x))
# print(type(y))
# print(type(z))

a = 10
b = 12
# print(float(a))
# print(int(a))
# print(complex(a, b))



# print(3 + 2)
# print(3 - 1)
# print(3 * 2)
# print(3 ** 2)
# print(3 / 2)
# print(5 // 2)
# print(5 % 2)

# x = 5
# x += 3
# print(x)
# x -= 3
# print(x)
# x *= 2
# print(x)
# x **= 2
# print(x)


# ROUNDING
# abs() : It always give positive value

# distance_from_here_to_there = 2 - 10
# print(abs(distance_from_here_to_there))

# round() : round to the nearest value either floor or ceil but in the middle it follow even number path
# x = 12.54563
# print(round(x,2))
# x = 2.5
# print(round(x))

# ceil ()
# floor ()
# trunc ()

# import math
x = 10.2
y = 10.7
# print(math.ceil(x))
# print(math.floor(y))
# print(math.trunc(2.5))
# print(int(y))

# when to use int() or trunc()
# int() vs trunc()
# If you're not using math already, just use int() it's simple and built-in
# If you've already imported math, use trunc() it makes your intent clearer

# random () :
# returns a random float between 0.0 and 1.0
# randint (start, end) :
# gets a random whole number from start to end (both included)

import random
# print(random.random())
# print(random.randint(1, 10))

# when we use randint ()
# Use it to generate test data (dummy) for like age, ID, or prices


# is_integer () : Check if numbers are truly whole floats with.O might just be from file . output = bool
# isinstance (value, type) : checks if a value belongs to a certain data type , output = bool

x = 50.0
y = 10.1
# print(x.is_integer())
# print(y.is_integer())

a = 10.0
b = 'abc'
# print(isinstance(b, str))


# Challenge :Generate a random integer between 1 and 100, and check if the result is an even number

# import random
# a = random.randint(1, 100)
# print(a)
# result = 'even' if a % 2 == 0 else 'odd'
# print(result)


# ADVANCED MATH :

# import math
# print(math.sqrt(100))
# print(math.sin(0))
# print(math.cos(0))
# print(math.tan(45))
# print(math.log(100,10))
# print(math.pi)

