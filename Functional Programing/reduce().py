# reduce()
from functools import reduce

my_list = [1, 2, 3]


def multiply_by2(item):
    return item * 2


def only_odd(num):
    return num % 2 != 0


def accumulator(acc, item):
    print(acc, item)
    return acc + item


print(reduce(accumulator, my_list))  # default as first element of iterable
print(reduce(accumulator, my_list, 0))
print(my_list)
