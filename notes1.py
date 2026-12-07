


# def calc_sum(a, b) :
#     sum = a + b
#     return sum 

# print(calc_sum(1, 10))


letters = ["a", "b", "c", "d", "e"]

def print_ele(list, i = 0) :
    if(i == len(list)) :
        return
    print(list[i])
    print_ele(list, i+1)

print_ele(letters)


# cities = ["Tirupati", "banglore", "hyderabad", "delhi", "pune", "chennai"]

# def print_list(list, idx=0) :
#     if(idx == len(list)) :
#         return
#     print(list[idx])
#     print_list(list, idx+1)

# print_list(cities)