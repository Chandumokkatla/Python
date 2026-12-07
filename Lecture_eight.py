
# class Student :
#     name = "Chandu"

# s1 = Student()
# print(s1.name)

# s2 = Student()
# print(s2.name)


# class Car :
#     color = "blue"
#     model = "Tata"

# car1 = Car()
# print(car1.color)
# print(car1.model)

class Student :
   
    college_name = "Engineering college"
    
    # parameterized constructors 
    def __init__(self, name, marks) :
        self.name = name     # objective att > class att
        self.marks = marks
        print("Add new student in Database..")

# s1 = Student("karan", 99)
# print(s1.name, s1.marks)

# s2 = Student("Subbu", 89)
# print(s2.name, s2.marks)

# # print(s1.college_name)
# print(Student.college_name)


class Student :

    college_name = "Engineering college"

    def __init__ (self, name, marks) :
        self.name = name
        self.marks = marks

    def welcome(self) :
        print("welcome student,", self.name)

    def get_marks(self) :
        return self.marks


# s1 = Student("Chandu", 99)
# s1.welcome()
# print(s1.get_marks())




class Student :

    def __init__(self, name, marks) :
        self.name = name
        self.marks = marks

    # @staticmethod
    # def hello() :
    #     print("hello")

    def calc(self) :
        sum = 0
        for value in self.marks :
            sum += value
        print("Hi", self.name, "your avg score is:", sum/3)

# s1 = Student("Chandu", [10, 20, 30])
# s1.calc()
# s1.hello()

# s1.name = "Lalu" 
# s1.calc()


# Abstraction :

class Car :

    def __init__(self) :
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self) :
        self.clutch = True
        self.acc = True
        print("Car started ......")

# car1 = Car()
# car1.start()



class Account :

    def __init__(self, balance, account_num) :
        self.balance = balance
        self.account_num = account_num

    def debit(self, amount) :
        self.balance -= amount
        print("rs. after debit is", self.balance)

    def credit(self, amount1):
        self.balance += amount1
        print("rs. after credit is", self.balance)

    def get_balance(self) :
        return self.balance

# acc1 = Account(10000, 8555860912)
# print(acc1.balance, ",", acc1.account_num)
# acc1.debit(100)
# acc1.credit(1000)
# acc1.debit(9000)
# acc1.credit(30000)





class Student :

    def __init__(self, name, age, gender):
        self.name = name 
        self.age = age
        self.gender = gender

    @staticmethod
    def hello() :
        print("hello")

# s1 = Student("Chandu", 23, "Male")
# print(s1.name)
# s1.hello()

# del s1
# print(s1.name)
# s1.hello()



class Account :

    def __init__(self, acc_no, acc_pass) :
        self.acc_n = acc_no
        self.__acc_p = acc_pass

    def check(self):
        print(self.__acc_p)

# acc1 = Account(12345, "Sub123")

# print(acc1.acc_n)
# # print(acc1.__acc_p)
# print(acc1.check())



class Person :
    __name = "anonymous"

    def __hello(self) :
        print("hello")

    def welcome(self):
        self.__hello()

# p1 = Person()
# # print(p1.__name)
# # print(p1.__hello())
# print(p1.welcome())


# Inheritance :


class Car :
    color = "blue"

    @staticmethod
    def start() :
        print("Car started..")

    @staticmethod
    def stop() :
        print("car stoped..")

class Toyotacar(Car):
    def __init__(self, name) :
        self.name = name

# car1 = Toyotacar("Fortuner")
# car2 = Toyotacar("paris")

# print(car2.color)




# Multi-level inheritance

class Car :
    color = "blue"

    @staticmethod
    def start() :
        print("Car started..")

    @staticmethod
    def stop() :
        print("car stoped..")

class Toyotacar(Car):
    def __init__(self, brand) :
        self.brand = brand


class Toyota(Toyotacar) :
    def __init__(self, type) :
        self.type = type 

# car1 = Toyota("Diesel")
# car1.start()
# car1.stop()
# print(car1.color)



# Multiple inheritance :

class A :
    varA = "welcome to class A"

class B :
    varB = "welcome to class B"

class C(A, B):
    varC = "welcome to class C"


# c1 = C()
# print(c1.varA)
# print(c1.varB)
# print(c1.varC)


# Super method :


class Car :
    def __init__(self, type) :
        self.type = type

    @staticmethod
    def start() :
        print("start the car")

    @staticmethod
    def stop() :
        print("stop the car")

class Toyotacar(Car) :
    def __init__(self, name, type) :
        self.name = name
        super().__init__(type)
        # super().start()

# car1 = Toyotacar("Peris", "electric")
# print(car1.name, car1.type)
# car1.stop()



class Person :
    name = "anonymous"

    # def __init__(self, name) :
    #     Person.name = name
    #     # self.__class__.name = "gg"

    @classmethod
    def changeName(cls, name):
        cls.name = name

# p1 = Person()
# p1.changeName("gg")
# print(p1.name)
# print(Person.name)




# Property decorator :

class Student :
    
    def __init__(self, phy, chem, math) :
        self.phy = phy
        self.chem = chem 
        self.math = math

    @property
    def percentage(self) :
        return str((self.phy + self.chem + self.math) / 3) + "%"
        

# s1 = Student(98, 97, 99)
# print(s1.percentage)

# s1.chem = 78

# print(s1.percentage)


# getter and 
# setter decorator i should learn in my own :




# Polymorphism :


# class Number :

#     def __init__(self, real, img) :
#         self.real = real
#         self.img = img 

    
#     def showNumber(self) :
#         print(self.real, "i +", self.img, "j")

#     def __add__(self, num2) :
#         newReal = self.real + num2.real
#         newImg = self.img + num2.img
#         return Number(newReal, newImg)

#     def __sub__(self, num2) :
#         newReal = self.real - num2.real
#         newImg = self.img - num2.img
#         return Number(newReal, newImg)

# n1 = Number(2, 5)
# n1.showNumber()

# n2 = Number(3, 7)
# n2.showNumber()

# n3 = n1 - n2
# # n3 = n1.add(n2)
# n3.showNumber()




# Practice questions :

# class Circle :

#     def __init__(self, radius) :
#         self.radius = radius 

#     def calArea(self) :
#         return (22/7) * (self.radius * self.radius)

#     def calPerimeter(self):
#         return (2 * (22/7) * self.radius)

# c1 = Circle(21)
# print(c1.radius)
# print(c1.calArea())
# print(c1.calPerimeter())


class Employee :

    def __init__(self, role, department, salary) :
        self.role = role
        self.department = department
        self.salary = salary 

    def showDetails(self) :
        print(self.role)
        print(self.department)
        print(self.salary)

class Engineer(Employee) :

    def __init__(self, name, age) :
        self.name = name
        self.age = age
        super().__init__("Data Analyst", "IT", 20000)

# e1 = Engineer("Chandu", 23)
# e1.showDetails()
# print(e1.name)



class Order :

    def __init__(self, item, price) :
        self.item = item
        self.price = price

    def __gt__(self, o2) :
        return self.price > o2.price

# o1 = Order("Cap", 100)
# o2 = Order("Grapes", 60)
# # print(o1.item, ",", o1.price)
# # print(o2.item, ",", o2.price)

# print(o1 > o2)