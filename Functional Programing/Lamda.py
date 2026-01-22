# lamda expressions
# one time anonymous functions

# lamda argument/parameter : expression/action
from functools import reduce

my_list = [1, 2, 3]


def multiply_by2(num):
    return num*2


def is_odd(num):
    return num % 2 != 0


print(list(map(multiply_by2, my_list)))
print(my_list)
print()

print(list(map(lambda item: item*2, my_list)))
print()

print(list(filter(lambda num: num % 2 != 0, my_list)))
print(reduce(lambda acc, num: acc + num, my_list))
