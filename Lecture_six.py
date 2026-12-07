
# def cal_sum(a, b) :
#     return a + b

# sum = cal_sum(12, 9)
# print(sum)


# def print9():
#     print("hello")

# print9()  


# def average (a, b, c) :
#     return (a + b + c) / 3

# average_of_three_numbers = average(10, 20, 30)
# print(average_of_three_numbers)

# def cal(a, b, c) :
#     sum = a + b + c
#     average = sum / 3
#     return average

# a = cal(1, 8, 15)
# print(a)


# print("Chandu", end= " ")
# print("Mokkatla")


cities = ["Tirupati", "banglore", "hyderabad", "delhi", "pune", "chennai"]
heroes = ["iron man", "spider man", "captain america"]

# def print_len(list) :
#     print(len(list)) 

# print_len(cities)
# print_len(heroes)


# def print_list(list) :
#     for x in list :
#         print(x, end=" ")

# print_list(cities)
# print()

n = 5
# fact = 1
# for i in range(1, n+1) :
#     fact *= i
# print(fact)

# def cal_fact(n) :
#     fact = 1
#     for i in range(1, n+1) :
#         fact *= i
#     print(fact)
# cal_fact(6)



# def converter(usd_value) :
#     inr_value = usd_value * 83
#     print(usd_value, "USD =", inr_value, "INR")

# converter(5)


def str_function(a) :
    if (a % 2 == 0) :
        print("Even")
    else :
        print("Odd")  
# str_function(a = int(input("enter a number : ")))  







# Recursion ;

def show(n) :
    if(n == 0) :
        return
    print(n)
    show(n - 2)
show(10)


def fact(n) :
    if(n == 1 or n == 0) :
        return 1
    return n * fact(n - 1)

# print(fact(4))

def cal_sum(n) :
    if(n == 0) :
        return 0
    return cal_sum(n-1) + n
    
    

# sum = cal_sum(10)
# print(sum)




def print_list(list, idx=0) :
    if(idx == len(list)) :
        return
    print(list[idx])
    print_list(list, idx+1)

# print_list(cities)




